# Ghost Warehouse | Enterprise Intelligence v2.1.2

**Author:** Eric Williams  
**Status:** Native refresh and audit functionality accepted by the author on December 10, 2026. Both distribution artifacts uploaded and verified; visual evidence and final publication pending.  
**Scope:** Independent synthetic automotive-parts warehouse research, December 1, 2025–January 30, 2026. Not production or customer data.

## Download and open

- [Interactive Power BI report (.pbix)](../../Ghost_Warehouse_Enterprise_Intelligence_v2.1.2.pbix?raw=true) — download this single file and open in a compatible current Power BI Desktop version on Windows. Historical data is embedded; no extra files or credentials required. Refresh uses the same embedded snapshot, not a live source.
- [Complete editable Power BI Project (.zip)](../../GhostWarehouse_Enterprise_Intelligence_v2.1.2_Offline.zip?raw=true) — extract all files into a new folder, then open `GhostWarehouse.pbip`. Refresh and save if necessary. Optional for technical reviewers.

Both files match the original local Git blob hashes and passed ZIP integrity checks. See the release manifest for SHA-256 checksums. These branch-relative links will remain valid after merge.

## Business problem

Evaluate how receiving and replenishment policies affect order fulfillment, backlog, storage capacity and modeled financial outcomes. Compare alternatives within each experiment, not across independent date windows or by summing counterfactual policies.

| Within-experiment outcome | Receiving control | Receiving optimized | Replenishment static | Replenishment predictive |
|---|---:|---:|---:|---:|
| Shipped orders | 4,983 | 5,681 | 2,371 | 2,157 |
| Closing backlog (orders) | 5,534 | 4,836 | 8,643 | 8,857 |
| Shipment revenue (modeled USD) | 5,952,779.57 | 7,028,809.22 | 2,592,812.57 | 2,333,040.86 |
| Modeled operating income (USD) | 1,430,357.72 | 1,788,901.36 | 297,426.45 | 211,153.26 |
| Modeled operating margin | 24.03% | 25.45% | 11.47% | 9.05% |
| Purchase commitments (USD) | 10,075,986.43 | 10,075,986.43 | 6,368,674.87 | 11,065,545.07 |

- Optimized receiving shipped 698 more orders (+14.01%) at identical modeled purchase commitments and reduced closing backlog by 698 orders. Closing occupancy declined from 83.07% to 73.80%. Modeled operating income increased by $358,543.64.
- Predictive replenishment shipped 214 fewer orders (-9.03%), increased closing backlog by 214 orders and increased purchase commitments by $4,696,870.20 relative to static. Modeled operating income fell by $86,273.19.
- Recommend further controlled testing of optimized receiving and reviewing predictive reorder parameters, lead times and constraints before adopting the predictive policy. These are simulation findings, not realized savings or causal evidence from a live facility.

## Semantic model diagram

![Source-derived five-table semantic model](semantic-model.svg)

The diagram is reconstructed from the accepted archive's TMDL table and relationship definitions, not a screenshot of the native Model view. It shows the six single-direction dimension-to-fact relationships.

## Engineering architecture

Pinned Ghost Warehouse research archives -> Python ETL and source reconciliation -> five versioned CSV extracts -> Power Query M literal typed import partitions -> Power BI star schema -> 31 explicit DAX measures -> seven PBIR pages.

The original data-engineering pipeline is retained in this repository. The accepted report embeds the immutable archive to support offline refresh; it does not claim a live GitHub or database connection. Regenerating the upstream snapshot does not automatically update this report. Raw fact fields are hidden in report view; scenario and date dimensions filter each fact through six many-to-one relationships. Date coverage is partial, not an annual calendar. Two scenario display columns preserve original keys. Multi-policy totals for guarded measures are blank.

| Report page | Purpose |
|---|---|
| Executive Command Center | Operational and financial scorecard |
| Fulfillment & Operations | Demand, shipments, backlog and receiving |
| Inventory & Capacity | Closing snapshots, storage pressure and exceptions |
| Financial Intelligence | Modeled profit, margins, commitments and value |
| Policy Experiment Analysis | Compare baseline and alternative within an experiment |
| Operational Drill-through | Investigate date and scenario detail |
| Data Quality & Methodology | Lineage, benchmark and coverage disclosures |

Five tables, 383 source rows, six relationships, 31 measures, 93 report visual definitions (including navigation and text). Each analytical page has independent slicers. Capacity and value coverage differ by experiment; missing observations remain blank, not zero. Purchase commitments are not paid expenses, modeled operating income is not realized profit, and historical SKU/employee detail is unavailable.

## Release and acceptance

The author confirmed that v2.1.2 opened, refreshed without cyclic references, and that the audit features work as intended. Earlier v1 executive metrics reconciled in native Desktop. The v2.1 and v2.1.1 cyclic reference failures were avoided by independent embedded typed tables; the exact prior runtime cause remains undetermined. No independent Windows runtime is available to the automated build environment.

The packaged source includes the original five CSVs with Git blob hashes, benchmark matrix, DAX acceptance queries, and build validation notes. The upstream build previously passed 1,973 checks and 36 additional KPI checks. v2.1.2 independently matched five source hashes and 28 totals. Do not interpret these counts as native tests of all interactions.

### Distribution gate
- [x] Author reports native refresh and audit functionality working.
- [x] Upload exact accepted source ZIP; verify archive identity against manifest.
- [x] Export and upload native PBIX; verify package integrity and identity.
- [ ] Independently evidence reopening the exported PBIX with cached data and report pages.
- [x] Produce a source-derived semantic model diagram from the verified project archive.
- [x] Receive a native seven-page PDF export from the author.
- [ ] Correct and re-export pages 5 and 6: the PDF scorecard and both detail tables show only dimension columns. Saved PBIX metadata confirms all 21 table measure projections are inactive. Policy comparison chart category labels also do not appear in the PDF; verify visibility in Desktop.
- [ ] Publish final gallery after visual defects are corrected. Native Model view screenshot optional (source-derived diagram is labeled).
- [ ] Record explicit date/policy filter, navigation and drill-through checks if not already covered by author audit.
- [ ] Review public case study and portfolio links; publish only after artifacts verified.

Source snapshot: https://github.com/vmtl/ghost-warehouse-bi/tree/0ebd319fb56546ef29b57318d71f83222664e540/data/public/v1

Upstream archive: https://github.com/vmtl/ghost-warehouse/tree/b2b82f0645067fec9754c2e5226b96305949ad3e

See [manifest](manifest.json) for the exact accepted package. Historical Desktop bootstrap remains a development reference, not the accepted offline model.
