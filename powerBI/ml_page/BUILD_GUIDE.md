# Page 4 — implemented field and reconstruction guide

The predictive pages (13-15) of “Delta Operational Intelligence - Full Report” are implemented, saved, reopened and verified. It is a retrospective evaluation page, separate from the full-year and consolidated-financial pages. The model is not approved for live operational decisions.

## Fact and measures

Create `MLPredictions` with [MLPredictions_Web.pq](MLPredictions_Web.pq). The query uses the public gzip CSV pinned to commit `ea0611b644e3ff2ee754ef44d1cab8d2ce5de787`, verifies 258,903 rows, applies explicit types and derives nine additional fields. Use an Anonymous public Web connection. No local path, gateway or private financial workbook is needed for this fact. The old local CSV query remains an alternative for the original full export and is not the live service source.

Use [the model package](../model/README.md) for all 99 measures, dependency-ordered TMDL batches, calculated tables and the recorded relationship map. The 22 MLP measures respond to the fact's own filters. Counts use `#,0`, rates `0.00%`, F1/Brier `0.0000` and gap/lift `0.00`. Precision is blank with no alerts; ratios remain blank with zero denominators. Days above the benchmark is blank when no day qualifies. The report caption for this measure is “Days above 20%”.

The new fact has no business relationship to DimMonth or the descriptive aggregates. The service creates local automatic date tables for its date columns. Preserve the existing descriptive relationships; use date/carrier/origin/destination fields from MLPredictions as local slicers with no cross-page sync.

## Actual page bindings

Canvas: 1920 × 1800. Coordinates describe the Power BI canvas, not browser pixels.

| Visual | Fields and measures | Scope / placement |
|---|---|---|
| Six-card KPI row | Flights, Flagged Flights, Alert Rate, Precision, Alert Yield Lift, Recall | MLP measures, x32/y130, 1800×200 |
| Four slicers | operating_carrier, origin, destination, flight_date | Fact fields; three dropdowns plus date picker; y345 |
| Risk bar | risk_level; MLP Observed Delay Rate | x32/y450, 880×300; highest observed risk first |
| Daily calibration line | flight_date (plain date); MLP Observed Delay Rate, MLP Mean Predicted Risk | x960/y450, 872×300 |
| Daily workload line | flight_date (plain date); MLP Alert Rate, MLP Hypothetical Alert Share | x32/y780, 880×300; 20% is hypothetical |
| Diagnostic cards | MLP Missed Delays, Calibration Gap pp, Days Above Hypothetical Share, Peak Daily Alert Rate | x960/y780, 872×300; current filtered cohort |
| Top-ten route table | route; MLP Flights, Flagged Flights, Precision, Recall, Alert Yield Lift | x32/y1120, 880×420; Top N by flagged flights, presentation order alphabetical; table totals cover only those routes |
| Confusion matrix | ML_Confusion Actual/Predicted labels; MLP Confusion Flights | x960/y1120, 872×320; values recalculate from the filtered fact, not the legacy Flights column |
| Fixed provenance/limitations note | Model, test dates, full-test ROC-AUC/AP, replay and scientific caveats | x32/y1560, 1800×200 |

Ranking routes by flagged volume implements the review-workload question. It is not a queue optimized for identified delays or a minimum-volume intervention rule. The full route exposure CSV remains available for analysis. Selecting any chart segment changes the selected cohort; the 20% diagnostic is a cohort share, not a network-wide staffing-capacity claim. Clear selections before reconciling full-test figures.

## Verified acceptance values

| Cohort | Flights | Flagged | Identified delays |
|---|---:|---:|---:|
| Full test | 258,903 | 45,451 | 15,880 |
| November | 128,565 | 21,860 | 6,343 |
| December | 130,338 | 23,591 | 9,537 |
| Carrier DL | 165,490 | 31,717 | 10,784 |
| Destination LGA (DAX) | 12,544 | 2,826 | See cohort CSV |

Full-test precision 34.9387252206%, recall 27.4531498513%, Brier 0.171334252019, gap 6.535625433989 pp, alert-yield lift 1.563816606006, days above 20% = 27, peak share 28.6420334196%. Full confusion TP/FP/FN/TN = 15,880/29,571/41,964/171,488.

The date picker was exercised with November 1–30 and December 1–31. Carrier DL and origin ABE were checked in the report; ABE has 166 flights and no alerts, so precision/lift are blank. An impossible origin was checked in DAX for blank precision. Original executive September results, operational charts and financial 2024/2025 slicers passed regression checks. The final saved view has all four fact slicers cleared. The PDF was checked for four pages, all ten route rows, the full note and the corrected workload caption.

ROC-AUC and AP in the footer describe the full retrospective test only. Global SHAP aggregates are available as fixed research artifacts and were not regenerated or presented as individual-flight explanations.
