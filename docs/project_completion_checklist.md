# Project plan mapped to evidence

> **Update, December 8, 2026:** the current Power BI deliverable is the 17-page [Full Report](../powerBI/Delta%20Operational%20Intelligence%20-%20Full%20Report.pbix) (dashboards on pages 1-2). Statements below that refer to a four-page report describe the earlier version, now archived in `powerBI/archive/`.

This checklist reconciles the charter's three phases, the GitHub restoration history and the implemented predictive-page work. “Complete” refers to portfolio deliverables, not airline production deployment. See the final verification report for the exact tests and limits.

| Plan item | Status | Evidence |
|---|---|---|
| Public operational, consolidated financial and EIA source register/lineage | Complete | source register/manifest, data dictionary, merged PR #2 |
| Preserve sources and restore processed data | Complete, prior recorded verification | PR #2, COMPLETE_DATA_BACKUP runbook; private financial originals remain private |
| Python cleaning and validation, database tables/dimensions | Complete, prior recorded execution | `src/`, `sql/01*`, PR #2 isolated rebuild |
| SQL quality, operations, finance, expense and fuel analysis | Complete | `sql/02*`, `sql/03*`, methodology/validation documents |
| Seven SQL reporting views | Complete and current exports rechecked | `sql/04*`, seven `powerBI/vw_*.csv`, reporting recheck JSON |
| Executive, Operational and Financial Power BI pages | Complete and regression checked | Live report, current four-page screenshots, portfolio PDF |
| Full DAX inventory and model documentation follow-up | Complete | 99 measures, ordered TMDL batches, calculated tables, relationship map and model README |
| EDA notebook and business interpretation | Complete; saved execution inspected | `notebooks/01_exploration.ipynb`: 26 executed cells, zero saved errors |
| Target, timing, leakage controls and engineered predictors | Complete with cutoff limitation | Modeling notebook, metadata, model card, independent raw-input scorer |
| Baseline/candidate classifiers, selection and class imbalance | Complete | Model comparison/selection, threshold and chronological split CSVs |
| Out-of-time confusion, ranking, calibration, risk segments | Complete for retrospective test | Full export verification and results |
| Trained model, scorer and environment documentation | Complete | Model bundle, original requirements, parity verifier and tested-version requirements |
| Independent score reproduction | Complete | All 258,903 saved scores replayed within 5.1e-9; no flag/risk mismatch |
| Explainability | Complete as inspected exported global SHAP | SHAP table/chart and notebook; no independent regeneration claim |
| Flight-level Power BI ingestion and explicit DAX | Complete, live engine tested | Pinned public gzip, 18-column fact, 22 persisted MLP measures |
| Predictive cards, risk/calibration/workload visuals and controls | Complete | Implemented field guide, live cohort checks and final screenshot |
| Top-ten route exposure and filterable confusion matrix | Complete | Top N by flagged volume; selected-route totals explicitly labeled; dynamic confusion measure |
| Save, reload, PDF and final visual checks | Complete | Current page screenshots with all ten rows, full note and corrected workload label; see the December 7 release update |
| Specific operational problem and evidence | Complete as proposal | Business case and LGA/route/carrier/day monitoring exports |
| Stakeholders, RACI, AS-IS/TO-BE, root-cause hypotheses | Complete as proposal | Business case |
| MoSCoW business/functional/non-functional requirements | Complete | Business case requirement matrix |
| KPIs, acceptance gates, implementation/change risks | Complete as proposal | Business case |
| Financial scenario analysis | Complete with invented assumptions labeled | Business case; no realized savings claim |
| Charter, methodology, dictionary, validation and current status alignment | Complete | Updated documents plus final verification report |

## Scientific and operational boundaries

Independent future-year evaluation, historical cutoff timestamp evidence, stakeholder sign-off, a real airline intervention and demonstrated savings require information beyond this portfolio. They are not silently marked passed. A current four-page PBIX was not exported; the historical PBIX is preserved and current report/model evidence is supplied separately. Raw pipeline rebuild evidence is the prior merged PR record, while current export/model/report checks are newly performed.

GitHub issue/pull-request history was checked: PR #1's initial backup limitations were superseded by merged PR #2's source restoration/rebuild record. No open standalone issue tasks were returned by the repository issues listing. This release adds the model/report evidence and reconciles the stale charter status.


**December 7, 2026:** presentation and privacy release completed. See the release update in the final verification report.
