import { money, newId } from "../../app-kit/src/index.ts";
import type { Money } from "../../app-kit/src/index.ts";

/**
 * Driver-based forecast.
 *
 * The finance slice already reports actuals, budgets, tax and reconciliation.
 * This module projects forward from named drivers instead of a typed-in
 * growth percentage: units and price drive revenue, headcount and cost per
 * head drive payroll, collection and payment days drive working capital, and
 * the opening cash, drawdown and interest rate drive the closing cash.
 *
 * Every amount stays integer minor units (Money). Rounding happens once per
 * monthly figure, deterministically, so the same drivers always produce the
 * same forecast.
 */

export interface RevenueDrivers {
  startingUnits: number;
  /** Monthly unit growth, e.g. 0.05 for 5% a month. May be negative. */
  monthlyUnitGrowthRate: number;
  pricePerUnit: Money;
}

export interface HeadcountDrivers {
  startingHeadcount: number;
  monthlyHires: number;
  fullyLoadedMonthlyCost: Money;
}

export interface WorkingCapitalDrivers {
  daysSalesOutstanding: number;
  daysPayableOutstanding: number;
  daysInventoryOutstanding: number;
}

export interface FinancingDrivers {
  openingCash: Money;
  annualInterestRate: number;
  monthlyDrawdown: Money;
}

export interface ForecastDrivers {
  months: number;
  revenue: RevenueDrivers;
  headcount: HeadcountDrivers;
  workingCapital: WorkingCapitalDrivers;
  financing: FinancingDrivers;
}

export interface ForecastMonth {
  month: number;
  units: number;
  revenue: Money;
  headcount: number;
  payroll: Money;
  receivables: Money;
  payables: Money;
  inventory: Money;
  workingCapital: Money;
  interest: Money;
  drawdown: Money;
  closingCash: Money;
}

export interface ForecastResult {
  currency: string;
  months: ForecastMonth[];
  totals: {
    revenue: Money;
    payroll: Money;
    interest: Money;
    drawdown: Money;
    closingCash: Money;
  };
}

function requireRange(value: number, min: number, max: number, what: string): void {
  if (!Number.isFinite(value) || value < min || value > max) {
    throw new Error(`${what} must be between ${min} and ${max}: ${value}`);
  }
}

function requireSameCurrency(a: Money, b: Money, what: string): void {
  if (a.currency !== b.currency) {
    throw new Error(`${what}: currency mismatch between ${a.currency} and ${b.currency}`);
  }
}

function amount(value: number, currency: string): Money {
  return money(Math.round(value), currency);
}

/**
 * Project the drivers month by month.
 *
 * Definitions, so a reader can check the arithmetic against the numbers:
 *  - month 1 uses the starting units and headcount; each later month applies
 *    the growth rate to units (rounded) and adds the monthly hires.
 *  - receivables = days sales outstanding / 365 * revenue
 *  - inventory   = days inventory outstanding / 365 * payroll (payroll is the
 *    only cost driver this model has)
 *  - payables    = days payable outstanding / 365 * payroll
 *  - working capital = receivables + inventory - payables
 *  - interest    = annual rate / 12 * opening cash, charged only when the
 *    opening cash is positive (no interest is earned on an overdraft)
 *  - closing cash = opening cash + revenue - payroll + drawdown - interest
 */
