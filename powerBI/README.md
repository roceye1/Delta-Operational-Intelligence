# Power BI deliverables

| Path | Contents |
|---|---|
| [`report/`](report/) | **17-page Power BI report (PBIX) and matching PDF**; pages 1-2 are dashboards |
| [`screenshots/`](screenshots/) | One image per report page (01-17) |
| [`model/`](model/README.md) | 99 DAX measures, relationships, calculated tables and verification DAX |
| [`ml_page/`](ml_page/BUILD_GUIDE.md) | Predictive-page queries, measures and build guide |
| [`ml_data/`](ml_data/README.md) | Prediction extract and risk aggregates for the predictive pages |
| `vw_*.csv` | Seven reporting-view exports (monthly operations, airports, routes, carriers, delay causes, financials, fuel) |
| [`POWER_BI_TECHNICAL_DOCUMENTATION.md`](POWER_BI_TECHNICAL_DOCUMENTATION.md) | Technical write-up of the semantic model and report |

The PBIX embeds its data. The PDF is generated from the CSVs in this folder and `ml_data/` with the same 17-page layout; it is not a Power BI export.
