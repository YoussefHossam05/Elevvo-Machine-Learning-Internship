# Student Score Prediction

## Overview

This project predicts student exam scores using academic
and behavioral factors through regression models.

Developed as Task 1 of the Elevvo Machine Learning Internship.

## Dataset

- Dataset: Student Performance Factors
- Samples: 6,607
- Target variable: Exam_Score
- Dataset filename: StudentPerformanceFactors.csv

## Machine Learning Models

- Simple Linear Regression
- Multiple Linear Regression

## Project Workflow

1. Data loading and exploration
2. Data quality inspection
3. Feature selection
4. Exploratory data analysis
5. Train/test splitting
6. Model training
7. Performance evaluation
8. Model comparison
9. Prediction on new student data

## Results

| Metric | Simple Regression | Multiple Regression |
|---|---:|---:|
| MAE | 2.4476 | 1.2751 |
| MSE | 10.8559 | 5.0771 |
| RMSE | 3.2948 | 2.2532 |
| R2 Score | 0.2320 | 0.6408 |

Multiple Linear Regression reduced MAE by approximately
47.9% compared with Simple Linear Regression.

## Selected Features

- Hours Studied
- Attendance
- Previous Scores
- Sleep Hours
- Tutoring Sessions

## Technologies

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn,
and Jupyter Notebook.

## How to Run

1. Install the dependencies from the root requirements.txt.
2. Obtain the StudentPerformanceFactors.csv dataset.
3. Place the dataset in this project directory.
4. Open student_score_prediction.ipynb.
5. Restart the kernel and run all cells.

## Limitations and Future Improvements

- Predictions depend on the selected input features.
- The model may underestimate very high exam scores.
- Additional features and nonlinear models could improve
  predictive performance.
- The results do not establish causal relationships.

## Author

Youssef Hossam Eldein Shafey Zaki

Elevvo Machine Learning Internship

## Dataset Source
https://www.kaggle.com/datasets/lainguyn123/student-performance-factors

## Bonus Experiments

### Polynomial Regression

| Degree | MAE | RMSE | R2 |
|---:|---:|---:|---:|
| 1 | 2.4476 | 3.2948 | 0.2320 |
| 2 | 2.4448 | 3.2932 | 0.2328 |
| 3 | 2.4445 | 3.2930 | 0.2328 |

Polynomial regression provided only marginal improvement.

### Feature Combination Experiments

The four-feature model excluding Sleep_Hours achieved
the best observed test results:

- MAE: 1.2732
- RMSE: 2.2515
- R2: 0.6414

Further cross-validation is recommended to confirm
the stability of these findings.
