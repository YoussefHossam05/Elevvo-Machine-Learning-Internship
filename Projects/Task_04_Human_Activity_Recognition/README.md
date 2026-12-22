# Human Activity Recognition Using Smartphones

## Overview

This project classifies human physical activities using
accelerometer and gyroscope features collected from smartphones.

Developed as Task 4 of the Elevvo Machine Learning Internship.

## Dataset

- Dataset: Human Activity Recognition Using Smartphones
- Source: UCI Machine Learning Repository
- Total samples: 10,299
- Training samples: 7,352
- Testing samples: 2,947
- Input features: 561
- Participants: 30
- Activity classes: 6

Dataset link:
https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones

## Activity Classes

- Walking
- Walking Upstairs
- Walking Downstairs
- Sitting
- Standing
- Laying

## Machine Learning Models

- Dummy Classifier (Majority-Class Baseline)
- Random Forest Classifier

## Project Workflow

1. Load training and testing datasets
2. Assign feature names and activity labels
3. Inspect data quality and class distribution
4. Verify subject separation
5. Train the baseline model
6. Train the Random Forest classifier
7. Evaluate model performance
8. Analyze the confusion matrix
9. Compare models and interpret classification errors

## Data Splitting Strategy

The original dataset split was preserved.

- Training participants: 21
- Testing participants: 9
- Overlapping participants: 0

Subject-separated testing provides a more realistic
evaluation of generalization to unseen users.

## Results

| Metric | Baseline | Random Forest |
|---|---:|---:|
| Accuracy | 18.22% | 92.57% |
| Macro Precision | 3.04% | 92.71% |
| Macro Recall | 16.67% | 92.28% |
| Macro F1-Score | 5.14% | 92.41% |

- Correct predictions: 2,728
- Incorrect predictions: 219
- Random Forest estimators: 100
- Observed training time: approximately 1.18 seconds

Training time may vary depending on hardware.

## Per-Activity Performance

| Activity | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| Walking | 0.89 | 0.97 | 0.93 |
| Walking Upstairs | 0.90 | 0.89 | 0.89 |
| Walking Downstairs | 0.97 | 0.87 | 0.91 |
| Sitting | 0.91 | 0.89 | 0.90 |
| Standing | 0.90 | 0.92 | 0.91 |
| Laying | 1.00 | 1.00 | 1.00 |

## Error Analysis

The most frequent classification errors occurred between:

- Sitting and Standing
- Walking Upstairs and Walking
- Walking Downstairs and Walking Upstairs

These activities may produce similar sensor patterns,
making them more difficult to distinguish.

## Potential Applications

- Fitness and activity tracking
- Smart wearable devices
- Human motion recognition
- Healthcare monitoring
- Sensor-based intelligent systems

## Technologies

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn,
and Jupyter Notebook.

## How to Run

1. Install the dependencies from the root requirements.txt.
2. Download the dataset from the UCI repository.
3. Extract the UCI HAR Dataset folder into this project directory.
4. Ensure the dataset folder contains features.txt,
   activity_labels.txt, train/, and test/ directly.
5. Open human_activity_recognition.ipynb.
6. Restart the kernel and run all cells.

## Limitations and Future Improvements

- The dataset contains only 30 participants.
- The model recognizes six predefined activities.
- The model uses pre-extracted sensor features.
- Generalization to different devices and sensor positions
  has not been evaluated.
- Real-time activity recognition has not been tested.

Future improvements include:

- Comparing Random Forest with SVM.
- Feature importance analysis.
- Dimensionality reduction using PCA.
- Real-time sensor data processing.
- Model deployment through a REST API.

## Author

Youssef Hossam Eldein Shafey Zaki

Elevvo Machine Learning Internship

## Bonus Experiments

### Principal Component Analysis (PCA)

| Experiment | Dimensions | Accuracy | Macro F1 | Training Time (s) |
|---|---:|---:|---:|---:|
| Full Features | 561 | 92.57% | 92.41% | 1.1467 |
| PCA 95% | 67 | 91.14% | 90.88% | 0.8480 |
| PCA 50 | 50 | 90.19% | 89.91% | 0.6137 |

PCA 95% reduced dimensionality by approximately 88.06%.

The experiment preserved the original subject-separated
train/test split and fitted PCA only on training data.

Training times are hardware-dependent.
