# Aetherius Events and Ticketing

Event creation, ticket tiers, capacity, idempotent purchase, QR-style ticket and check-in (GMR-036).

## Built

Domain core with deterministic `node --test` tests. Practice/local-only; no real payments, bookings, legal advice or external network calls.

## TODO

- Build event discovery/checkout UI and organizer dashboards
- Add QR code generation/verification and scanner adapter
- Integrate real payment gateway only with owner approval and compliance review
- Add venue seat maps and calendar/reminder providers
- Add moderation, accessibility and anti-fraud checks
