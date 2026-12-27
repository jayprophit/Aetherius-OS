#pragma once
#include "ubridge/core/bridge_core.hpp"
#include "ubridge/core/realtime_buffer.hpp"
#include "ubridge/core/session_store.hpp"
#include "ubridge/core/sync_guard.hpp"
#include <array>
#include <cstdint>
#include <filesystem>
#include <optional>
#include <string>
#include <vector>

namespace aetherius::bridge {

struct ParameterUpdateEvent {
    std::array<char, 64> parameter_id{};
    double value = 0.0;
    std::uint64_t sequence = 0;
};

class BridgeRuntime {
  public:
    explicit BridgeRuntime(std::filesystem::path root, ubridge::core::SessionStoreLimits limits = {});
    bool initialize(const ubridge::core::CanonicalSession& session, std::vector<ubridge::core::Diagnostic>& diagnostics);
    ubridge::core::SyncDecision request_sync(const ubridge::core::SyncRequest& request);
    bool enqueue_parameter_update(const std::string& parameter_id, double value);
    bool process_next_update(std::vector<ubridge::core::Diagnostic>& diagnostics);
    ubridge::core::SessionLoadResult reload();
    const ubridge::core::CanonicalSession* active_session() const noexcept;
    std::size_t queued_events() const noexcept;
    static ubridge::core::IntegrationPlan plan_route(const ubridge::core::DeviceCapability& device,
        const ubridge::core::PlatformCapability& platform, const ubridge::core::DawCapability& daw,
        const ubridge::core::ConnectionCapability& connection);
  private:
    ubridge::core::DurableSessionStore store_;
    ubridge::core::SpscRingBuffer<ParameterUpdateEvent, 128> queue_;
    std::optional<ubridge::core::CanonicalSession> active_;
    std::uint64_t sequence_ = 0;
};

}  // namespace aetherius::bridge
