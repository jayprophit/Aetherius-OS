import { EventLedger, newId, nowIso } from "../../app-kit/src/index.ts";

export interface Dashboard {
  id: string;
  name: string;
  widgets: string[];
}

export interface Report {
  id: string;
  name: string;
  format: "pdf" | "csv" | "json";
}

export interface AnalyticsOptions {
  ledger?: EventLedger;
  clock?: () => Date;
}

/**
 * The KPI contract.
 *
 * A KPI is a named number with a unit, a named data source, an optional
 * target and a direction. Samples are recorded against it over time, so a
 * dashboard can show the latest value, the change from the previous sample
 * and whether the target is met — without the screen deciding any of that.
 */
export type KpiUnit = "currency" | "count" | "ratio" | "percent";

export interface KpiDefinition {
  id: string;
  name: string;
  unit: KpiUnit;
  /** Where the number comes from, e.g. an event type or module name. */
  source: string;
  target: number | null;
  lowerIsBetter: boolean;
  createdAt: string;
}

export interface KpiSample {
  kpiId: string;
  value: number;
  at: string;
}

export interface KpiSummary {
  definition: KpiDefinition;
  samples: number;
  latest: number | null;
  previous: number | null;
  delta: number | null;
  meetsTarget: boolean | null;
}

const KPI_UNITS: readonly KpiUnit[] = ["currency", "count", "ratio", "percent"];

export class Analytics {
  private readonly dashboards = new Map<string, Dashboard>();
  private readonly reports = new Map<string, Report>();
  private readonly kpis = new Map<string, KpiDefinition>();
  private readonly kpiSamples = new Map<string, KpiSample[]>();
  private readonly ledger: EventLedger;
  private readonly clock: () => Date;

  constructor(options: AnalyticsOptions = {}) {
    this.ledger = options.ledger ?? new EventLedger();
    this.clock = options.clock ?? (() => new Date());
  }

  createDashboard(name: string, widgets: string[]): Dashboard {
    const dashboard: Dashboard = { id: newId("dashboard"), name, widgets };
    this.dashboards.set(dashboard.id, dashboard);
    this.ledger.append({ type: "analytics.dashboard.created", actor: "analytics", subject: dashboard.id });
    return dashboard;
  }

  createReport(name: string, format: Report["format"]): Report {
    const report: Report = { id: newId("report"), name, format };
    this.reports.set(report.id, report);
    this.ledger.append({ type: "analytics.report.created", actor: "analytics", subject: report.id });
    return report;
  }

  listDashboards(): Dashboard[] {
    return Array.from(this.dashboards.values());
  }

  listReports(): Report[] {
    return Array.from(this.reports.values());
  }

  defineKpi(input: {
    name: string;
    unit: KpiUnit;
    source: string;
    target?: number;
    lowerIsBetter?: boolean;
  }): KpiDefinition {
    const name = input.name.trim();
    if (!name) throw new Error("KPI name is required");
    if (!KPI_UNITS.includes(input.unit)) throw new Error(`invalid KPI unit: ${input.unit}`);
    const source = input.source.trim();
    if (!source) throw new Error("KPI source is required");
    const target = input.target ?? null;
    if (target !== null && !Number.isFinite(target)) throw new Error(`invalid KPI target: ${target}`);
    if (Array.from(this.kpis.values()).some((k) => k.name.toLowerCase() === name.toLowerCase())) {
      throw new Error(`KPI already exists: ${name}`);
    }
    const definition: KpiDefinition = {
      id: newId("kpi"),
      name,
      unit: input.unit,
      source,
      target,
      lowerIsBetter: input.lowerIsBetter ?? false,
      createdAt: nowIso(this.clock),
    };
    this.kpis.set(definition.id, definition);
    this.kpiSamples.set(definition.id, []);
    this.ledger.append({ type: "analytics.kpi.defined", actor: "analytics", subject: definition.id });
    return { ...definition };
  }

  recordKpi(kpiId: string, value: number, at?: string): KpiSample {
    if (!this.kpis.has(kpiId)) throw new Error(`KPI not found: ${kpiId}`);
    if (!Number.isFinite(value)) throw new Error(`KPI value must be a finite number: ${value}`);
    const sample: KpiSample = { kpiId, value, at: at ?? nowIso(this.clock) };
    this.kpiSamples.get(kpiId)!.push(sample);
    this.ledger.append({ type: "analytics.kpi.recorded", actor: "analytics", subject: kpiId });
    return { ...sample };
  }

  listKpis(): KpiDefinition[] {
    return Array.from(this.kpis.values()).map((k) => ({ ...k }));
  }

  kpiSamplesFor(kpiId: string): KpiSample[] {
    const samples = this.kpiSamples.get(kpiId);
    if (!samples) throw new Error(`KPI not found: ${kpiId}`);
    return samples.map((s) => ({ ...s }));
  }

  kpiSummary(kpiId: string): KpiSummary {
    const definition = this.kpis.get(kpiId);
    if (!definition) throw new Error(`KPI not found: ${kpiId}`);
    const samples = this.kpiSamples.get(kpiId) ?? [];
    const latest = samples.length > 0 ? samples[samples.length - 1].value : null;
    const previous = samples.length > 1 ? samples[samples.length - 2].value : null;
    const delta = latest !== null && previous !== null ? latest - previous : null;
    let meetsTarget: boolean | null = null;
    if (latest !== null && definition.target !== null) {
      meetsTarget = definition.lowerIsBetter ? latest <= definition.target : latest >= definition.target;
    }
    return {
      definition: { ...definition },
      samples: samples.length,
      latest,
      previous,
      delta,
      meetsTarget,
    };
  }

  kpiReport(): KpiSummary[] {
    return Array.from(this.kpis.keys()).map((id) => this.kpiSummary(id));
  }
}
