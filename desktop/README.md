# Power BI Desktop model bootstrap

Open a **new blank report** in a current Power BI Desktop release. Disable Auto date/time and automatic relationship detection for the current file before applying. In TMDL view, paste the entire contents of `bootstrap.tmdl`, Preview, then Apply. This script creates or replaces the five named model tables, so do not run it over an existing model with unsaved work. Select Home > Refresh; choose Anonymous for https://raw.githubusercontent.com if prompted. The source is pinned to the immutable v1 publication commit. No Neon credentials required.

The model includes five tables (383 records), six many-to-one relationships (fact to dimension, default single direction), 31 explicit measures and typed import partitions. Raw fact columns are hidden; use dimension fields and measures in visuals. The 61-day calendar is intentionally partial; mark as date table manually if accepted, and do not use full-year time intelligence.

In DAX Query view, run `acceptance.dax` and compare with `../validation/expected_kpis.csv` and source audit. Validate the blank multi-policy totals and experiment-specific missing metrics. Save a PBIX only after the native refresh and validation succeed. This bootstrap is generated from the existing M/DAX sources; it has not yet been compiled or executed by Power BI Desktop.
