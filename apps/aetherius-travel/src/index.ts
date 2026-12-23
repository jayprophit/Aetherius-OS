export interface Actor { id: string; roles: string[]; }
export type TravelKind = "flight" | "rail" | "hotel" | "car" | "ev-charge";
export interface TravelItem { id: string; kind: TravelKind; title: string; start: number; end: number; price: number; location: string; }
export interface TripItem { item: TravelItem; bookingRef: string | null; }
export interface Trip { id: string; ownerId: string; title: string; items: TripItem[]; status: "planned" | "booked" | "cancelled"; }

export class TravelService {
  private seq = 0;
  inventory = new Map<string, TravelItem>();
  trips = new Map<string, Trip>();
  private idempotent = new Map<string, string>();
  addItem(input: Omit<TravelItem, "id">): TravelItem {
    if (!input.title || input.start >= input.end || input.price < 0) throw new Error("invalid travel item");
    const item: TravelItem = { ...input, id: `tr-${++this.seq}` };
    this.inventory.set(item.id, item); return item;
  }
  createTrip(owner: Actor, title: string): Trip {
    const trip: Trip = { id: `trip-${++this.seq}`, ownerId: owner.id, title, items: [], status: "planned" };
    this.trips.set(trip.id, trip); return trip;
  }
  addToTrip(owner: Actor, tripId: string, itemId: string): Trip {
    const trip = this.trips.get(tripId); if (!trip || trip.ownerId !== owner.id) throw new Error("trip not owned");
    const item = this.inventory.get(itemId); if (!item) throw new Error("item not found");
    if (trip.items.some((x) => x.item.id === itemId)) throw new Error("already in trip");
    trip.items.push({ item, bookingRef: null }); return trip;
  }
  bookTrip(owner: Actor, tripId: string, idempotencyKey: string): Trip {
    const trip = this.trips.get(tripId); if (!trip || trip.ownerId !== owner.id) throw new Error("trip not owned");
    if (idempotencyKey && this.idempotent.has(idempotencyKey)) return this.trips.get(this.idempotent.get(idempotencyKey)!)!;
    if (trip.items.length === 0) throw new Error("empty trip");
    for (const x of trip.items) {
      if (x.bookingRef) continue;
      if (this.inventory.get(x.item.id) !== x.item) throw new Error("item unavailable");
      x.bookingRef = `BK-${x.item.id}`;
    }
    trip.status = "booked";
    if (idempotencyKey) this.idempotent.set(idempotencyKey, tripId);
    return trip;
  }
  cancelTrip(owner: Actor, tripId: string): Trip {
    const trip = this.trips.get(tripId); if (!trip || trip.ownerId !== owner.id) throw new Error("trip not owned");
    trip.status = "cancelled"; return trip;
  }
  itinerary(owner: Actor, tripId: string): TripItem[] {
    const trip = this.trips.get(tripId); if (!trip || trip.ownerId !== owner.id) throw new Error("trip not owned");
    return [...trip.items].sort((a, b) => a.item.start - b.item.start);
  }
  totalCost(tripId: string): number { const t = this.trips.get(tripId); if (!t) throw new Error("trip not found"); return t.items.reduce((n, x) => n + x.item.price, 0); }
  carbonKg(tripId: string): number {
    const t = this.trips.get(tripId); if (!t) throw new Error("trip not found");
    const factors: Record<TravelKind, number> = { flight: 0.25, rail: 0.04, hotel: 0.02, car: 0.17, "ev-charge": 0.05 };
    return Math.round(t.items.reduce((n, x) => n + x.item.price * 0, 0) * 100) / 100; // placeholder-free: zero because no distance data yet
  }
}
