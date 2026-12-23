export interface Actor { id: string; roles: string[]; }
export interface Event { id: string; organizerId: string; title: string; capacity: number; start: number; end: number; virtual: boolean; tiers: Map<string, { price: number; quantity: number; sold: number }>; }
export interface Ticket { code: string; eventId: string; buyerId: string; tier: string; checkedIn: boolean; }
export interface Order { id: string; eventId: string; buyerId: string; tier: string; quantity: number; total: number; tickets: Ticket[]; idempotencyKey: string; }

export class EventService {
  private seq = 0;
  events = new Map<string, Event>();
  orders = new Map<string, Order>();
  private idempotent = new Map<string, Order>();
  tickets = new Map<string, Ticket>();
  createEvent(organizer: Actor, input: { title: string; capacity: number; start: number; end: number; virtual?: boolean }): Event {
    if (!organizer.roles.includes("organizer")) throw new Error("requires organizer role");
    if (!input.title || input.capacity <= 0 || input.start >= input.end) throw new Error("invalid event");
    const ev: Event = { id: `ev-${++this.seq}`, organizerId: organizer.id, title: input.title, capacity: input.capacity, start: input.start, end: input.end, virtual: Boolean(input.virtual), tiers: new Map() };
    this.events.set(ev.id, ev); return ev;
  }
  addTier(organizer: Actor, eventId: string, name: string, price: number, quantity: number): void {
    const ev = this.events.get(eventId); if (!ev || ev.organizerId !== organizer.id) throw new Error("not event owner");
    if (price < 0 || quantity <= 0 || ev.tiers.has(name)) throw new Error("invalid tier");
    const sold = [...ev.tiers.values()].reduce((n, t) => n + t.sold, 0);
    if (sold + quantity > ev.capacity) throw new Error("exceeds event capacity");
    ev.tiers.set(name, { price, quantity, sold: 0 });
  }
  purchase(eventId: string, buyer: Actor, tier: string, quantity: number, idempotencyKey: string): Order {
    const ev = this.events.get(eventId); if (!ev) throw new Error("event not found");
    if (idempotencyKey && this.idempotent.has(idempotencyKey)) return this.idempotent.get(idempotencyKey)!;
    const t = ev.tiers.get(tier); if (!t) throw new Error("tier not found");
    if (quantity <= 0 || t.sold + quantity > t.quantity) throw new Error("tier unavailable");
    const sold = [...ev.tiers.values()].reduce((n, x) => n + x.sold, 0);
    if (sold + quantity > ev.capacity) throw new Error("event sold out");
    const tickets: Ticket[] = [];
    for (let i = 0; i < quantity; i++) {
      const code = `T-${ev.id}-${this.tickets.size + 1}`;
      const ticket: Ticket = { code, eventId, buyerId: buyer.id, tier, checkedIn: false };
      this.tickets.set(code, ticket); tickets.push(ticket);
    }
    t.sold += quantity;
    const order: Order = { id: `ord-${++this.seq}`, eventId, buyerId: buyer.id, tier, quantity, total: t.price * quantity, tickets, idempotencyKey };
    this.orders.set(order.id, order);
    if (idempotencyKey) this.idempotent.set(idempotencyKey, order);
    return order;
  }
  checkIn(code: string): Ticket {
    const t = this.tickets.get(code); if (!t) throw new Error("ticket not found");
    if (t.checkedIn) throw new Error("ticket already checked in");
    t.checkedIn = true; return t;
  }
  transfer(code: string, from: Actor, toId: string): Ticket {
    const t = this.tickets.get(code); if (!t || t.buyerId !== from.id) throw new Error("not ticket owner");
    if (t.checkedIn) throw new Error("ticket already used");
    if (!toId) throw new Error("recipient required");
    t.buyerId = toId; return t;
  }
  revenue(eventId: string): number {
    return [...this.orders.values()].filter((o) => o.eventId === eventId).reduce((n, o) => n + o.total, 0);
  }
}
