// Create a query named DimDate; enable load.
let
    Source = fnLoadCsv("DimDate.csv", {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", Int64.Type},
        {"YearMonth", type text},
        {"WeekStart", type date},
        {"IsObservedOperatingDay", Int64.Type}
    })
in
    Source
