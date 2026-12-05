# Initial semantic model and data dictionary

| Table | Grain / key | Expected rows |
|---|---|---:|
| DimDate | One calendar date; Date | 61 |
| DimScenario | Experiment and policy; ScenarioKey | 4 |
| FactDailyOperations | Date + ScenarioKey | 106 |
| FactInventorySnapshot | Date + ScenarioKey | 106 |
| FactFinancialPerformance | Date + ScenarioKey | 106 |

Use one-to-many single-direction relationships from each dimension to each fact on its corresponding key. Mark DimDate as date table. All facts have Date (date) and ScenarioKey (text). No fact-to-fact relationships. No product, employee or supplier filters on scenario-day aggregates. Select one scenario for absolute totals or display policy arms separately. Compare only arms in the same experiment. Missing values are blank, never zero-filled.

## Dimensions

- DimDate: Date, Year (integer), Month (integer), YearMonth (text), WeekStart (Monday date), IsObservedOperatingDay (0/1; any archived operating observation, not a scenario-specific count).
- DimScenario: ScenarioKey, Experiment, Policy (text); IsBaseline (0/1). Receiving control and replenishment static are their respective baselines.

## FactDailyOperations

| Column | Type | Aggregation / meaning |
|---|---|---|
| NewOrders | Integer | Sum within one policy; incoming orders |
| ShippedOrders | Integer | Sum; shipped orders, may include earlier demand |
| ShippedUnits | Integer | Sum |
| ReceivedUnits | Integer | Sum |
| DeferredReceivingUnits | Integer | Sum of daily deferrals, may repeat units |
| PurchaseOrdersCreated | Integer | Sum |
| OrderedUnits | Integer | Sum |
| ClosingBacklog | Integer | Last observed snapshot within a scenario, never sum across dates |
| ClosingBacklogUnits | Nullable integer | Last observed snapshot; replenishment only |

## FactInventorySnapshot

All values are snapshots, not additive over time. Use latest available selected date per scenario; do not silently substitute a previous value for a missing metric on that date.

| Column | Type | Coverage |
|---|---|---|
| ClosingInventoryUnits | Integer | Both experiments |
| OccupiedLocations, EmptyLocations, OverCapacityLocations | Nullable integer | Receiving only |
| OccupancyPct, VolumeUtilizationPct | Nullable decimal fraction (0–1 for ordinary percentages) | Receiving only; format as percentage |
| ZeroStockActiveSKUs | Nullable integer | Replenishment only |

## FactFinancialPerformance

All monetary fields in USD, two decimal places; use fixed decimal currency type in Power Query.

| Column | Aggregation / meaning |
|---|---|
| ShipmentRevenueUSD | Sum within one policy; modeled shipment revenue |
| ModeledOperatingIncomeUSD | Sum; modeled, not realized profit |
| PurchaseCommitmentsUSD | Sum; commitments, not cash expenses |
| ClosingInventoryValueUSD | Last observed snapshot; replenishment only |
| ModeledDailyCarryingCostUSD | Sum of observed daily costs; replenishment only |
| ClosingBacklogValueUSD | Last observed snapshot; replenishment only |

Ratios: calculate shipment-to-demand as sum(shipped)/sum(new orders), not an average of daily percentages or an on-time delivery rate. Operating margin = sum(modeled income)/sum(revenue). Partial periods must be labeled and compared using coverage or per-observed-day metrics when appropriate. The source does not support year-over-year comparisons.
