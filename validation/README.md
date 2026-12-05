# Validation gates

The expected KPI matrix comes from the successful Phase 1 Python artifact (run 47572875755). The release validator compares row counts, keys, scenario/date coverage and all 36 numeric scenario KPI cells (nine per scenario) against this matrix. It also checks the two coverage-specific missing-value contracts.

Desktop acceptance:
1. Load 61/4/106/106/106 rows; verify 6 active single-direction relationships.
2. Make a table visual with ScenarioKey and the nine corresponding DAX measures; compare each row to expected_kpis.csv, with USD exact to cents.
3. Remove ScenarioKey from the visual with multiple policies selected; absolute measures must return blank.
4. Receiving closing backlog 5,534 / 4,836, not a sum across daily balances. Replenishment 8,643 / 8,857. Restrict to first day and compare to source CSV.
5. Receiving occupancy available; replenishment occupancy blank. Replenishment inventory value available; receiving blank.
6. Optimized shipped orders vs baseline approximately +14.01%; predictive approximately -9.03%. Baseline rows 0%; grand total blank.
7. Refresh anonymously from GitHub, save, disconnect internet, reopen and verify interaction.

The automated checks do not execute M or DAX. Desktop validation is still required.
