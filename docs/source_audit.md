# Source audit — December 5, 2026

Pinned source: `vmtl/ghost-warehouse@b2b82f0645067fec9754c2e5226b96305949ad3e`. Five GitHub JSON files retrieved and inspected directly. The source paths and blob hashes are pinned in `scripts/build_data.py`.

A JavaScript reconciliation against actual source content passed 1,973 checks (date alignment, unique scenario dates, matched demand fingerprints, overlapping operations, inventory and financial fields). This is cross-archive consistency, not independent validation of the original simulation or a live database audit. The first comparison exposed a currency unit mismatch in the audit logic: receiving commitments and portfolio snapshot monetary fields are dollars; replenishment and financial-workspace monetary fields are integer cents. Correct conversion eliminated the 54 comparison mismatches. No source was edited.

| Experiment | Policy | Days | New orders | Shipped orders | Received units | Closing backlog | Revenue USD | Modeled income USD | Commitments USD |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Receiving | Control | 26 | 10517 | 4983 | 17406 | 5534 | 5952779.57 | 1430357.72 | 10075986.43 |
| Receiving | Optimized | 26 | 10517 | 5681 | 22501 | 4836 | 7028809.22 | 1788901.36 | 10075986.43 |
| Replenishment | Static | 27 | 6178 | 2371 | 16854 | 8643 | 2592812.57 | 297426.45 | 6368674.87 |
| Replenishment | Predictive | 27 | 6178 | 2157 | 14038 | 8857 | 2333040.86 | 211153.26 | 11065545.07 |

Receiving dates: 2025-12-01 to 2025-12-30. Replenishment: 2025-12-31 to 2026-01-30. 53 observed dates, 106 alternative scenario-day observations, 61 calendar dates. Do not sum alternative policies. All business data synthetic. No historical SKU-level observations were inferred.

Python unit tests use synthetic fixtures; actual-source Python extraction is pending because the local execution environment cannot resolve raw.githubusercontent.com. GitHub Actions will serve as the end-to-end release gate. No Neon queries, production edits, or deploys were performed.
