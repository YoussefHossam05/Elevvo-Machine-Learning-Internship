# Elevvo Machine Learning Internship

## Overview

This repository contains five machine learning projects
completed during the Elevvo Machine Learning Internship.

The projects demonstrate practical experience in supervised
and unsupervised learning, data preprocessing, exploratory
data analysis, model training, evaluation, and interpretation.

## Projects

| Task | Project | Machine Learning Type | Main Algorithm |
|---|---|---|---|
| 01 | [Student Score Prediction](Projects/Task_01_Student_Score_Prediction) | Regression | Linear Regression |
| 02 | [Customer Segmentation](Projects/Task_02_Customer_Segmentation) | Clustering | K-Means |
| 03 | [Online Shopping Prediction](Projects/Task_03_Online_Shopping_Prediction) | Binary Classification | Logistic Regression |
| 04 | [Human Activity Recognition](Projects/Task_04_Human_Activity_Recognition) | Multiclass Classification | Random Forest |

## Key Results

### Task 01 - Student Score Prediction

- Multiple Linear Regression R2 Score: 0.6408
- Mean Absolute Error: 1.2751
- MAE reduction: approximately 47.9%

### Task 02 - Customer Segmentation

- Customers segmented: 200
- Optimal number of clusters: 5
- Silhouette Score: 0.5547

### Task 03 - Online Shopping Prediction

- Recall: 64.40%
- Precision: 26.06%
- F1-Score: 37.10%
- Successfully identified 246 out of 382 purchasing sessions.
- Addressed class imbalance and potential data leakage.

### Task 04 - Human Activity Recognition

- Accuracy: 92.57%
- Macro F1-Score: 92.41%
- Recognized six human activities.
- Evaluated performance using unseen participants.

## Technical Skills

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Selection
- Feature Scaling
- Categorical Encoding
- Regression
- Clustering
- Binary and Multiclass Classification
- Class Imbalance Handling
- Data Leakage Prevention
- Model Evaluation and Comparison
- Confusion Matrix Analysis
- Business Interpretation

## Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Git and GitHub
- Visual Studio Code

## Repository Structure

    Elevvo-Machine-Learning-Internship/
    |
    |-- README.md
    |-- requirements.txt
    |-- .gitignore
    |
    +-- Projects/
        |-- Task_01_Student_Score_Prediction/
        |-- Task_02_Customer_Segmentation/
        |-- Task_03_Online_Shopping_Prediction/
        +-- Task_04_Human_Activity_Recognition/

Each project contains a Jupyter Notebook and a dedicated
README describing its methodology, results, limitations,
and execution instructions.

## Getting Started

### 1. Clone the repository

Clone this repository using Git and navigate to its root.

### 2. Create a virtual environment

    python -m venv .venv

### 3. Activate the virtual environment

Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

Linux or macOS:

    source .venv/bin/activate

### 4. Install dependencies

    python -m pip install -r requirements.txt

### 5. Prepare the datasets

Follow the dataset instructions provided in each
project README.

Datasets are not included in this repository.

### 6. Run the projects

Open the desired notebook using Visual Studio Code
with the Python and Jupyter extensions.

Select the virtual environment as the notebook kernel,
restart the kernel, and run all cells.

## Future Development

- Advanced machine learning algorithms
- Hyperparameter optimization
- Model deployment using REST APIs
- Integration between backend systems and AI models
- Real-time machine learning applications
- Computer vision and intelligent perception systems

## About the Author

Youssef Hossam Eldein Shafey Zaki

Interested in Backend Development, Artificial Intelligence,
Machine Learning, and intelligent perception systems.

## Acknowledgments

Thanks to Elevvo for providing the opportunity to develop
practical machine learning skills through project-based
training.

Dataset credits belong to their respective original providers.

## Completed Bonus Experiments

| Project | Additional Experiments | Status |
|---|---|---|
| Student Score Prediction | Polynomial Regression, Feature Combinations | Completed |
| Customer Segmentation | DBSCAN, Cluster Spending Analysis | Completed |
| Online Shopping Prediction | Threshold Tuning, Error Analysis | Completed |
| Human Activity Recognition | PCA, Performance and Training Time Comparison | Completed |

These experiments extend the original projects through
additional model comparisons, feature engineering,
classification threshold analysis, and dimensionality reduction.


## Task 05 - Market Basket Analysis

[View Project](./Projects/Task_05_Market_Basket_Analysis)

- Algorithm: Apriori and Association Rule Mining
- Transactions analyzed: 19,776
- Unique product descriptions: 4,009
- Maximum observed lift: 18.23
- Bonus: Cross-country comparison between UK and Germany

All five Level 1 projects and their bonus experiments
have been completed.

## Industry-Level Projects

### Industrial Predictive Maintenance

[View Project](./Projects/Industry_02_Predictive_Maintenance)

- Physics-inspired feature engineering
- Multiple Random Forest classifiers
- Cost-sensitive classification threshold optimization
- Optimized test F1-score: 84.55%
- Sensor correlation analysis
- Serialized models ready for API integration
