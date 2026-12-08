# Power BI report identity and consolidation audit

> **Update, December 8, 2026:** the current Power BI deliverable is the 17-page [Full Report](../powerBI/Delta%20Operational%20Intelligence%20-%20Full%20Report.pbix) (dashboards on pages 1-2). Statements below that refer to a four-page report describe the earlier version, now archived in `powerBI/archive/`.

Audit date: 2026-11-30 (America/New_York). Independent portfolio project.

## Canonical deliverables

| Purpose | Report | Report ID |
|---|---|---|
| Executive dashboard suite / carousel source | [Delta Operational Intelligence - Storytelling Redesign](https://app.powerbi.com/groups/me/reports/2ef593f4-7fb6-4600-ad5c-abcbe2f10879) | 2ef593f4-7fb6-4600-ad5c-abcbe2f10879 |
| Comprehensive analytical report | [Delta Operational Intelligence · 2025](https://app.powerbi.com/groups/me/reports/bd8674fa-0b29-4593-b252-fb5d174c9c12) | bd8674fa-0b29-4593-b252-fb5d174c9c12 |

The service links require the appropriate signed-in account; they are not public portfolio access links.

The GitHub PBIX was downloaded and its Git blob hash independently recomputed as `1b10b3776b87dd82875bf7c2954bcc6a79d7fa32`, matching the repository. Size: 1,390,120 bytes. Its three PBIR page IDs are:

- `60e450fd760793dc413b`: 01 — Executive Overview.
- `96472aae1f381adffe49`: 02 — Operational Intelligence.
- `f0a45103c2c63db15d6b`: 03 — Financial Intelligence.

These identify the live Storytelling Redesign suite. Embedded Connections metadata records source report `bd8674fa-0b29-4593-b252-fb5d174c9c12`, dataset `168b32c4-ec0b-481e-9d2f-54e4e05d124d`, and workspace `d44d580e-004a-45db-a0da-3f31277e80ac`. The PBIX is a three-page snapshot; it must not be described as an export of all 15 live analytical pages.

## Existing model audit

The original model has eight tables and six relationships. Five operational tables receive month filtering from DimMonth; the financial and fuel tables are related by fiscal_year. The observed model has no ML prediction, recovery, or SHAP table.

The inspected live measure is:

```dax
On-Time Arrival Rate % = DIVIDE ( [On-Time Arrivals], [Eligible Arrivals] )
```

Its format is `0.00%`. Its description specifies that airport, route, and carrier selections do not propagate back into network KPIs through single-direction relationships. Do not claim that all displayed network totals respond to those dimension selections.

This is a sampled measure audit, not a complete export or verification of every DAX definition.

## Preserved executive conclusions

The Executive BI Working Copy contained a dedicated conclusions page. Its useful content is preserved here before removal:

1. Investigate December reliability deterioration by airport, directional route, operating carrier, and reported delay attribution. December's recorded on-time arrival rate is 73.16%; the old executive card rounded it to 73%.
2. Prioritize disruption exposure using both volume and normalized rates. ATL has the largest recorded destination delay volume, but its 16.93% delay rate is below the network's 19.44%; high volume alone does not establish poor relative performance.
3. Review operating cost composition: FY2025 operating margin is 9.19%, while operating expenses grew 3.40% and revenue grew 2.79%. These consolidated financial patterns do not establish that domestic delays caused margin changes.

Working-copy page coverage included punctuality, delay volume, attribution, airport concentration, routes, airport-month rates/heatmap, financial performance, fuel benchmarking, carrier comparisons, and expense composition. These analytical topics are retained in the canonical reports and repository; the working copy is not a separate required product.

## Consolidation status

User approval covers permanent deletion of the two BACKUP reports, Executive Refined, Executive BI Working Copy, and its pinned Executive Performance Dashboard. Required semantic models are excluded from that approval.

| Obsolete item | ID | Status at this audit checkpoint |
|---|---|---|
| BACKUP pre-redesign 2026-10-13 | 47f72cf3-f454-441c-8d04-4cdbd8dbd80d | Deleted; absence verified in workspace |
| BACKUP pre-refinement 2026-10-14 | efacb92c-49d3-463d-9224-f93b75fb96d5 | Deleted; workspace count reduced to seven items |
| Executive Refined | 163e28a1-4448-4b82-8a7b-10f8eb5adb08 | Approved; removal pending |
| Executive BI Working Copy | 8675c097-7387-4879-a9d6-c3ae6c86e380 | Approved; conclusions preserved above; removal pending |
| Executive Performance Dashboard | 4332c3a1-1bfb-4bef-9f80-4105f9df0fd5 | Approved; pinned working-copy page; removal pending |

## Source verification boundaries

The executed EDA notebook in GitHub has 28 cells, 26 executed code cells, and no recorded error outputs. Its downloaded Git blob hash matches `4adb87c659ef0276903066faca7ff7119fb5402e`.

The final ML notebook, model binary, prediction exports and ZIP have not been accessible to this task. Their absence here is not evidence that the project owner did not complete them elsewhere. Supplied confusion-matrix totals reconcile arithmetically; ROC-AUC, average precision, probability calibration, risk-bin boundaries, and SHAP require the actual outputs.

No model has been retrained. No complete end-to-end rebuild or final predictive publication is claimed.
