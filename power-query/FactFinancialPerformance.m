// Create a query named FactFinancialPerformance; enable load.
let
    Source = fnLoadCsv("FactFinancialPerformance.csv", {
        {"Date", type date},
        {"ScenarioKey", type text},
        {"ShipmentRevenueUSD", Currency.Type},
        {"ModeledOperatingIncomeUSD", Currency.Type},
        {"PurchaseCommitmentsUSD", Currency.Type},
        {"ClosingInventoryValueUSD", Currency.Type},
        {"ModeledDailyCarryingCostUSD", Currency.Type},
        {"ClosingBacklogValueUSD", Currency.Type}
    })
in
    Source
