# Local prediction data

Flight-level predictions are intentionally excluded from this repository update folder. For local verification, copy `local_powerbi_data/test_predictions_2025.csv` from the enclosing handoff package into this folder. Run `python outputs/verify_exports.py` from the repository root in an environment with NumPy, pandas and scikit-learn. The verification routine writes its results into `outputs/results/`. Do not commit the flight-level CSV as part of this handoff.
