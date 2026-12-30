import { test } from "node:test";
import assert from "node:assert/strict";

import { money } from "../../app-kit/src/index.ts";
import { createScenario, driverForecast, type ForecastDrivers } from "../src/forecast.ts";

function baseDrivers(): ForecastDrivers {
  return {
    months: 3,
    revenue: {
      startingUnits: 100,
      monthlyUnitGrowthRate: 0.1,
      pricePerUnit: money(5000), // 50.00
    },
    headcount: {
      startingHeadcount: 2,
      monthlyHires: 1,
      fullyLoadedMonthlyCost: money(1000000), // 10,000.00
    },
    workingCapital: {
      daysSalesOutstanding: 30,
      daysPayableOutstanding: 30,
      daysInventoryOutstanding: 0,
    },
    financing: {
      openingCash: money(5000000), // 50,000.00
      annualInterestRate: 0.12,
      monthlyDrawdown: money(0),
    },
  };
}

test("the forecast compounds units and adds hires month by month", () => {
  const result = driverForecast(baseDrivers());
  assert.equal(result.currency, "USD");
  assert.equal(result.months.length, 3);

  // month 1: 100 units at 50.00 = 5,000.00 ; 2 heads * 10,000.00 = 20,000.00
  const m1 = result.months[0]!;
  assert.equal(m1.month, 1);
  assert.equal(m1.units, 100);
  assert.equal(m1.revenue.amount, 500000);
  assert.equal(m1.headcount, 2);
  assert.equal(m1.payroll.amount, 2000000);

  // month 2: 100 * 1.1 = 110 units ; 3 heads
  const m2 = result.months[1]!;
  assert.equal(m2.units, 110);
  assert.equal(m2.revenue.amount, 550000);
  assert.equal(m2.headcount, 3);
  assert.equal(m2.payroll.amount, 3000000);

  // month 3: round(110 * 1.1) = 121 units ; 4 heads
  const m3 = result.months[2]!;
  assert.equal(m3.units, 121);
  assert.equal(m3.revenue.amount, 605000);
  assert.equal(m3.headcount, 4);
  assert.equal(m3.payroll.amount, 4000000);
});

test("working capital and interest follow their drivers", () => {
  const drivers = baseDrivers();
  drivers.months = 1;
  const m1 = driverForecast(drivers).months[0]!;
  // 30/365 * 5,000.00 = 410.96 (41096 minor units, rounded)
  assert.equal(m1.receivables.amount, 41096);
  // 30/365 * 20,000.00 = 1,643.84
  assert.equal(m1.payables.amount, 164384);
  assert.equal(m1.inventory.amount, 0);
  assert.equal(m1.workingCapital.amount, 41096 - 164384);
  // opening cash 50,000.00 * 12% / 12 = 500.00
  assert.equal(m1.interest.amount, 50000);
  // 50,000 + 5,000 - 20,000 - 500 = 34,500.00
  assert.equal(m1.closingCash.amount, 3450000);
});

test("totals sum the months and closing cash is the last month's balance", () => {
  const result = driverForecast(baseDrivers());
  assert.equal(result.totals.revenue.amount, 500000 + 550000 + 605000);
  assert.equal(result.totals.payroll.amount, 2000000 + 3000000 + 4000000);
  assert.equal(result.totals.closingCash.amount, result.months[2]!.closingCash.amount);
  assert.equal(result.totals.drawdown.amount, 0);
});

test("a drawdown adds cash and an overdraft is charged no interest", () => {
  const drivers = baseDrivers();
  drivers.months = 1;
  drivers.financing.openingCash = money(0);
  drivers.financing.monthlyDrawdown = money(500000); // 5,000.00
  const m1 = driverForecast(drivers).months[0]!;
  assert.equal(m1.interest.amount, 0);
  assert.equal(m1.drawdown.amount, 500000);
  // 0 + 5,000.00 + 5,000.00 - 20,000.00 = -10,000.00
  assert.equal(m1.closingCash.amount, -1000000);
});

test("invalid drivers are refused rather than projected", () => {
  assert.throws(() => driverForecast({ ...baseDrivers(), months: 0 }), /months/);
  assert.throws(
    () => driverForecast({ ...baseDrivers(), months: 1.5 }),
    /whole number/,
  );
  const badGrowth = baseDrivers();
  badGrowth.revenue.monthlyUnitGrowthRate = -2;
  assert.throws(() => driverForecast(badGrowth), /growth rate/);
  const badDays = baseDrivers();
  badDays.workingCapital.daysSalesOutstanding = 400;
  assert.throws(() => driverForecast(badDays), /days sales outstanding/);
  const otherCurrency = baseDrivers();
  otherCurrency.headcount.fullyLoadedMonthlyCost = money(1000000, "EUR");
  assert.throws(() => driverForecast(otherCurrency), /currency mismatch/);
});

test("a scenario keeps its name and drivers", () => {
  const scenario = createScenario("  Base case  ", baseDrivers());
  assert.equal(scenario.name, "Base case");
  assert.match(scenario.id, /^scenario_/);
  assert.throws(() => createScenario("   ", baseDrivers()), /name is required/);
});
