// Create a query named DimScenario; enable load.
let
    Source = fnLoadCsv("DimScenario.csv", {
        {"ScenarioKey", type text},
        {"Experiment", type text},
        {"Policy", type text},
        {"IsBaseline", Int64.Type}
    })
in
    Source
