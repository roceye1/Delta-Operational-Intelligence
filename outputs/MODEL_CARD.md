
# Delta Air Lines — Flight Delay Prediction

## Model
Selected algorithm: LightGBM Advanced Tuned
Feature set: advanced
Predictors: 15
Random state: 42

## Dataset
Original records: 1,626,898
Eligible records: 1,600,744
Training records: 1,066,076
Validation records: 275,765
Test records: 258,903

## Final Test Performance
ROC-AUC: 0.6373
Average Precision: 0.3196
Accuracy: 0.7237
Balanced Accuracy: 0.5637
Precision: 0.3494
Recall: 0.2745
F1 Score: 0.3075
Brier Score: 0.1713

## Operational Performance
Classification threshold: 0.212607
Alert rate: 17.56%
Correctly identified delays: 15,880
False alarms: 29,571
Missed delays: 41,964

## Intended Use
Retrospective evaluation of schedule-based flight delay
risk prioritization.

## Reproduction
Use notebooks/02_delay_prediction.ipynb to reproduce
feature engineering, preprocessing, model training,
calibration, thresholding and evaluation.

The model bundle and score_flights.py support raw schedule scoring
using compatible package versions. Load only trusted joblib files.

## Limitations
- Historical data covers one calendar year.
- Predictions are conditional on normal flight completion.
- Historical schedule availability at the cutoff is unverified.
- Full-year exploratory analysis preceded model development.
- Validation subsets were explored in earlier experiments.
- The 20 percent alert capacity is hypothetical.
- A fixed probability threshold may exceed capacity in later periods.
- No verified intervention effectiveness or financial savings.
- Month effects extrapolate to months not observed during training.
- Risk tiers may be empty; tier boundaries were selected on validation.
- Limited hyperparameter search, not exhaustive optimization.

## Independent scoring verification
All 258,903 supplied test rows were replayed from raw schedule inputs. Raw/calibrated probabilities match eight-decimal exports within 5.1e-9, with zero classification/risk-band mismatches. See `results/model_scoring_parity.json` and `verify_model_scores.py`. Verification used a newer Python/sklearn environment and a narrow adapter for a removed warning-only sklearn class; original training versions are preserved in metadata. This check does not constitute retraining, pristine holdout validation or demonstrated cutoff availability.
