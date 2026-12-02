# Retrospective ML verification

Verified December 2, 2026. Independent portfolio project.

The completed notebook, exported probabilities and reporting data reconcile across 258,903 November–December 2025 test flights. Confusion counts are TP 15,880; FP 29,571; FN 41,964; TN 171,488. ROC-AUC 0.6373, average precision 0.3196, precision 34.94%, recall 27.45% and Brier score 0.1713 were recomputed from exported rows. Five reporting aggregations and the risk-segment summary reconcile.

The notebook parses as JSON, its ordinary Python cells parse, and no error outputs are recorded. No training or independent serialized-model scoring was rerun. Global SHAP aggregates were inspected but not regenerated.

## Power BI observation

The canonical executive report already contains four pages. Its fourth Predictive Intelligence page displays metrics, a risk-segment chart and confusion counts matching the verified exports. Its outdated source-verification note was replaced and a Report saved confirmation observed. The live model contains static ML summary tables and no flight-level prediction table. Importing the flight-level CSV remains pending because the browser file-chooser flow did not expose an upload handle; no ingestion failure is presented as a successful import.

The current summary page must not be described as flight-level interactive reporting. Full-test ROC-AUC and average precision are fixed summary values. The supplied enhanced page guide provides flight-level measures and filter acceptance values for a subsequent import.

## Interpretation

Mean predicted risk is 15.81% versus 22.34% observed. The fixed threshold exceeds the hypothetical 20% daily alert share on 27 of 61 test days. Earlier EDA and validation experiments limit holdout independence; historical schedule availability at the proposed cutoff remains unverified. No intervention effectiveness or savings are established.

Sources: [verification JSON](../outputs/results/independent_export_verification.json), [monthly monitoring](../outputs/results/phase3/monthly_monitoring.csv), [daily workload](../outputs/results/phase3/daily_workload.csv), [build guide](../powerBI/ml_page/BUILD_GUIDE.md).

The saved report was reopened and its updated note persisted. A four-page PDF was exported and its predictive page rendered and visually checked. The model bundle was structurally decoded with estimator classes replaced by inert placeholders: it contains tree parameters, preprocessing categories, thresholds and calibration coefficients, with no flight-level matrix or sensitive-pattern matches found. This is a content inspection, not a scoring parity test.

## Public data provenance

The model metadata source SHA-256 is `6f59b800a6849ad5e63f1241613aaa890f19577ec55eef22566a70ac7ffe5b92`, matching the public flight-data entry in the existing source manifest. That source is derived from public U.S. Bureau of Transportation Statistics Marketing Carrier On-Time Performance data. The carrier, airport, route, daily and monthly exports in this update are derived portfolio metrics from that public flight population, not confidential airline operational records. The existing repository already publishes carrier-by-month operational counts. Financial workbook originals and account-specific Power BI identifiers are not included in this update.
