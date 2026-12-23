export type CardKind = "attack" | "defense" | "chance";
export interface PlayerState { id: string; score: number; energy: number; hand: CardKind[]; }
export interface PlayLog { actor: string; card: CardKind; points: number; play: number; }

export class FootballCardGame {
  readonly order: [string, string];
  readonly maxPlays: number;
  players = new Map<string, PlayerState>();
  turn = 0;
  plays = 0;
  private rngState: number;
  log: PlayLog[] = [];

  constructor(homeId: string, awayId: string, seed = 42, maxPlays = 8) {
    if (!homeId.trim() || !awayId.trim() || homeId === awayId) throw new Error("two distinct players required");
    if (!Number.isInteger(maxPlays) || maxPlays < 2 || maxPlays > 40 || maxPlays % 2 !== 0) {
      throw new Error("maxPlays must be even 2..40");
    }
    this.order = [homeId, awayId];
    this.maxPlays = maxPlays;
    this.rngState = (seed >>> 0) || 1;
    for (const id of this.order) {
      this.players.set(id, { id, score: 0, energy: 1, hand: Array.from({ length: 5 }, () => this.draw()) });
    }
  }

  private draw(): CardKind {
    this.rngState = (Math.imul(this.rngState, 1664525) + 1013904223) >>> 0;
    const r = this.rngState / 4294967296;
    return r < 0.34 ? "attack" : r < 0.67 ? "defense" : "chance";
  }

  private active(): PlayerState {
    return this.players.get(this.order[this.turn])!;
  }

  playCard(actorId: string, cardIndex: number): PlayLog {
    if (this.plays >= this.maxPlays) throw new Error("match finished");
    if (actorId !== this.active().id) throw new Error("not actor turn");
    const p = this.active();
    if (p.energy <= 0) throw new Error("no energy");
    if (!Number.isInteger(cardIndex) || cardIndex < 0 || cardIndex >= p.hand.length) throw new Error("invalid card index");
    const card = p.hand.splice(cardIndex, 1)[0];
    let points = 0;
    if (card === "attack") points = 1;
    else if (card === "chance") {
      this.rngState = (Math.imul(this.rngState, 1664525) + 1013904223) >>> 0;
      points = this.rngState % 3 === 0 ? 2 : 0;
    }
    p.score += points;
    p.energy -= 1;
    p.hand.push(this.draw());
    this.plays += 1;
    const entry: PlayLog = { actor: actorId, card, points, play: this.plays };
    this.log.push(entry);
    this.turn = 1 - this.turn;
    if (this.plays < this.maxPlays) this.active().energy = 1;
    return entry;
  }

  scoreline(): Record<string, number> {
    return { [this.order[0]]: this.players.get(this.order[0])!.score, [this.order[1]]: this.players.get(this.order[1])!.score };
  }

  winner(): string | "draw" | null {
    if (this.plays < this.maxPlays) return null;
    const [a, b] = this.order;
    const sa = this.players.get(a)!.score; const sb = this.players.get(b)!.score;
    return sa === sb ? "draw" : sa > sb ? a : b;
  }

  snapshot(): Record<string, unknown> {
    return {
      order: [...this.order], maxPlays: this.maxPlays, turn: this.turn, plays: this.plays,
      rngState: this.rngState, log: this.log.map((x) => ({ ...x })),
      players: [...this.players.values()].map((p) => ({ ...p, hand: [...p.hand] })),
    };
  }

  static restore(snap: Record<string, any>): FootballCardGame {
    if (!snap || !Array.isArray(snap.order) || snap.order.length !== 2) throw new Error("invalid snapshot");
    const g = new FootballCardGame(String(snap.order[0]), String(snap.order[1]), 1, Number(snap.maxPlays));
    g.turn = Number(snap.turn); g.plays = Number(snap.plays); g.rngState = Number(snap.rngState) >>> 0;
    g.log = (snap.log ?? []).map((x: PlayLog) => ({ ...x }));
    g.players = new Map((snap.players ?? []).map((p: PlayerState) => [p.id, { ...p, hand: [...p.hand] }]));
    return g;
  }
}
