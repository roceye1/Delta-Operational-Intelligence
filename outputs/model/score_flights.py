"""Score raw schedule records using a trusted exported model bundle."""
import numpy as np
import pandas as pd
import joblib

# Reusable deterministic feature engineering; no target or actual flight fields.
def engineer_schedule(frame):
    result = frame.copy()
    result['flight_date'] = pd.to_datetime(result['flight_date'], errors='raise')
    assert result['flight_date'].notna().all()
    for prefix in ['departure', 'arrival']:
        column = f'scheduled_{prefix}'
        values = pd.to_numeric(result[column], errors='raise')
        valid = ((values.between(0,2359) & values.mod(100).between(0,59) & values.mod(1).eq(0)) | values.eq(2400))
        if not valid.all(): raise ValueError(f'Invalid scheduled HHMM in {column}')
        minutes = ((values // 100 * 60 + values % 100) % 1440).astype('int16')
        result[f'scheduled_{prefix}_minutes'] = minutes
        result[f'scheduled_{prefix}_hour'] = (minutes // 60).astype('int8')
        angle = 2 * np.pi * minutes / 1440
        result[f'{prefix}_sin'] = np.sin(angle).astype('float32')
        result[f'{prefix}_cos'] = np.cos(angle).astype('float32')
    result['day_of_week_number'] = (result['flight_date'].dt.dayofweek + 1).astype('int8')
    result['is_weekend'] = result['day_of_week_number'].isin([6,7]).astype('int8')
    result['route'] = result['origin'].astype(str) + '-' + result['destination'].astype(str)
    angle = 2 * np.pi * (result['flight_date'].dt.month - 1) / 12
    result['month_sin'] = np.sin(angle).astype('float32')
    result['month_cos'] = np.cos(angle).astype('float32')
    return result


def score_flights(frame, bundle):
    engineered = engineer_schedule(frame)
    if not engineered['scheduled_elapsed_time'].ge(30).all() or not engineered['distance_miles'].gt(0).all():
        raise ValueError('Flight fails project schedule duration/distance eligibility')
    matrix = bundle['preprocessor'].transform(engineered[bundle['features']])
    if bundle['native_categorical']:
        matrix = np.ascontiguousarray(matrix, dtype=np.float32)
    raw = bundle['model'].predict_proba(matrix)[:, 1]
    p = np.clip(raw, 1e-6, 1-1e-6)
    prob = raw if bundle['calibrator'] is None else bundle['calibrator'].predict_proba(np.log(p/(1-p)).reshape(-1,1))[:,1]
    threshold = bundle['classification_threshold']
    risk = np.select([prob >= bundle['critical_threshold'], prob >= threshold, prob >= bundle['medium_threshold']], ['Critical','High','Medium'], default='Low')
    return pd.DataFrame({'raw_delay_probability': raw, 'delay_probability': prob, 'predicted_delay': (prob >= threshold).astype('int8'), 'risk_level': risk}, index=frame.index)
