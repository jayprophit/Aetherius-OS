# Aetherius Travel and Mobility

Trip itineraries, bookings with idempotency, costs, multi-modal items, cancellation and carbon estimate (GMR-051).

## Built

Domain core with deterministic `node --test` tests. Practice/local-only; no real payments, bookings, legal advice or external network calls.

## TODO

- Add real flight/rail/hotel/transport API adapters with approved credentials
- Add distance fields and real carbon calculation
- Build responsive trip planner UI and offline maps integration
- Add booking payment integration with owner approval and refund handling
- Add accessibility-aware route options and multi-traveller support
