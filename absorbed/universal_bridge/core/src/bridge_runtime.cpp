#include "aetherius/bridge_runtime.hpp"
#include <algorithm>
#include <cstring>
#include <stdexcept>

namespace aetherius::bridge {
using namespace ubridge::core;

BridgeRuntime::BridgeRuntime(std::filesystem::path root, SessionStoreLimits limits)
    : store_(std::move(root), limits) {}

bool BridgeRuntime::initialize(const CanonicalSession& session, std::vector<Diagnostic>& diagnostics) {
    if (!store_.save(session, diagnostics)) return false;
    active_ = session; return true;
}

SyncDecision BridgeRuntime::request_sync(const SyncRequest& request) {
    return authorize_sync(request);
}

bool BridgeRuntime::enqueue_parameter_update(const std::string& parameter_id, double value) {
    if (parameter_id.empty() || parameter_id.size() >= 64) return false;
    ParameterUpdateEvent event{}; std::memcpy(event.parameter_id.data(), parameter_id.data(), parameter_id.size());
    event.value = value; event.sequence = ++sequence_;
    return queue_.try_push(event);
}

bool BridgeRuntime::process_next_update(std::vector<Diagnostic>& diagnostics) {
    ParameterUpdateEvent event{};
    if (!queue_.try_pop(event)) return false;
    if (!active_) return false;
    auto loaded = store_.load(active_->session_id);
    if (!loaded.session) { diagnostics.push_back({DiagnosticSeverity::error, "runtime_session_missing", "No durable session is available.", "Initialize or restore the session first."}); return false; }
    std::string id(event.parameter_id.data());
    bool found = false;
    for (auto& p : loaded.session->parameters) {
        if (p.id == id) { p.normalized_value = std::max(0.0, std::min(1.0, event.value)); found = true; break; }
    }
    if (!found) { diagnostics.push_back({DiagnosticSeverity::error, "runtime_parameter_missing", "Parameter ID is not present in the active session.", "Register the parameter before updating it."}); return false; }
    loaded.session->revision.daw += 1;
    loaded.session->metadata["last_runtime_sequence"] = std::to_string(event.sequence);
    if (!store_.save(*loaded.session, diagnostics)) return false;
    active_ = *loaded.session;
    return true;
}

SessionLoadResult BridgeRuntime::reload() {
    if (!active_) { SessionLoadResult empty; return empty; }
    auto loaded = store_.load(active_->session_id);
    if (loaded.session) active_ = *loaded.session;
    return loaded;
}

const CanonicalSession* BridgeRuntime::active_session() const noexcept { return active_ ? &*active_ : nullptr; }
std::size_t BridgeRuntime::queued_events() const noexcept { return queue_.size_approx(); }

IntegrationPlan BridgeRuntime::plan_route(const DeviceCapability& device, const PlatformCapability& platform,
    const DawCapability& daw, const ConnectionCapability& connection) {
    return negotiate(device, platform, daw, connection);
}

}  // namespace aetherius::bridge
