# Online Shopping Purchase Prediction

## Overview

This project predicts whether an online shopping session
will result in a purchase based on visitor attributes
and browsing behavior.

Developed as Task 3 of the Elevvo Machine Learning Internship.

## Dataset

- Dataset: Online Shoppers Purchasing Intention
- Source: UCI Machine Learning Repository
- Samples: 12,330
- Original input features: 17
- Selected input features: 14
- Target variable: Revenue
- Dataset filename: online_shoppers_intention.csv

Dataset link:
https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset

## Machine Learning Models

- Dummy Classifier (Majority-Class Baseline)
- Logistic Regression

## Project Workflow

1. Data loading and inspection
2. Class imbalance analysis
3. Feature selection and leakage prevention
4. Stratified group-based train/test splitting
5. Categorical encoding using OneHotEncoder
6. Numerical feature scaling using StandardScaler
7. Baseline model development
8. Logistic Regression with balanced class weights
9. Model evaluation and confusion matrix
10. Business interpretation

## Class Distribution

| Class | Sessions | Percentage |
|---|---:|---:|
| No Purchase | 10,422 | 84.53% |
| Purchase | 1,908 | 15.47% |

## Results

| Metric | Baseline | Logistic Regression |
|---|---:|---:|
| Accuracy | 84.51% | 66.18% |
| Precision | 0.00% | 26.06% |
| Recall | 0.00% | 64.40% |
| F1-Score | 0.00% | 37.10% |

Although the baseline achieved higher accuracy,
it failed to identify any purchasing sessions.

Logistic Regression identified 246 out of 382
actual purchasing sessions.

## Confusion Matrix

| Actual / Predicted | No Purchase | Purchase |
|---|---:|---:|
| No Purchase | 1,386 | 698 |
| Purchase | 136 | 246 |

## Data Leakage Prevention

- Revenue was excluded from the input features.
- PageValues, BounceRates, and ExitRates were excluded
  due to uncertainty about their availability at prediction time.
- Preprocessing was fitted exclusively on training data.
- Identical feature vectors were grouped during splitting.

## Business Applications

- Identify visitors with higher purchase potential.
- Prioritize marketing and follow-up campaigns.
- Support personalized product recommendations.
- Improve marketing resource allocation.

Predictions indicate statistical associations rather
than causal relationships.

## Technologies

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn,
and Jupyter Notebook.

## How to Run

1. Install the dependencies from the root requirements.txt.
2. Download online_shoppers_intention.csv from UCI.
3. Place the dataset in this project directory.
4. Open online_shopping_prediction.ipynb.
5. Restart the kernel and run all cells.

## Limitations and Future Improvements

- The dataset is highly imbalanced.
- The model generates many false-positive predictions.
- Customer identifiers are unavailable.
- Real-time feature availability has not been validated.
- Classification threshold optimization could improve
  the precision-recall trade-off.
- Additional classification algorithms could be explored.

## Author

Youssef Hossam Eldein Shafey Zaki

Elevvo Machine Learning Internship

## Bonus Experiments

### Classification Threshold Tuning

Threshold selection was performed on a separate
validation set.

| Threshold | Test Precision | Test Recall | Test F1 |
|---:|---:|---:|---:|
| 0.4 | 0.2260 | 0.8141 | 0.3538 |
| 0.5 | 0.2638 | 0.6492 | 0.3752 |

Threshold 0.5 achieved the highest validation F1-score.

### Error Analysis

| Visitor Type | Error Rate |
|---|---:|
| New Visitor | 65.41% |
| Returning Visitor | 28.41% |
| Other | 17.65% |

The Other category contained only 17 sessions.

Results highlight the trade-off between missed
purchasing opportunities and unnecessary follow-ups.
