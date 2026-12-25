# Stage 27 — integrated AUDF revision (round 3 + cross-platform remediation)

Base: `stage22/audf-review-round3-2026-12-25` @ `bbcb4f4069f5a1f901f7999183077bd5a7c9efc8` (46 findings).
Merged from `stage24/qualification-2026-12-25` @ `81e636611df28ca7bff3a422172198ea4b5a32a3`:

- process-wide per-path thread lock shared by all store/directory instances
- Windows `msvcrt` byte-range file-lock fallback
- `os.replace` retry on `PermissionError` (Windows)
- pre-read stat signature in `LocalEventStore` load/refresh to close TOCTOU on macOS

Local tests (iPad): 62 tests across protocols(5), fabric(11), security round-1(28),
round-2(13; 1 fork test skipped on iPad), round-3(5) — all pass.
Cross-platform qualification dispatched on Linux/Windows/macOS; results recorded separately.
Independent acceptance remains 0/46; this revision is implementer-integrated only.
