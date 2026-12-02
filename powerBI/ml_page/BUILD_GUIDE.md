# Page 4 — Predictive Flight Delay Intelligence

**State:** the existing summary page was inspected and its verification note updated and saved. The flight-level authoring package below is an enhancement; it has not been executed in Power BI.

## 1. Destination and scope

Use the existing fourth page in the canonical executive suite, after confirming the signed-in account, workspace, report identity and semantic model permissions. The report is named “Delta Operational Intelligence - Storytelling Redesign.” Confirm current lineage before editing.

Live inspection on December 2, 2026 found an existing four-page report and summary MLP tables. The verification note was updated and saved. Full flight-level import and the enhanced filterable layout below remain pending. Preserve the existing summary page until replacement visuals reconcile.

Title: **Predictive Flight Delay Intelligence**

Subtitle: **Retrospective test · November–December 2025 · Completed flights · Schedule-only model**

Keep this test population separate from the full-year descriptive pages. All outcomes on this page are retrospective evaluation fields. The model has not been independently validated for live operational deployment.

## 2. Import the flight-level fact table

Use `local_powerbi_data/test_predictions_2025.csv` from the enclosing handoff package. It has 258,903 rows and 21 columns. Do not use the summary CSVs as substitutes for a filterable flight-level fact table.

For Desktop authoring, `MLPredictions.pq` provides a prepared import query. Create a text query named `MLDataFolder` pointing to the extracted `local_powerbi_data` folder, then create the `MLPredictions` query. This is a Desktop/local-file route; it does not itself configure a Power BI service refresh. A Mac-only setup needs an authorized Power BI service ingestion route or access to Windows Desktop.

For service authoring, first add the supplied data through an available authorized ingestion route to the intended semantic model. A local file path pasted into the browser is not a service data source. If adding data or measures is unavailable, resolve the model editing route before creating report visuals. Do not create a disconnected replacement report and describe it as the fourth page of the existing suite.

Use the types defined in the query. Keep flight numbers and HHMM schedule fields as text. Sort `risk_level` by `risk_sort` (Low=1, Medium=2, High=3, Critical=4). Set probability and indicator columns to Do not summarize for casual drag-and-drop use; use the explicit measures below.

Initially leave `MLPredictions` unrelated to the seven descriptive aggregates and DimMonth. Use only slicers from this fact table on Page 4, with no cross-page sync. This avoids silently applying an existing full-year or fiscal-year filter to a two-month test sample. Inspect report-level filters too. A shared dimension can be added later only after its keys, grain and cross-filter behavior are verified.

## 3. Measures

Create each definition in `MEASURES.dax` separately. The MLP prefix keeps these flight-level measures distinct from the existing ML summary measures. These are source definitions, not an automatically installable model. Counts use `#,0`; rates use `0.00%`; calibration gap uses `0.00` with title “Observed minus predicted (pp)”; lift uses `0.00"x"`; Brier uses `0.0000`.

Precision is blank when no flights are flagged; recall is blank when there are no actual delays. Preserve blanks instead of displaying a misleading 0%. Ratios use summed numerators and denominators, not averages of airport or route rates.

Do not display fixed network ROC-AUC or average precision as though they recalculate under slicers. If shown, label them explicitly “Full test only: ROC-AUC 0.6373 · AP 0.3196.” Native measures for these score-ranking metrics are not supplied here.

## 4. Layout and exact field mapping

Use the existing report's visual style after inspecting it. Suggested canvas: 1600 × 1000, navy headings, white/light-gray panels, teal accents and orange for workload warnings. Color supplements text labels.

