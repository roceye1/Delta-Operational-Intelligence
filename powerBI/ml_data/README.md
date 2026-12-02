# Predictive reporting data

`report_predictions_2025.csv.gz` is a losslessly compressed reporting projection of all 258,903 verified November–December 2025 test rows. It contains flight date/number, operating carrier, origin/destination, calibrated model probability, alert flag, actual-delay flag and the original risk band. These portfolio observations derive from public BTS data.

Route and confusion indicators are derived in Power Query. Schedule fields and raw model probabilities remain in the original full prediction export and are unnecessary for the report visuals. `report_data_manifest.json` records the source and report hashes, exact columns and row count. No customer data, credentials or Power BI account identifiers are included.

The reporting extract supports retrospective analysis and does not establish live prediction availability or intervention effectiveness.
