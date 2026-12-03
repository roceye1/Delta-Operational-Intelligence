# Model artifact availability

The trained model bundle, metadata, raw-schedule scoring helper and restricted structural inspection report are included in this folder. The model was trained for the public-data portfolio project described in the completed notebook.

Binary: `delta_delay_prediction_model.joblib`.

SHA-256: `50aaae41d0d9284f36da9b17cdf2cb214ce1a4f2adb748ab79af4f7094b06859`.

Use the package versions recorded in `model_metadata.json` and the repository's `requirements-ml-scoring.txt`. Load only trusted joblib files. The structural inspection did not run model scoring. Independent scoring parity and future-period validation remain open.


The full saved-model replay now passes. From the repository root, use `python outputs/verify_model_scores.py --predictions /path/to/test_predictions_2025.csv`. See the tested verification requirements and parity JSON for the newer-environment compatibility adapter and version warnings. The full original prediction export is supplied in the project output archive; the public nine-column reporting projection is sufficient for BI but omits schedule fields required for this raw-input replay.
