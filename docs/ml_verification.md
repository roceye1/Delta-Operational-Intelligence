# Retrospective ML verification

> **Update, December 8, 2026:** the current Power BI deliverable is the 17-page [Full Report](../powerBI/Delta%20Operational%20Intelligence%20-%20Full%20Report.pbix) (dashboards on pages 1-2). Statements below that refer to a four-page report describe the earlier version, now archived in `powerBI/archive/`.

The completed notebook, exported predictions and live Power BI model reconcile across all 258,903 November–December 2025 test flights. Confusion counts are TP 15,880; FP 29,571; FN 41,964; TN 171,488. Export recomputation gives precision 34.94%, recall 27.45%, F1 0.3075, ROC-AUC 0.6373, average precision 0.3196 and Brier score 0.1713.

## Independent fitted-model replay

`outputs/verify_model_scores.py` replays the trusted supplied bundle from eight raw schedule fields, reconstructing its 15 predictors without feeding labels, outcomes or exported probabilities into the scorer. All 258,903 raw/calibrated scores match eight-decimal exports within 5.1e-9. Classifications and risk bands have zero mismatches. The original Python 3.13/sklearn 1.6 environment was not recreated: verification used Python 3.14.8, sklearn 1.9.1 and LightGBM 4.6.0 with a narrowly scoped legacy warning-class adapter. Version warnings and hashes are recorded in [the parity JSON](../outputs/results/model_scoring_parity.json). No retraining or independent SHAP regeneration was performed.

## Live Power BI

The existing four-page executive report now contains MLPredictions with 258,903 rows and 18 columns. A public commit-pinned gzip Web source avoids a local-file refresh dependency. Twenty-two persisted flight-level measures power dynamic KPIs, daily observed/predicted risk, alert-share diagnostics, risk rates, top-ten routes and the confusion matrix. November, December, carrier DL and an airport with no flagged flights were tested in the report. Empty-cohort ratios and LGA destination counts were checked in DAX. Original descriptive pages and their month/year controls were rechecked. The report was saved/reopened and the final four-page PDF rendered and visually inspected, including all ten route rows and the corrected workload label.

## Interpretation

Mean predicted risk is 15.81% versus 22.34% observed. Alerts exceed a hypothetical 20% daily share on 27/61 days; peak share is 28.64%. Earlier EDA/experiments limit independence. Historical input availability at the proposed 60-minute cutoff is unproven. No live intervention effectiveness or savings is established. Full-test ROC-AUC/AP are fixed references, not slicer-dependent metrics.

## Provenance

Model metadata records source SHA-256 `6f59b800a6849ad5e63f1241613aaa890f19577ec55eef22566a70ac7ffe5b92`, matching the public manifest's BTS-derived flight dataset. The reporting data represents public-source portfolio metrics, not confidential airline records. Account-specific Power BI identifiers and private financial workbook originals are excluded from this release.

See [final verification](final_verification_report.md), [model source](../powerBI/model/README.md), [build/field guide](../powerBI/ml_page/BUILD_GUIDE.md) and [plan checklist](project_completion_checklist.md).
