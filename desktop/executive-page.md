# Executive Command Center — page 1

16:9 canvas. Light canvas (#F2F5F8), white cards, navy header (#172B40), teal accent (#176B69). Use default report theme Ghost Warehouse.

| Visual | Field binding |
|---|---|
| Scenario dropdown (single select) | DimScenario[ScenarioKey] |
| Date range slicer | DimDate[Date] (not hierarchy) |
| Card 1 | [Shipped Orders] |
| Card 2 | [Closing Backlog] |
| Card 3 | [Shipment Revenue USD] |
| Card 4 | [Modeled Operating Income USD] |
| Card 5 | [Modeled Operating Margin %] |
| Card 6 | [Shipped Orders vs Baseline %] |
| Line chart | DimDate[Date]; [New Orders], [Shipped Orders] |
| Line chart | DimDate[Date]; [Closing Backlog] |
| Clustered column chart | DimDate[WeekStart]; [Received Units], [Shipped Units] |
| Line chart | DimDate[Date]; [Modeled Operating Income USD] |

Default scenario receiving:optimized. Date slicer full archive. Expected cards: 5681, 4836, 7028809.22, 1788901.36, 25.45%, +14.01%. Explicitly label modeled USD and synthetic archived data. No summing alternate policies. Keep date and scenario filters active on all visuals. Use date axis not date hierarchy. Native design verification pending.
