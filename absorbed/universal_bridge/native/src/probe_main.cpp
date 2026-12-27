#include "ubridge/core/protocol_capabilities.hpp"
#include <iostream>
#include <string>
#include <vector>
using namespace ubridge::core;
int main() {
    int proto, level, readable, writable, target, direction;
    while (std::cin >> proto >> level >> readable >> writable >> target >> direction) {
        ProtocolEvidence e; e.protocol = static_cast<ProtocolKind>(proto);
        e.level = static_cast<EvidenceLevel>(level); e.readable = readable != 0; e.writable = writable != 0;
        e.endpoint_id = "probe"; e.source = "native-test";
        std::vector<ProtocolEvidence> ev{e};
        EvidenceLevel out = strongest_protocol_evidence(ev, static_cast<ProtocolKind>(target), static_cast<ProtocolDirection>(direction));
        std::cout << static_cast<int>(out) << " " << to_string(out) << "\n";
    }
    return 0;
}
