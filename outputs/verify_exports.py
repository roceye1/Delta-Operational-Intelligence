"""Verify exported predictions and aggregates without retraining or unpickling."""
from pathlib import Path
import json
import argparse
import numpy as np
import pandas as pd
from sklearn import metrics

ROOT = Path(__file__).resolve().parent


def verify(predictions=None):
    data = pd.read_csv(predictions or ROOT / 'predictions/test_predictions_2025.csv', parse_dates=['flight_date'])
    meta = json.loads((ROOT / 'model/model_metadata.json').read_text())
    y = data.actual_delay.to_numpy()
    p = data.delay_probability.to_numpy()
    pred = data.predicted_delay.to_numpy()
    assert len(data) == meta['test_records'] == 258903
    assert data.flight_date.min() == pd.Timestamp('2025-11-01')
    assert data.flight_date.max() == pd.Timestamp('2025-12-31')
    assert set(np.unique(y)) == {0, 1} and set(np.unique(pred)) == {0, 1}
    assert np.isfinite(p).all() and ((p >= 0) & (p <= 1)).all()
    assert data.scheduled_elapsed_time.ge(30).all() and data.distance_miles.gt(0).all()
    assert data.route.eq(data.origin + '-' + data.destination).all()
    expected_flags = p >= meta['classification_threshold']
    mismatches = expected_flags != pred
    assert np.all(np.abs(p[mismatches] - meta['classification_threshold']) <= 5.1e-9)
    tn, fp, fn, tp = map(int, metrics.confusion_matrix(y, pred, labels=[0, 1]).ravel())
    assert (tp, fp, fn, tn) == (15880, 29571, 41964, 171488)
    for col, mask in [('true_positive', (y == 1) & (pred == 1)),
                      ('false_positive', (y == 0) & (pred == 1)),
                      ('false_negative', (y == 1) & (pred == 0)),
                      ('true_negative', (y == 0) & (pred == 0)),
                      ('correct_prediction', y == pred)]:
        assert np.array_equal(data[col], mask), col
    computed = {
        'Accuracy': metrics.accuracy_score(y, pred),
        'Balanced Accuracy': metrics.balanced_accuracy_score(y, pred),
        'Precision': metrics.precision_score(y, pred),
        'Recall': metrics.recall_score(y, pred),
        'F1 Score': metrics.f1_score(y, pred),
        'ROC-AUC': metrics.roc_auc_score(y, p),
        'Average Precision': metrics.average_precision_score(y, p),
        'Brier Score': metrics.brier_score_loss(y, p),
    }
    exported = pd.read_csv(ROOT / 'results/final_test_results.csv').iloc[-1]
    metric_errors = {k: float(abs(v - exported[k])) for k, v in computed.items()}
    # Probabilities were exported at eight decimals, allowing ties to coalesce.
    assert metric_errors['ROC-AUC'] < 1e-7
    assert metric_errors['Average Precision'] < 2e-6
    assert all(e < 1e-7 for k, e in metric_errors.items() if k != 'Average Precision')
    grouping = {'daily_risk.csv': 'flight_date', 'origin_airport_risk.csv': 'origin',
                'destination_airport_risk.csv': 'destination', 'route_risk.csv': 'route',
                'carrier_risk.csv': 'operating_carrier'}
    checks = {}
    for filename, key in grouping.items():
        actual = data.groupby(key).agg(total_flights=('actual_delay', 'size'),
            actual_delays=('actual_delay', 'sum'), flagged_flights=('predicted_delay', 'sum'),
            identified_delays=('true_positive', 'sum'), false_alarms=('false_positive', 'sum'),
            missed_delays=('false_negative', 'sum'), mean_predicted_risk=('delay_probability', 'mean'),
            observed_delay_rate=('actual_delay', 'mean'))
        actual['alert_rate'] = actual.flagged_flights / actual.total_flights
        saved = pd.read_csv(ROOT.parent / 'powerBI' / 'ml_data' / filename, parse_dates=[key] if key == 'flight_date' else None).set_index(key).sort_index()
        actual = actual.sort_index()
        assert actual.index.equals(saved.index), filename
        assert np.allclose(actual[saved.columns], saved, rtol=0, atol=5.1e-9), filename
        checks[filename] = len(saved)
    risk = data.groupby('risk_level').agg(total_flights=('actual_delay', 'size'),
        actual_delays=('actual_delay', 'sum'), observed_delay_rate=('actual_delay', 'mean'),
        mean_predicted_risk=('delay_probability', 'mean'), alerts=('predicted_delay', 'sum'),
        identified_delays=('true_positive', 'sum'))
    risk['population_share'] = risk.total_flights / len(data)
    risk['risk_lift'] = risk.observed_delay_rate / y.mean()
    saved_risk = pd.read_csv(ROOT.parent / 'powerBI/ml_data/risk_summary.csv').set_index('risk_level').sort_index()
    assert np.allclose(risk.sort_index()[saved_risk.columns], saved_risk, rtol=0, atol=5.1e-9)
    shap = pd.read_csv(ROOT / 'results/shap_feature_importance.csv')
    assert len(shap) == 15 and set(shap.Feature) == set(meta['features'])
    assert shap['Mean Absolute SHAP'].ge(0).all()
    assert shap['Mean Absolute SHAP'].is_monotonic_decreasing
    split = pd.read_csv(ROOT / 'results/chronological_split.csv')
    assert split['Total Flights'].tolist() == [1066076, 275765, 258903]
    result = {'status': 'passed', 'test_flights': len(data), 'actual_delays': int(y.sum()),
        'flagged_flights': int(pred.sum()), 'confusion': {'TP': tp, 'FP': fp, 'FN': fn, 'TN': tn},
        'metrics_from_rounded_export': computed, 'absolute_difference_from_full_precision_export': metric_errors,
        'threshold_rounding_boundary_mismatches': int(mismatches.sum()),
        'mean_predicted_probability': float(p.mean()), 'actual_delay_rate': float(y.mean()),
        'aggregates_verified': checks, 'risk_segments': risk.reset_index().to_dict('records'),
        'shap_feature_list_verified': True,
        'limitations': ['No retraining performed', 'This export checker does not score the model; see the separate model_scoring_parity.json',
                       'SHAP aggregate export inspected; contributions not independently regenerated',
                       'Prior full-year EDA and validation exploration limit holdout independence']}
    bins = pd.qcut(data.delay_probability, 10, duplicates='drop')
    calibration = data.assign(bin=bins).groupby('bin', observed=True).agg(
        flights=('actual_delay', 'size'), actual_delays=('actual_delay', 'sum'),
        mean_predicted_risk=('delay_probability', 'mean'), observed_delay_rate=('actual_delay', 'mean')).reset_index()
    calibration['bin'] = calibration['bin'].astype(str)
    calibration.to_csv(ROOT / 'results/test_calibration_bins_verified.csv', index=False)
    (ROOT / 'results/independent_export_verification.json').write_text(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--predictions', type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(args.predictions), indent=2))
