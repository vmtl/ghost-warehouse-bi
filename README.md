# Ghost Warehouse BI — Enterprise Decision Intelligence

Archive-backed Power BI decision intelligence using public, synthetic Ghost Warehouse research archives. No Neon account, database credentials or paid infrastructure required. The author has accepted native refresh and audit functionality in the seven-page v2.1.3 offline project; all four distribution artifacts are verified; portfolio publication is pending.

## Download the report

- [Interactive Power BI dashboard (.pbix)](Ghost_Warehouse_Enterprise_Intelligence_v2.1.3.pbix?raw=true) — standalone offline report for Power BI Desktop on Windows.
- [Editable Power BI project (.zip)](GhostWarehouse_Enterprise_Intelligence_v2.1.3_Offline.zip?raw=true) — optional complete project source. Extract before opening the PBIP.

- [Native seven-page PDF](Ghost_Warehouse_Enterprise_Intelligence_v2.1.3.pdf?raw=true) — no Power BI installation required.
- [Dashboard image gallery (.zip)](GhostWarehouse_PowerBI_Gallery_v2.1.3.zip?raw=true) — seven native report page images.

## Reproduce

Python 3.12 recommended; standard library only.

```sh
python -m unittest discover -s tests -v
python scripts/build_data.py
```

The script downloads five immutable source files, checks Git blob hashes, reconciles the matching evidence, and writes five CSVs plus `manifest.json` to `data/processed/`. Re-run with `--offline` after the initial successful download. GitHub Actions builds and uploads the extracts, validates expected KPIs, then publishes a versioned snapshot at `data/public/v1/` on main or verifies that an existing snapshot is byte-identical. It never deploys a website.

## Model

`DimDate` and `DimScenario` filter three fact tables at scenario-day grain. No fact-to-fact links. The four policy arms are alternatives, not additive business segments. All financial amounts are modeled USD, not realized profit. The primary data source is the pinned Ghost Warehouse revision; the report must not invent missing operating days or SKU-level detail.

- [Data dictionary and model rules](docs/data_dictionary.md)
- [Source audit](docs/source_audit.md)
- Source project: https://github.com/vmtl/ghost-warehouse/tree/b2b82f0645067fec9754c2e5226b96305949ad3e

## Status

Source audit performed on actual GitHub JSON using JavaScript. Python extraction logic passed five local synthetic-fixture tests. The actual-source Python build passed 1,973 checks and generated 383 rows; release validation passed 36 additional KPI checks. The public v1 extracts were published at commit `0ebd319fb56546ef29b57318d71f83222664e540` and all six published blobs match the first validated workflow artifact byte for byte. See [successful workflow](https://github.com/vmtl/ghost-warehouse-bi/actions/runs/47574599648). The initial native semantic model and executive KPI reconciliation passed. The v2.1.3 offline report has been built and the author confirmed successful native refresh and audit functionality.

## Desktop starter

- [Public data v1](data/public/v1/)
- [Power Query M import](power-query/README.md)
- [Semantic model contract](semantic-model/README.md)
- [Starter DAX measures](dax/README.md)
- [KPI validation and acceptance](validation/README.md)

## Current report release

- [v2.1.3 case study, engineering architecture and release checklist](releases/v2.1.3/README.md)
- [Release manifest and package checksum](releases/v2.1.3/manifest.json)

The Desktop starter above is historical development scaffolding. The accepted report uses embedded typed archive data for reproducible offline refresh. All four distribution artifacts are uploaded and verified; native PDF and scorecard evidence confirm the corrected visuals. Independent PBIX reopen and explicit drill-through evidence, plus final publication, remain pending; no live Power BI Service deployment.
