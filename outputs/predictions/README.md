# Original scoring export and public reporting projection

The original full flight-level prediction CSV is supplied in the project output archive and continuation package. It includes schedule inputs needed for raw-input score replay. Use either:

```
python outputs/verify_exports.py --predictions /path/to/test_predictions_2025.csv
python outputs/verify_model_scores.py --predictions /path/to/test_predictions_2025.csv
```

Both write evidence under outputs/results/. The public `powerBI/ml_data/report_predictions_2025.csv.gz` is a smaller nine-column projection containing all 258,903 rows for BI. It does not include every raw schedule field, so it cannot replace the full CSV for model-score replay. It is sufficient to rebuild the interactive reporting fact with the supplied Web query. Large original BTS sources are tracked via Git LFS and can support regeneration through the modeling notebook.
