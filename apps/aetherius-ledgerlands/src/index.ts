export interface Actor { id: string; roles: string[]; }
export interface LedgerEntry { id: string; debit: string; credit: string; amount: number; memo: string; }

const VALID_ROLES = new Set(["owner", "admin"]);

export class PropertyLedger {
  private seq = 0;
  private balances = new Map<string, number>();
  private propertyOwners = new Map<string, string>();
  entries: LedgerEntry[] = [];

  private amount(n: number): number {
    if (!Number.isFinite(n) || n <= 0 || !Number.isInteger(n)) throw new Error("amount must be positive integer practice units");
    return n;
  }

  private post(debit: string, credit: string, amount: number, memo: string): LedgerEntry {
    if (!debit.trim() || !credit.trim() || debit === credit) throw new Error("distinct debit/credit accounts required");
    const entry: LedgerEntry = { id: `le-${++this.seq}`, debit, credit, amount: this.amount(amount), memo: String(memo || "") };
    this.entries.push(entry);
    this.balances.set(debit, (this.balances.get(debit) ?? 0) + entry.amount);
    this.balances.set(credit, (this.balances.get(credit) ?? 0) - entry.amount);
    return entry;
  }

  balance(account: string): number {
    return this.balances.get(account) ?? 0;
  }

  fund(operator: Actor, ownerId: string, amount: number): LedgerEntry {
    if (!operator.roles.some((r) => VALID_ROLES.has(r))) throw new Error("owner/admin role required for practice funding");
    if (!ownerId.trim()) throw new Error("ownerId required");
    return this.post(`cash:${ownerId}`, "mint", amount, "practice funding (no real value)");
  }

  grantProperty(operator: Actor, ownerId: string, propertyId: string): void {
    if (!operator.roles.some((r) => VALID_ROLES.has(r))) throw new Error("owner/admin role required");
    if (!ownerId.trim() || !propertyId.trim()) throw new Error("owner and property required");
    if (this.propertyOwners.has(propertyId)) throw new Error("property already owned");
    this.propertyOwners.set(propertyId, ownerId);
  }

  ownerOf(propertyId: string): string | null {
    return this.propertyOwners.get(propertyId) ?? null;
  }

  buy(buyer: Actor, propertyId: string, sellerId: string, price: number): LedgerEntry[] {
    const seller = this.propertyOwners.get(propertyId);
    if (!seller) throw new Error("property not owned");
    if (seller !== sellerId) throw new Error("seller does not own property");
    if (sellerId === buyer.id) throw new Error("cannot buy own property");
    const amount = this.amount(price);
    if (this.balance(`cash:${buyer.id}`) < amount) throw new Error("insufficient practice funds");
    const one = this.post(`property:${buyer.id}:${propertyId}`, `cash:${buyer.id}`, amount, `buy ${propertyId}`);
    const two = this.post(`cash:${sellerId}`, `property:${sellerId}:${propertyId}`, amount, `sell ${propertyId}`);
    this.propertyOwners.set(propertyId, buyer.id);
    return [one, two];
  }

  trialBalance(): { debits: number; credits: number; balanced: boolean } {
    let debits = 0; let credits = 0;
    for (const e of this.entries) { debits += e.amount; credits += e.amount; }
    return { debits, credits, balanced: debits === credits };
  }
}