export function driverForecast(drivers: ForecastDrivers): ForecastResult {
  const { months, revenue, headcount, workingCapital, financing } = drivers;
  if (!Number.isInteger(months) || months < 1 || months > 60) {
    throw new Error(`months must be a whole number between 1 and 60: ${months}`);
  }
  requireRange(revenue.monthlyUnitGrowthRate, -1, 10, "monthly unit growth rate");
  requireRange(financing.annualInterestRate, 0, 1, "annual interest rate");
  if (!Number.isInteger(revenue.startingUnits) || revenue.startingUnits < 0) {
    throw new Error(`starting units must be a non-negative whole number: ${revenue.startingUnits}`);
  }
  if (!Number.isInteger(headcount.startingHeadcount) || headcount.startingHeadcount < 0) {
    throw new Error(`starting headcount must be a non-negative whole number: ${headcount.startingHeadcount}`);
  }
  if (!Number.isInteger(headcount.monthlyHires) || headcount.monthlyHires < 0) {
    throw new Error(`monthly hires must be a non-negative whole number: ${headcount.monthlyHires}`);
  }
  if (revenue.pricePerUnit.amount < 0) throw new Error("price per unit cannot be negative");
  if (headcount.fullyLoadedMonthlyCost.amount < 0) throw new Error("monthly cost per head cannot be negative");
  if (financing.monthlyDrawdown.amount < 0) throw new Error("monthly drawdown cannot be negative");
  requireRange(workingCapital.daysSalesOutstanding, 0, 365, "days sales outstanding");
  requireRange(workingCapital.daysPayableOutstanding, 0, 365, "days payable outstanding");
  requireRange(workingCapital.daysInventoryOutstanding, 0, 365, "days inventory outstanding");

  const currency = revenue.pricePerUnit.currency;
  requireSameCurrency(headcount.fullyLoadedMonthlyCost, revenue.pricePerUnit, "headcount cost");
  requireSameCurrency(financing.openingCash, revenue.pricePerUnit, "opening cash");
  requireSameCurrency(financing.monthlyDrawdown, revenue.pricePerUnit, "monthly drawdown");

  const out: ForecastMonth[] = [];
  let units = revenue.startingUnits;
  let people = headcount.startingHeadcount;
  let cash = financing.openingCash.amount;
  let totalRevenue = 0;
  let totalPayroll = 0;
  let totalInterest = 0;
  let totalDrawdown = 0;

  for (let month = 1; month <= months; month += 1) {
    if (month > 1) {
      units = Math.max(0, Math.round(units * (1 + revenue.monthlyUnitGrowthRate)));
      people += headcount.monthlyHires;
    }
    const revenueMonth = amount(units * revenue.pricePerUnit.amount, currency);
    const payroll = amount(people * headcount.fullyLoadedMonthlyCost.amount, currency);
    const receivables = amount(
      (workingCapital.daysSalesOutstanding / 365) * revenueMonth.amount,
      currency,
    );
    const inventory = amount(
      (workingCapital.daysInventoryOutstanding / 365) * payroll.amount,
      currency,
    );
    const payables = amount((workingCapital.daysPayableOutstanding / 365) * payroll.amount, currency);
    const working = money(receivables.amount + inventory.amount - payables.amount, currency);
    const interest = amount(
      cash > 0 ? cash * (financing.annualInterestRate / 12) : 0,
      currency,
    );
    const closing = cash + revenueMonth.amount - payroll.amount + financing.monthlyDrawdown.amount - interest.amount;

    totalRevenue += revenueMonth.amount;
    totalPayroll += payroll.amount;
    totalInterest += interest.amount;
    totalDrawdown += financing.monthlyDrawdown.amount;
    cash = closing;

    out.push({
      month,
      units,
      revenue: revenueMonth,
      headcount: people,
      payroll,
      receivables,
      payables,
      inventory,
      workingCapital: working,
      interest,
      drawdown: money(financing.monthlyDrawdown.amount, currency),
      closingCash: money(closing, currency),
    });
  }

  return {
    currency,
    months: out,
    totals: {
      revenue: money(totalRevenue, currency),
      payroll: money(totalPayroll, currency),
      interest: money(totalInterest, currency),
      drawdown: money(totalDrawdown, currency),
      closingCash: money(cash, currency),
    },
  };
}

/** A named, reusable driver set so a forecast can be recorded and re-run. */
export interface DriverScenario {
  id: string;
  name: string;
  drivers: ForecastDrivers;
}

export function createScenario(name: string, drivers: ForecastDrivers): DriverScenario {
  const trimmed = name.trim();
  if (!trimmed) throw new Error("scenario name is required");
  return { id: newId("scenario"), name: trimmed, drivers };
}
