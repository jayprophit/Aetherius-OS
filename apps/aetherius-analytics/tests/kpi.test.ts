import { describe, it } from "node:test";
import assert from "node:assert/strict";
import { Analytics } from "../src/domain.ts";

describe("Analytics KPI contract", () => {
  it("defines a KPI with unit, source, target and direction", () => {
    const analytics = new Analytics();
    const kpi = analytics.defineKpi({
      name: "Monthly recurring revenue",
      unit: "currency",
      source: "commerce.order_paid",
      target: 1_000_000,
    });
    assert.match(kpi.id, /^kpi_/);
    assert.equal(kpi.unit, "currency");
    assert.equal(kpi.target, 1_000_000);
    assert.equal(kpi.lowerIsBetter, false);
    assert.equal(analytics.listKpis().length, 1);
    assert.throws(() => analytics.defineKpi({ name: " ", unit: "count", source: "x" }), /name is required/);
    assert.throws(() => analytics.defineKpi({ name: "Bad unit", unit: "widgets" as unknown as "count", source: "x" }), /invalid KPI unit/);
    assert.throws(() => analytics.defineKpi({ name: "No source", unit: "count", source: " " }), /source is required/);
    assert.throws(
      () => analytics.defineKpi({ name: "monthly recurring revenue", unit: "currency", source: "dup" }),
      /KPI already exists/,
    );
  });

  it("records samples and summarises the latest value, delta and target", () => {
    const analytics = new Analytics();
    const kpi = analytics.defineKpi({ name: "Active accounts", unit: "count", source: "accounts", target: 100 });
    assert.deepEqual(analytics.kpiSummary(kpi.id), {
      definition: kpi,
      samples: 0,
      latest: null,
      previous: null,
      delta: null,
      meetsTarget: null,
    });

    analytics.recordKpi(kpi.id, 80, "2026-01-01T00:00:00.000Z");
    analytics.recordKpi(kpi.id, 95, "2026-02-01T00:00:00.000Z");
    let summary = analytics.kpiSummary(kpi.id);
    assert.equal(summary.samples, 2);
    assert.equal(summary.latest, 95);
    assert.equal(summary.previous, 80);
    assert.equal(summary.delta, 15);
    assert.equal(summary.meetsTarget, false);

    analytics.recordKpi(kpi.id, 105, "2026-03-01T00:00:00.000Z");
    summary = analytics.kpiSummary(kpi.id);
    assert.equal(summary.latest, 105);
    assert.equal(summary.delta, 10);
    assert.equal(summary.meetsTarget, true);
    assert.equal(analytics.kpiSamplesFor(kpi.id).length, 3);
    assert.throws(() => analytics.recordKpi("kpi_missing", 1), /KPI not found/);
    assert.throws(() => analytics.recordKpi(kpi.id, Number.NaN), /finite number/);
  });

  it("honours lowerIsBetter for targets and reports every KPI", () => {
    const analytics = new Analytics();
    const churn = analytics.defineKpi({
      name: "Churn rate",
      unit: "percent",
      source: "accounts.churn",
      target: 5,
      lowerIsBetter: true,
    });
    const revenue = analytics.defineKpi({ name: "Revenue", unit: "currency", source: "commerce" });
    analytics.recordKpi(churn.id, 7);
    analytics.recordKpi(revenue.id, 250_000);

    assert.equal(analytics.kpiSummary(churn.id).meetsTarget, false);
    assert.equal(analytics.kpiSummary(revenue.id).meetsTarget, null);

    analytics.recordKpi(churn.id, 4);
    assert.equal(analytics.kpiSummary(churn.id).meetsTarget, true);

    const report = analytics.kpiReport();
    assert.equal(report.length, 2);
    assert.deepEqual(report.map((row) => row.definition.name), ["Churn rate", "Revenue"]);
    assert.throws(() => analytics.kpiSummary("kpi_missing"), /KPI not found/);
    assert.throws(() => analytics.kpiSamplesFor("kpi_missing"), /KPI not found/);
  });
});
