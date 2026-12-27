#include "ubridge/core/protocol_capabilities.hpp"
#include <cassert>
#include <iostream>
#include <vector>
using namespace ubridge::core;
int main() {
    assert(evidence_at_least(EvidenceLevel::qualified, EvidenceLevel::observed));
    assert(!evidence_at_least(EvidenceLevel::declared, EvidenceLevel::observed));
    std::vector<ProtocolEvidence> ev;
    ProtocolEvidence a; a.protocol = ProtocolKind::midi_2; a.level = EvidenceLevel::observed; a.readable = true; a.writable = false; a.endpoint_id = "ep1"; ev.push_back(a);
    ProtocolEvidence b; b.protocol = ProtocolKind::midi_2; b.level = EvidenceLevel::qualified; b.readable = true; b.writable = true; b.endpoint_id = "ep2"; ev.push_back(b);
    assert(strongest_protocol_evidence(ev, ProtocolKind::midi_2, ProtocolDirection::discovery) == EvidenceLevel::qualified);
    assert(strongest_protocol_evidence(ev, ProtocolKind::midi_2, ProtocolDirection::input) == EvidenceLevel::qualified);
    assert(strongest_protocol_evidence(ev, ProtocolKind::midi_2, ProtocolDirection::output) == EvidenceLevel::qualified);
    assert(strongest_protocol_evidence(ev, ProtocolKind::usb_audio, ProtocolDirection::input) == EvidenceLevel::unavailable);
    assert(to_string(EvidenceLevel::declared) == "declared");
    assert(to_string(ProtocolKind::midi_2) == "midi_2");
    std::cout << "protocol_capabilities native tests passed\n";
    return 0;
}