| Area | Visual | Fields / measures | Behavior |
|---|---|---|---|
| Header | Title + subtitle | Text above | Always show test dates and retrospective scope |
| Filter row | Slicers | MLPredictions flight_date, operating_carrier, origin, destination | No sync with Pages 1–3; route can be a searchable optional slicer |
| KPI row | Six cards | MLP Flights; MLP Flagged Flights; MLP Alert Rate; MLP Precision; MLP Recall; MLP Alert Yield Lift | Respond to page slicers |
| Middle left | Line chart, common percentage axis | flight_date; MLP Observed Delay Rate; MLP Mean Predicted Risk | Title: “Observed delays exceed average model estimates” in unfiltered view; use neutral title when filtered |
| Middle right | Clustered column chart | risk_level; MLP Observed Delay Rate; MLP Mean Predicted Risk | Order Low→Critical; tooltips: MLP Flights, MLP Actual Delays, MLP Risk Band Lift |
| Bottom left | Line chart | flight_date; MLP Alert Rate; MLP Hypothetical Alert Share | Title: “Daily alert workload”; benchmark labeled hypothetical 20% |
| Bottom right | Route table, Top 10 | route; MLP Flights; MLP Flagged Flights; MLP Identified Delays; MLP False Alarms; MLP Precision; MLP Recall | Top N by MLP Identified Delays; sort descending; minimum MLP Flights ≥100 within selected cohort, presentation rule only |
| Footer | Dynamic cards + note | MLP Days Above Hypothetical Share; MLP Calibration Gap pp; MLP Missed Delays | Workload cards refer to selected cohort; keep label explicit |

Risk-tier chart selection should not cross-filter the workload visual or other cards; disable those interactions so a click on Critical does not turn every workload rate into 100%. Keep slicer→visual interactions enabled. Do not add a risk-tier slicer to the default page.

Default footer wording: “Retrospective evaluation; proposed 60-minute cutoff unverified. Alerts prioritize review; benefits and operational readiness are unproven.” Add a separate fixed note that earlier EDA/validation exploration limits test independence.

SHAP can be shown on a separate tooltip/detail page using the supplied `shap_feature_importance.csv`, with no relationships to MLPredictions: “Global feature importance — mean absolute SHAP, underlying model raw log-odds; full exported explanation sample; fixed under page filters.” Do not describe a global aggregate as flight-specific reasoning or a causal driver. SHAP values were not independently regenerated.

The calibration-bin CSV is also a fixed full-test reference. Do not let page slicers appear to change its bins. The dynamic daily chart above derives directly from the fact table.

## 5. Unfiltered reconciliation

Clear page, report and visual filters before reconciling these values:

| Measure | Expected |
|---|---:|
| MLP Flights | 258,903 |
| MLP Actual Delays | 57,844 |
| MLP Flagged Flights | 45,451 |
| MLP Identified Delays | 15,880 |
| MLP False Alarms | 29,571 |
| MLP Missed Delays | 41,964 |
| MLP True Negatives | 171,488 |
| MLP Alert Rate | 17.56% |
| MLP Precision | 34.94% |
| MLP Recall | 27.45% |
| MLP Alert Yield Lift | 1.56x |
| MLP Mean Predicted Risk | 15.81% |
| MLP Observed Delay Rate | 22.34% |
| MLP Calibration Gap pp | 6.54 |
| MLP Brier Score | 0.1713 |
| MLP Days Above Hypothetical Share | 27 |
| MLP Peak Daily Alert Rate | 28.64% |

Identity checks: TP+FP=flagged; TP+FN=actual delayed; TP+FP+FN+TN=flights.

## 6. Filter acceptance checks

Use `outputs/results/phase3/monthly_monitoring.csv`, `carrier_monitoring.csv` and `lga_destination_monitoring.csv` as expected filtered results. Use `daily_workload.csv` for each date and `route_review_exposure.csv` for route comparisons.

1. November: 128,565 flights, 21,860 alerts, 6,343 identified delays.
2. December: 130,338 flights, 23,591 alerts, 9,537 identified delays.
3. Carrier DL: 165,490 flights, 31,717 alerts, 10,784 identified delays.
4. Destination LGA: reconcile with the supplied LGA cohort CSV; do not reuse network precision.
5. Peak day December 21: alert rate 28.64%; verify chart tooltip from the daily export.
6. Empty combination: blank ratios and a clear no-data state; no stale fixed network cards.
7. Confirm Pages 1–3 retain their existing results and slicer behavior. Recheck report-level filters and saved bookmarks.
8. Save once, reopen the exact report, verify the fourth page and filter results, then refresh screenshots and PDF. Record the page identifier and save time in the identity audit.

## 7. Status and references

Python arithmetic and exported-source reconciliation pass. DAX and M have not been executed in a Power BI engine; visual rendering, permissions, relationships and interaction acceptance remain pending.

Official authoring references:

- https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tutorial-create-measures
- https://learn.microsoft.com/power-query/connectors/text-csv
- https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculations-options

These describe authoring mechanics, not proof that this tenant exposes the necessary editing features.
