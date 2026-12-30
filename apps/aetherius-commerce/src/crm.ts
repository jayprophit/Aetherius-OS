import { EventLedger, assertMoney, money, newId, nowIso, sumMoney } from "../../app-kit/src/index.ts";
import type { Money } from "../../app-kit/src/index.ts";

/**
 * CRM: leads, accounts, pipeline stages and a weighted pipeline.
 *
 * This is the sales side that sits beside Commerce's catalogue and checkout:
 * a lead is qualified, converted to an account, and the account carries
 * opportunities that move through stages. Every amount is Money (integer
 * minor units), so the weighted pipeline rounds once per opportunity and a
 * forecast can never be a float.
 */

export type LeadStatus = "new" | "qualified" | "disqualified" | "converted";

export interface Lead {
  id: string;
  name: string;
  email: string;
  source: string;
  status: LeadStatus;
  createdAt: string;
  updatedAt: string;
}

export interface AccountRecord {
  id: string;
  name: string;
  industry: string;
  leadId: string | null;
  createdAt: string;
}

export interface PipelineStage {
  id: string;
  name: string;
  /** Win probability in the closed interval [0, 1]. */
  probability: number;
}

export interface Opportunity {
  id: string;
  accountId: string;
  title: string;
  amount: Money;
  stageId: string;
  createdAt: string;
  updatedAt: string;
}

export interface StageForecast {
  stageId: string;
  stageName: string;
  probability: number;
  count: number;
  total: Money;
  weighted: Money;
}

export interface PipelineForecast {
  currency: string;
  openCount: number;
  total: Money;
  weighted: Money;
  byStage: StageForecast[];
}

export interface CrmOptions {
  ledger?: EventLedger;
  clock?: () => Date;
}

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

function requireText(value: string, what: string): string {
  const trimmed = value.trim();
  if (!trimmed) throw new Error(`${what} is required`);
  return trimmed;
}

export class CrmService {
  private readonly leads = new Map<string, Lead>();
  private readonly accounts = new Map<string, AccountRecord>();
  private readonly stages = new Map<string, PipelineStage>();
  private readonly opportunities = new Map<string, Opportunity>();
  private readonly ledger: EventLedger;
  private readonly clock: () => Date;
  private currency: string | null = null;

  constructor(options: CrmOptions = {}) {
    this.ledger = options.ledger ?? new EventLedger();
    this.clock = options.clock ?? (() => new Date());
  }

  addStage(name: string, probability: number): PipelineStage {
    const stageName = requireText(name, "stage name");
    if (!Number.isFinite(probability) || probability < 0 || probability > 1) {
      throw new Error(`stage probability must be between 0 and 1: ${probability}`);
    }
    if (Array.from(this.stages.values()).some((s) => s.name.toLowerCase() === stageName.toLowerCase())) {
      throw new Error(`stage already exists: ${stageName}`);
    }
    const stage: PipelineStage = { id: newId("stage"), name: stageName, probability };
    this.stages.set(stage.id, stage);
    this.ledger.append({ type: "crm.stage.added", actor: "crm", subject: stage.id });
    return { ...stage };
  }

  listStages(): PipelineStage[] {
    return Array.from(this.stages.values()).map((s) => ({ ...s }));
  }

  createLead(input: { name: string; email?: string; source?: string }): Lead {
    const name = requireText(input.name, "lead name");
    const email = (input.email ?? "").trim().toLowerCase();
    if (email && !EMAIL.test(email)) throw new Error(`invalid email: ${input.email}`);
    const at = nowIso(this.clock);
    const lead: Lead = {
      id: newId("lead"),
      name,
      email,
      source: (input.source ?? "direct").trim().toLowerCase() || "direct",
      status: "new",
      createdAt: at,
      updatedAt: at,
    };
    this.leads.set(lead.id, lead);
    this.ledger.append({ type: "crm.lead.created", actor: "crm", subject: lead.id });
    return { ...lead };
  }

  private requireLead(leadId: string): Lead {
    const lead = this.leads.get(leadId);
    if (!lead) throw new Error(`lead not found: ${leadId}`);
    return lead;
  }

  qualifyLead(leadId: string): Lead {
    const lead = this.requireLead(leadId);
    if (lead.status !== "new") throw new Error(`only a new lead can be qualified (status: ${lead.status})`);
    lead.status = "qualified";
    lead.updatedAt = nowIso(this.clock);
    this.ledger.append({ type: "crm.lead.qualified", actor: "crm", subject: lead.id });
    return { ...lead };
  }

