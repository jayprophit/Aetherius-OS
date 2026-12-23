import { test } from "node:test";
import assert from "node:assert/strict";
import { TravelService } from "../src/index.ts";

test("trip plan, book idempotently and sorted itinerary", () => {
  const svc = new TravelService();
  const owner = { id: "u1", roles: [] };
  const hotel = svc.addItem({ kind: "hotel", title: "Hotel", start: 90, end: 100, price: 120, location: "London" });
  assert.equal(hotel.id, "tr-1");
  assert.throws(() => svc.addItem({ kind: "hotel", title: "Bad", start: 5, end: 5, price: 1, location: "X" }), /invalid/);
  const train = svc.addItem({ kind: "rail", title: "Train", start: 50, end: 80, price: 30, location: "London" });
  const trip = svc.createTrip(owner, "London");
  svc.addToTrip(owner, trip.id, hotel.id); svc.addToTrip(owner, trip.id, train.id);
  assert.equal(svc.itinerary(owner, trip.id)[0].item.kind, "rail");
  const booked = svc.bookTrip(owner, trip.id, "k1");
  assert.equal(booked.status, "booked");
  assert.equal(svc.bookTrip(owner, trip.id, "k1").status, "booked");
  assert.equal(svc.totalCost(trip.id), 150);
  assert.throws(() => svc.addToTrip({ id: "x", roles: [] }, trip.id, hotel.id), /not owned/);
  assert.equal(svc.cancelTrip(owner, trip.id).status, "cancelled");
});
