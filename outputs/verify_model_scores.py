"""Replay trusted exported-model scores from frozen raw schedule fields."""
from pathlib import Path
from collections import UserList
import argparse
import hashlib
import io
import json
import sys
import warnings
import zlib

import joblib
from joblib.numpy_pickle import NumpyUnpickler
import lightgbm
import numpy as np
import pandas as pd
import sklearn

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'model'))
from score_flights import score_flights


class TrustedCompatibilityUnpickler(NumpyUnpickler):
    """Map the removed sklearn 1.6 remainder-column list to its list base.

    The historical subclass only adds display warnings to UserList indexing.
    This adapter restores the stored list; it does not change model parameters,
    feature mappings, calibration, thresholds or inference algorithms.
    Use only with the trusted project artifact, never arbitrary joblib files.
    """
    def find_class(self, module, name):
        if (module, name) == ('sklearn.compose._column_transformer', '_RemainderColsList'):
            return UserList
        return super().find_class(module, name)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--predictions', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=ROOT / 'results/model_scoring_parity.json')
    parser.add_argument('--sample', type=int)
    args = parser.parse_args()
    model_path = ROOT / 'model/delta_delay_prediction_model.joblib'
    frame = pd.read_csv(args.predictions)
    if args.sample:
        frame = frame.iloc[:args.sample].copy()
    # Outcomes, original probabilities and flags are excluded from scoring input.
    raw_columns = ['flight_date', 'operating_carrier', 'origin', 'destination',
                   'scheduled_departure', 'scheduled_arrival',
                   'scheduled_elapsed_time', 'distance_miles']
    with warnings.catch_warnings(record=True) as observed:
        warnings.simplefilter('always')
        bundle = TrustedCompatibilityUnpickler(str(model_path),
            io.BytesIO(zlib.decompress(model_path.read_bytes())),
            ensure_native_byte_order=True).load()
        # Thread count changes resource use only; learned trees are unchanged.
        bundle['model'].set_params(n_jobs=2)
        scored = score_flights(frame[raw_columns], bundle)
    raw_error = np.abs(scored.raw_delay_probability.to_numpy() - frame.raw_delay_probability.to_numpy())
    calibrated_error = np.abs(scored.delay_probability.to_numpy() - frame.delay_probability.to_numpy())
    flag_mismatches = int((scored.predicted_delay.to_numpy() != frame.predicted_delay.to_numpy()).sum())
    band_mismatches = int((scored.risk_level.to_numpy() != frame.risk_level.to_numpy()).sum())
    tolerance = 5.1e-9  # Source probabilities were exported to eight decimals.
    passed = bool(raw_error.max() <= tolerance and calibrated_error.max() <= tolerance
                  and flag_mismatches == 0 and band_mismatches == 0)
    result = {
        'status': 'passed' if passed else 'failed', 'rows_scored': len(frame),
        'raw_schedule_columns_only': raw_columns, 'retraining_performed': False,
        'model_sha256': hashlib.sha256(model_path.read_bytes()).hexdigest(),
        'source_prediction_file_sha256': hashlib.sha256(args.predictions.read_bytes()).hexdigest(),
        'raw_probability_max_absolute_error': float(raw_error.max()),
        'calibrated_probability_max_absolute_error': float(calibrated_error.max()),
        'absolute_probability_tolerance': tolerance,
        'classification_mismatches': flag_mismatches, 'risk_band_mismatches': band_mismatches,
        'tested_versions': {'python': sys.version.split()[0], 'lightgbm': lightgbm.__version__,
            'sklearn': sklearn.__version__, 'pandas': pd.__version__,
            'numpy': np.__version__, 'joblib': joblib.__version__},
        'compatibility_adapter': 'sklearn 1.6 _RemainderColsList restored as UserList; warning-only subclass removed in newer sklearn',
        'warnings': sorted(set(str(w.message) for w in observed)),
        'scope': 'Replay of the supplied model, not a retraining or pristine future-year evaluation.'
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))
    if not passed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
