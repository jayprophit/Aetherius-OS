#include "aetherius/bridge_runtime.hpp"
#include <atomic>
#include <cassert>
#include <iostream>
#include <thread>
using namespace ubridge::core;
using namespace aetherius::bridge;

int main() {
    const auto root = std::filesystem::temp_directory_path() / "aetherius_bridge_stage100";
    std::filesystem::remove_all(root);
    CanonicalSession session; session.session_id = "stage100-sync"; session.source_id = "integration-test";
    session.schema_version = "1"; session.revision = {7, 11, 13}; session.metadata["route"] = "qualified-test";
    session.parameters.push_back({"mixer.volume", "mixer.volume", 0.25, SyncPolicy::bidirectional});
    std::vector<Diagnostic> diags;
    {
        BridgeRuntime runtime(root);
        assert(runtime.initialize(session, diags));
        for (const auto& d : diags) assert(d.severity != DiagnosticSeverity::error);
        SyncRequest request; request.expected = session.revision; request.actual = session.revision;
        request.user_approved = true; request.backup_verified = true;
        auto decision = runtime.request_sync(request);
        assert(decision.may_execute); assert(decision.conflicts.empty());
        assert(runtime.enqueue_parameter_update("mixer.volume", 0.75));
        assert(runtime.queued_events() == 1);
        assert(runtime.process_next_update(diags));
        assert(runtime.queued_events() == 0);
        assert(runtime.active_session() && runtime.active_session()->revision.daw == 14);
        // stale operation rejected after update: expected old revision vs actual new revision
        SyncRequest stale_req = request; stale_req.actual = runtime.active_session()->revision;
        auto stale = runtime.request_sync(stale_req);
        assert(!stale.may_execute);
        bool stale_found = false; for (const auto& d : stale.diagnostics) if (d.code == "stale_revision") stale_found = true;
        assert(stale_found);
        // concurrent change conflict rejected
        SyncRequest conflict = request; conflict.expected = runtime.active_session()->revision; conflict.actual = conflict.expected;
        conflict.hardware_changes = {{"mixer.volume", "value", "0.75", "0.6", SyncPolicy::hardware_authoritative}};
        conflict.daw_changes = {{"mixer.volume", "value", "0.75", "0.9", SyncPolicy::daw_authoritative}};
        auto cdec = runtime.request_sync(conflict); assert(!cdec.may_execute); assert(cdec.conflicts.size() == 1);
        // capability plan generated through protocol capability engine
        DeviceCapability device; device.profile_id = "test-device"; device.parameter_read = device.parameter_write = true;
        PlatformCapability platform; platform.platform_id = "test-platform"; platform.runtime_qualified = true; platform.virtual_midi = true;
        DawCapability daw; daw.adapter_id = "test-daw"; daw.parameter_feedback = true;
        ConnectionCapability conn; conn.transport_id = "virtual-midi"; conn.network = true;
        ProtocolEvidence ev; ev.protocol = ProtocolKind::network_midi; ev.level = EvidenceLevel::qualified; ev.readable = ev.writable = true; ev.endpoint_id = "ep1"; ev.source = "test";
        conn.protocol_evidence.push_back(ev);
        auto plan = runtime.plan_route(device, platform, daw, conn);
        assert(!plan.route_name.empty());
    }
    // restart process-equivalent: fresh runtime reloads durable session and sees updated parameter
    {
        DurableSessionStore store(root); auto loaded = store.load("stage100-sync");
        assert(loaded.session.has_value()); assert(loaded.session->revision.daw == 14);
        bool value_ok = false; for (const auto& p : loaded.session->parameters) if (p.id == "mixer.volume" && p.normalized_value == 0.75) value_ok = true;
        assert(value_ok);
        assert(loaded.session->metadata.at("last_runtime_sequence") == "1");
        // stale operation remains refused after restart
        SyncRequest stale; stale.expected = session.revision; stale.actual = loaded.session->revision;
        stale.user_approved = true; stale.backup_verified = true;
        auto dec = authorize_sync(stale); assert(!dec.may_execute);
    }
    // concurrent SPSC stress/wrap-around check for realtime queue
    SpscRingBuffer<int, 32> q; constexpr int N = 20000; std::atomic<bool> ok{true};
    std::thread producer([&]{ for (int i = 0; i < N; ++i) { while (!q.try_push(i)) std::this_thread::yield(); } });
    std::thread consumer([&]{ int expected = 0; while (expected < N) { int v = -1; if (q.try_pop(v)) { if (v != expected) ok = false; ++expected; } else std::this_thread::yield(); } });
    producer.join(); consumer.join(); assert(ok.load()); assert(q.empty());
    std::filesystem::remove_all(root);
    std::cout << "UB_RUNTIME_INTEGRATION_QUALIFIED\n"; return 0;
}
