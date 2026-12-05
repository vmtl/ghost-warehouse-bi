// Create a query named FactInventorySnapshot; enable load.
let
    Source = fnLoadCsv("FactInventorySnapshot.csv", {
        {"Date", type date},
        {"ScenarioKey", type text},
        {"ClosingInventoryUnits", Int64.Type},
        {"OccupiedLocations", Int64.Type},
        {"EmptyLocations", Int64.Type},
        {"OccupancyPct", Percentage.Type},
        {"VolumeUtilizationPct", Percentage.Type},
        {"OverCapacityLocations", Int64.Type},
        {"ZeroStockActiveSKUs", Int64.Type}
    })
in
    Source
