// Create a query named FactDailyOperations; enable load.
let
    Source = fnLoadCsv("FactDailyOperations.csv", {
        {"Date", type date},
        {"ScenarioKey", type text},
        {"NewOrders", Int64.Type},
        {"ShippedOrders", Int64.Type},
        {"ShippedUnits", Int64.Type},
        {"ReceivedUnits", Int64.Type},
        {"DeferredReceivingUnits", Int64.Type},
        {"PurchaseOrdersCreated", Int64.Type},
        {"OrderedUnits", Int64.Type},
        {"ClosingBacklog", Int64.Type},
        {"ClosingBacklogUnits", Int64.Type}
    })
in
    Source
