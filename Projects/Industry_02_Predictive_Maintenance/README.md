# Industrial Predictive Maintenance

## Overview

Industry-Level Task 2 of the Elevvo Machine Learning Internship.

A machine learning prototype for detecting equipment failures
and identifying potential failure types from sensor measurements.

## Dataset

AI4I 2020 Predictive Maintenance Dataset - UCI.

- Samples: 10,000
- Machine failures: 339
- Input features: 6
- Engineered features: 3

https://archive.ics.uci.edu/dataset/601/ai4i

## Methodology

- Data exploration and class imbalance analysis
- Physics-inspired feature engineering
- Data leakage prevention
- Six independent Random Forest classifiers
- Cost-sensitive threshold selection
- Validation and independent test evaluation
- Model serialization using Joblib

## Machine Failure Results

| Metric | Default Threshold | Optimized Threshold |
|---|---:|---:|
| Precision | 96.00% | 94.55% |
| Recall | 70.59% | 76.47% |
| F1-Score | 81.36% | 84.55% |
| False Discovery Rate | 4.00% | 5.45% |

The optimized threshold detected four additional failures
with one additional false alarm. Test FDR did not improve.

## Failure Type Classification

| Type | Optimized Test F1 |
|---|---:|
| HDF | 91.23% |
| PWF | 100.00% |
| OSF | 96.77% |

TWF and RNF automatic alerts were disabled because
the models failed the validation reliability criteria.

## Bonus: Correlation Analysis

Torque and engineered mechanical features demonstrated
the strongest observed associations with overall failure.

## Model Artifact

artifacts/predictive_maintenance.pkl

The artifact includes trained models, thresholds,
feature metadata, and version information.

Only load trusted serialized model files.

## How to Run

1. Install dependencies from requirements.txt.
2. Download ai4i2020.csv from UCI.
3. Place it inside this directory.
4. Open predictive_maintenance.ipynb.
5. Restart the kernel and run all cells.

## Limitations

This prototype uses synthetic data and is not certified
for production industrial safety applications.

## Author

Youssef Hossam Eldein Shafey Zaki