  disqualifyLead(leadId: string): Lead {
    const lead = this.requireLead(leadId);
    if (lead.status === "converted") throw new Error("a converted lead cannot be disqualified");
    lead.status = "disqualified";
    lead.updatedAt = nowIso(this.clock);
    this.ledger.append({ type: "crm.lead.disqualified", actor: "crm", subject: lead.id });
    return { ...lead };
  }

  private putAccount(name: string, industry: string, leadId: string | null): AccountRecord {
    const account: AccountRecord = {
      id: newId("acct"),
      name,
      industry,
      leadId,
      createdAt: nowIso(this.clock),
    };
    this.accounts.set(account.id, account);
    this.ledger.append({ type: "crm.account.created", actor: "crm", subject: account.id });
    return { ...account };
  }

  createAccount(name: string, industry = ""): AccountRecord {
    return this.putAccount(requireText(name, "account name"), industry.trim(), null);
  }

  convertLead(leadId: string, accountName?: string): AccountRecord {
    const lead = this.requireLead(leadId);
    if (lead.status !== "qualified") throw new Error(`only a qualified lead can be converted (status: ${lead.status})`);
    const account = this.putAccount(accountName ? requireText(accountName, "account name") : lead.name, "", lead.id);
    lead.status = "converted";
    lead.updatedAt = nowIso(this.clock);
    this.ledger.append({ type: "crm.lead.converted", actor: "crm", subject: lead.id, data: { accountId: account.id } });
    return account;
  }

  createOpportunity(accountId: string, title: string, amount: Money, stageId?: string): Opportunity {
    if (!this.accounts.has(accountId)) throw new Error(`account not found: ${accountId}`);
    assertMoney(amount);
    if (amount.amount < 0) throw new Error("an opportunity amount cannot be negative");
    const stages = this.listStages();
    if (stages.length === 0) throw new Error("add a pipeline stage before creating opportunities");
    const stage = stageId ? this.stages.get(stageId) : stages[0];
    if (!stage) throw new Error(`stage not found: ${stageId}`);
    if (this.currency && this.currency !== amount.currency) {
      throw new Error(`currency mismatch: pipeline is ${this.currency}, opportunity is ${amount.currency}`);
    }
    this.currency = amount.currency;
    const at = nowIso(this.clock);
    const opportunity: Opportunity = {
      id: newId("opp"),
      accountId,
      title: requireText(title, "opportunity title"),
      amount: money(amount.amount, amount.currency),
      stageId: stage.id,
      createdAt: at,
      updatedAt: at,
    };
    this.opportunities.set(opportunity.id, opportunity);
    this.ledger.append({ type: "crm.opportunity.created", actor: "crm", subject: opportunity.id });
    return { ...opportunity, amount: { ...opportunity.amount } };
  }

  moveOpportunity(opportunityId: string, stageId: string): Opportunity {
    const opportunity = this.opportunities.get(opportunityId);
    if (!opportunity) throw new Error(`opportunity not found: ${opportunityId}`);
    if (!this.stages.has(stageId)) throw new Error(`stage not found: ${stageId}`);
    opportunity.stageId = stageId;
    opportunity.updatedAt = nowIso(this.clock);
    this.ledger.append({ type: "crm.opportunity.moved", actor: "crm", subject: opportunity.id, data: { stageId } });
    return { ...opportunity, amount: { ...opportunity.amount } };
  }

  listOpportunities(): Opportunity[] {
    return Array.from(this.opportunities.values()).map((o) => ({ ...o, amount: { ...o.amount } }));
  }

  /** Weighted pipeline: each open opportunity counts at its stage's probability. */
  pipelineForecast(): PipelineForecast {
    const currency = this.currency ?? "USD";
    const byStage: StageForecast[] = [];
    for (const stage of this.stages.values()) {
      const inStage = Array.from(this.opportunities.values()).filter((o) => o.stageId === stage.id);
      const total = sumMoney(inStage.map((o) => o.amount), currency);
      const weighted = sumMoney(
        inStage.map((o) => money(Math.round(o.amount.amount * stage.probability), currency)),
        currency,
      );
      byStage.push({
        stageId: stage.id,
        stageName: stage.name,
        probability: stage.probability,
        count: inStage.length,
        total,
        weighted,
      });
    }
    const total = sumMoney(Array.from(this.opportunities.values()).map((o) => o.amount), currency);
    const weighted = sumMoney(byStage.map((s) => s.weighted), currency);
    return {
      currency,
      openCount: this.opportunities.size,
      total,
      weighted,
      byStage,
    };
  }
}
