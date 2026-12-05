# Semantic model — v1 implementation contract

Import five tables using the Power Query scripts. Disable automatic date/time in Current File options and inspect any automatically created relationships. Create exactly these six active relationships (1:*; single direction from dimension to fact).

| One side | Many side |
|---|---|
| DimDate[Date] | FactDailyOperations[Date] |
| DimDate[Date] | FactInventorySnapshot[Date] |
| DimDate[Date] | FactFinancialPerformance[Date] |
| DimScenario[ScenarioKey] | FactDailyOperations[ScenarioKey] |
| DimScenario[ScenarioKey] | FactInventorySnapshot[ScenarioKey] |
| DimScenario[ScenarioKey] | FactFinancialPerformance[ScenarioKey] |

No fact-to-fact links. Keys are unique on the dimension side; facts have a unique composite Date + ScenarioKey. Hide fact keys and raw numeric columns from report view after measures are created; use dimension fields for slicers. Set identifiers, Year, Month, IsBaseline and IsObservedOperatingDay to Don't summarize. Use ISO dates, YearMonth (YYYY-MM), WeekStart (Monday). DimDate contains every date in the 61-day observed window. Mark it as date table if Desktop accepts it; do not use classic full-year time intelligence until a full-year calendar is intentionally added. Date arithmetic in the starter measures uses observed fact dates.

Default executive page: single-select ScenarioKey = receiving:control (or optimized). Alternative arms are never additive. Comparison page: select one Experiment and display policies side by side. Absolute KPI totals return blank unless exactly one scenario is in context. Missing inventory/financial observations remain blank. Snapshot measures select the last observed fact date inside the current filter, not the last calendar date or last nonblank metric date.

Validation: five loaded tables, 383 rows; see validation/expected_kpis.csv and dax/README.md. Desktop model is not yet implemented or tested.
