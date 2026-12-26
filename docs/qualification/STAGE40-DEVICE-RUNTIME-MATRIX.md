# Stage 40 platform qualification

This is a capability matrix, not a claim that all product surfaces pass. Use the existing
programme requirements and task register. Test production builds on the smallest practical
free-first runner; do not start paid infrastructure or claim simulated devices are physical.

| Target / environment | Exercise | Qualification boundary |
| --- | --- | --- |
| Linux x64 and ARM64 | Python binary/ternary/quantum, bounded worker, native C/Rust UEFI workflow, TS/JS shell | Host and QEMU qualification only; not physical kernel, QPU or ternary chip |
| Windows x64 | AUDF, complete portable Python compute suite, Node 22 TS/JS build and unit tests | Native packaging/drivers and bounded worker not qualified; isolated mode must deny |
| macOS | AUDF, portable Python compute and Node 22 TS/JS build/unit tests | Native signing, packaging, Apple Silicon physical device and bounded worker not qualified |
| Desktop browsers | Chromium, Firefox, WebKit production bundle, calculator, shell navigation | Real browser engine on Linux |
| Android phone/tablet and iPhone/iPad form factors | Touch emulation, portrait/landscape, compact width, app window controls | Real browser engines with simulated input and viewport; physical Safari/Android hardware pending |
| TV | Large viewport | Not remote control, TV OS or native install qualification |
| Smart watch, glasses, car, ring, IoT | Device profile/adapter, input, accessibility, permissions, offline/reconnect and thermal/power checks | Hardware, SDK, OS support and deployment remain separate pending tasks |
| Native C and Rust | Existing C host and Rust UEFI QEMU boot job | Protected memory/process/userspace, drivers, firmware, device boot pending |
| Python, TypeScript/JavaScript, CSS/HTML | Existing and expanded workflows | Per-language build/test details in exact job evidence; no blanket language acceptance |
| C++, Swift, Kotlin/Java, SQL, Solidity, WASM, other historical/import languages | Inventory live source, manifests, adapters and build commands; execute applicable native/compiler/SDK tests | Do not assert qualified merely because files exist; historical sources require disposition and test coverage |

The new matrix reports each real runner, Python and Node setup, browser version, viewport and
touch status. Browser runs use an independent production preview with external endpoints denied.
No service accounts or paid runner are required. For a Codespace or local checkout, use
`npm ci`, `npm run typecheck`, `npm test`, `npm run build`, and
`cd kernel/compute && python -m pip install ".[dev]" && python -m pytest -ra`.
Browser smoke: install the pinned test-only Playwright dependency as in CI, install selected
engine, run `node scripts/platform-browser-smoke.mjs chromium` from root.
Codespace startup and free allowance must be verified against the owner's account; no
Codespace was launched here. Native toolchain and physical device evidence remain required.

## First matrix finding and remediation

Initial CI push 51937999752 and pull request 51938002528 reproduced compact-phone
(320×640) mode-switch pointer interception in Chromium, Firefox and WebKit.
Each browser passed six other viewport scenarios, but the fixed-position sidebar's
hard-coded offset overlapped the wrapped header. The drawer and notification panel
now live inside the shell workspace instead of overlaying the header from a
fixed viewport offset. The original seven-profile assertions are unchanged.
