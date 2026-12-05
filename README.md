# Ghost Warehouse BI — Enterprise Decision Intelligence

Phase 1 starter for a native Power BI report using the public, synthetic Ghost Warehouse research archives. No Neon account, database credentials or paid infrastructure are needed. This is not yet a finished Power BI report.

## Reproduce

Python 3.12 recommended; standard library only.

```sh
python -m unittest discover -s tests -v
python scripts/build_data.py
```

The script downloads five immutable source files, checks Git blob hashes, reconciles the matching evidence, and writes five CSVs plus `manifest.json` to `data/processed/`. Re-run with `--offline` after the initial successful download. The GitHub Actions workflow also builds and uploads the extracts as an artifact; it does not commit them or deploy a website. Publish verified CSVs to a versioned public release or dedicated data directory in a later step for credential-free report refresh.

## Model

`DimDate` and `DimScenario` filter three fact tables at scenario-day grain. No fact-to-fact links. The four policy arms are alternatives, not additive business segments. All financial amounts are modeled USD, not realized profit. The primary data source is the pinned Ghost Warehouse revision; the report must not invent missing operating days or SKU-level detail.

- [Data dictionary and model rules](docs/data_dictionary.md)
- [Source audit](docs/source_audit.md)
- Source project: https://github.com/vmtl/ghost-warehouse/tree/b2b82f0645067fec9754c2e5226b96305949ad3e

## Status

Source audit performed on actual GitHub JSON using JavaScript. Python extraction logic passed five local synthetic-fixture tests. The Python download/build against actual remote data must still pass GitHub Actions before extracts are released. Native Power BI import, DAX, visual design and public distribution are future phases.
