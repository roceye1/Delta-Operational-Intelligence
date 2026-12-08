# Live semantic-model source package

This package records the existing canonical executive report's live semantic model: 13 visible tables and 99 measures. The 22 flight-level MLP measures are separate from legacy ML summaries. No account credentials, connection identifiers or tenant/report IDs are included.

## Contents and reconstruction order

1. Restore the seven existing descriptive reporting tables from the repository's `powerBI/vw_*.csv` exports, using the documented date/text/numeric types in the data dictionary and technical documentation. Their upstream raw-data restoration and SQL rebuild are documented in merged PR #2 and the existing backup runbook.
2. Recreate the five calculated tables in `calculated_tables.json`. These are captured expressions, including historical legacy Source_Status text. Legacy ML_Evaluation/ML_RiskSegments source-status labels refer to their original creation; the current verified source status is documented in the final verification report. Page 4 uses the flight-level fact for interactive rates, not those fixed summaries.
3. Import MLPredictions with `../ml_page/MLPredictions_Web.pq`. The nine-field public reporting projection becomes 18 typed/derived fields. Do not confuse the nine-field reporting projection with the original full schedule-based scoring export.
4. Apply the measure files under `measure_batches/` in numeric order. Batches follow measure dependencies; each script uses `createOrReplace` with existing-table references. `measures.tmdl` is the complete inventory but should not be applied as one fresh-model transaction when dependent measures do not yet exist. The original live insertion used staged batches for the same reason.
5. Recreate only the required business relationships from `relationships.json`, checking the two reciprocal financial relationship records as preserved in the original model. The three local-date records have generated names omitted and may be generated automatically by Power BI. MLPredictions intentionally has no business relationship to DimMonth or the seven descriptive aggregate tables.
6. Bind the predictive visuals using `../ml_page/BUILD_GUIDE.md`, then run `verify_model.dax` and the listed cohort tests. The file package does not encode all report formatting, account connections or saved-bookmark metadata; the 17-page PBIX and PDF in `../report/` show the finished result.

`measure_inventory.json` preserves table, name, expression, format and display folder for all 99 measures, with expression whitespace normalized. All records match the captured INFO.VIEW.MEASURES export after normalization; the combined comparison fingerprint is `8e383a38`. The fingerprint is an audit comparison, not a cryptographic security checksum. Individual expression fingerprints and release SHA-256 manifests are supplied separately.

The current report uses alphabetical presentation order within the top-ten routes selected by flagged volume. Its table totals describe those ten routes, while the KPI cards describe the currently selected fact cohort. The final PDF displays all ten rows. Cohort shares must not be interpreted as approved network-wide review capacity.
