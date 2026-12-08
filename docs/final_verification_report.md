# Final verification report


Verified December 2, 2026 (America/New_York). Independent portfolio project; not affiliated with Delta Air Lines.

## Result and evidence

The three portfolio phases and the Power BI report are complete (the report was rebuilt as a 17-page file on December 8, 2026; see the update section below). Verification separates new independent checks from saved notebook output and prior recorded pipeline evidence.

| Check | Result | Evidence |
|---|---|---|
| Original operational/financial/fuel restoration and isolated pipeline rebuild | Prior merged PR records LFS hashes, processed-byte parity and seven view reconciliations; not rerun from raw inputs in this session | [PR #2](https://github.com/roceye1/Delta-Operational-Intelligence/pull/2), source manifest and restoration runbook |
| Current seven public reporting CSVs | All seven pass; operational views reconcile to 1,626,898 total, 1,600,753 eligible and 311,211 delayed arrivals | `outputs/results/reporting_exports_reverification.json` |
| EDA notebook | 26/26 saved code cells executed, zero saved errors; inspected, not rerun | `notebooks/01_exploration.ipynb` |
| Modeling notebook | 20 saved code cells executed, zero saved errors; Python cells parse | `notebooks/02_delay_prediction.ipynb` |
| Exported prediction metrics and aggregates | Independently recomputed across 258,903 rows; confusion, calibration, risk and reporting aggregates reconcile | `outputs/results/independent_export_verification.json` |
| Fitted-model replay | All 258,903 rows scored from schedule inputs only; maximum raw error 4.9999791e-9, calibrated error 4.9999111e-9; zero classification/risk-band mismatches | `outputs/verify_model_scores.py`, `outputs/results/model_scoring_parity.json` |
| Public reporting projection | 258,903 rows, nine source columns, immutable public gzip source; 18 typed/derived model fields | `powerBI/ml_data/report_data_manifest.json`, Web query |
| Live persisted DAX | 21 principal measures directly tested without temporary DEFINE overrides; dynamic confusion measure separately checked in the matrix | `outputs/results/powerbi_model_checks.json` |
| Full measure inventory | All 99 table/name/expression/format/folder records match captured live inventory after expression whitespace normalization | `powerBI/model/measure_inventory.json`; combined audit fingerprint `8e383a38` (non-cryptographic comparison) |
| Monthly UI cohorts | November 128,565/21,860/6,343 and December 130,338/23,591/9,537 flights/alerts/TP; matrix values and workload cards change consistently | Model checks and monthly CSV |
| Carrier and zero-alert UI cohorts | DL 165,490 flights, 31,717 alerts, TP 10,784; origin ABE 166 flights/zero alerts gives blank precision and lift | Model checks and carrier CSV |
| LGA and empty cohort | Destination LGA 12,544 flights/2,826 alerts; impossible origin precision BLANK in DAX | Model checks and LGA CSV |
| Descriptive regression | Executive 1,626,898 flights/81% displayed OTA; September 135,028 flights/16,861 delays/87% displayed OTA; operational charts populated; FY2025 revenue 63,364M/income 5,822M; FY2024 slicer 61.64B/6.00B/9.73% | Live report and reporting-source recheck |
| Save/reopen/export | Report saved and reopened; final all-cohort view; PDF export; all ten route rows, corrected Days above 20% caption, complete limitations note and charts visually checked | PDF and predictive screenshot |
| Business proposal | Evidence, RACI, processes, hypotheses, requirements, acceptance gates, change risks and hypothetical scenarios completed | `docs/business_analysis_case.md` |

The source manifest and merged PR history were reviewed. The repository issues listing contained two closed merged pull requests and no open standalone issue tasks at this check. Charter phases, documentation follow-ups and the predictive field guide are mapped in the completion checklist.

## Reproduction and interpretation boundaries

The independent scorer used Python 3.14.8, LightGBM 4.6.0, sklearn 1.9.1, pandas 3.0.6, numpy 2.5.3 and joblib 1.6.0. A narrow adapter maps sklearn 1.6's removed warning-only `_RemainderColsList` class to UserList. The fitted estimators and learned parameters are retained. Version warnings are archived; this is not an original-environment recreation or independent retraining. Original training versions remain in metadata and the original requirements file. SHAP outputs were inspected, not regenerated.

The current report is a historical prototype, with a proposed 60-minute decision cutoff. Historical schedule availability at that cutoff has not been demonstrated. Earlier EDA and model experiments limit holdout independence. The ML sample excludes cancelled/diverted flights and requires valid duration/distance, so it is not the same population as all full-year descriptive arrivals.

Mean predicted probability is 15.81% versus 22.34% observed delay frequency. The threshold yields 34.94% precision and 27.45% recall; 41,964 delays are missed. The hypothetical 20% share is exceeded on 27/61 days. Cohort/chart selections change the denominator; a filtered share is not network-wide staffing capacity. Full-test ROC-AUC/AP are fixed references; top-ten table totals apply only to its ranked routes.

Future-year validation, timestamped feature audits, stakeholder-approved capacity/costs, prospective pilots and real savings require new evidence and remain outside this completed portfolio release. No claim of production acceptance, causal root-cause proof, exhaustive hyperparameter search, automated accessibility certification or pixel-identical four-page PBIX reconstruction is made. The original three-page PBIX remains historical; current evidence is the live saved report, final PDF and model/query source package.

## Release update — December 7, 2026

This update changes presentation and repository hygiene only. No data, model, measure definition or reported figure changed.

| Change | Detail |
|---|---|
| PBIX replaced | The earlier PBIX files (three-page, then four-page) were replaced on December 8, 2026 by the 17-page `powerBI/report/Delta Operational Intelligence - Full Report.pbix`. Earlier versions remain available in Git history only. |
| Report labels | Page 4 title corrected (an unrelated project prefix removed). Internal "MLP" measure prefixes and raw field names replaced with readable per-visual display names; underlying measure names are unchanged, so `measure_inventory.json` still matches the live model. |
| Visual fixes | Original teal/navy/brown palette restored to the report theme; heatmap shows all twelve months; airport scatter uses a log scale; financial year axes run 2021–2025 in order; confusion matrix titled. |
| Exports | All earlier PDFs (seven-page summary, four-page export, nine-slide carousel, verified summary) and the Excel data workbook were removed. They are replaced by `powerBI/report/Delta Operational Intelligence - Full Report.pdf` (17 pages) and 17 page screenshots in `powerBI/screenshots/`. The reporting CSVs remain the data exports. |
| Figure recheck | All README headline figures, financial results and model metrics were recomputed again from the public CSV exports and the 258,903-row prediction extract; all matched. FY2025 revenue, operating income and margin also match Delta's published full-year 2025 results. |

## December 8, 2026 update: 17-page report

| Item | Detail |
|---|---|
| Scope | Presentation rebuild only. No data, model, DAX measure or reported figure changed. |
| Report | Two dashboard pages first, then overview, descriptive, diagnostic, financial, predictive, prescriptive and verification pages (17 in total). Built on the existing semantic model, so the 99 documented measures are unchanged. |
| Visual check | The report was imported into Power BI online and every page was viewed after import; layout problems found (scrolling tables, clipped labels, crowded date axis) were fixed and re-imported before release. |
| PDF | Generated from the repository's reporting CSVs and model exports with the same 17-page layout. It is **not** a Power BI export. Headline figures, the route-table totals row and the confusion matrix were checked against the report. |
| Not independently re-verified | The PDF and report were not re-reviewed by a second person, and the Power BI data refresh was not re-tested after the final import. |

