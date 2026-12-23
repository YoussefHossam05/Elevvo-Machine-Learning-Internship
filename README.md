# Elevvo Machine Learning Internship

A portfolio of seven practical projects covering supervised
learning, unsupervised learning, association rule mining,
industrial machine learning, and containerized model serving.

## Level 1 Projects

| Task | Project | Algorithm | Key Result |
|---|---|---|---|
| 01 | [Student Score Prediction](./Projects/Task_01_Student_Score_Prediction) | Linear and Polynomial Regression | R2: 0.6414 |
| 02 | [Customer Segmentation](./Projects/Task_02_Customer_Segmentation) | K-Means and DBSCAN | 5 K-Means clusters |
| 03 | [Online Shopping Prediction](./Projects/Task_03_Online_Shopping_Prediction) | Logistic Regression | Recall: 81.41% at threshold 0.4 |
| 04 | [Human Activity Recognition](./Projects/Task_04_Human_Activity_Recognition) | Random Forest and PCA | Accuracy: 92.57% |
| 05 | [Market Basket Analysis](./Projects/Task_05_Market_Basket_Analysis) | Apriori and Association Rules | Maximum lift: 18.23 |

All five Level 1 tasks and their requested bonus experiments
were completed.

## Industry-Level Projects

| Task | Project | Technologies |
|---|---|---|
| 02 | [Industrial Predictive Maintenance](./Projects/Industry_02_Predictive_Maintenance) | Random Forest, Feature Engineering, Threshold Optimization |
| 03 | [End-to-End MLOps Pipeline](./Projects/Industry_03_MLOps_Pipeline) | FastAPI, Pydantic, Docker, Pytest, GitHub Actions |

## Industrial Predictive Maintenance

- Six trained classifiers
- Machine failure test precision: 94.55%
- Machine failure test recall: 76.47%
- F1-score: 84.55%
- False Discovery Rate: 5.45%
- Sensor correlation analysis
- Serialized models for API integration

Threshold optimization improved recall, although test FDR
increased compared with the default threshold.

## MLOps Application

- REST API with Swagger documentation
- Strict input validation and HTTP 400 responses
- Interactive dashboard with JSON upload
- Docker containerization
- Seven automated tests passed on Windows and Linux
- GitHub Actions Continuous Integration workflow

## Technical Skills

- Python, Pandas and NumPy
- Exploratory Data Analysis
- Data Cleaning and Preprocessing
- Regression and Classification
- Clustering and Dimensionality Reduction
- Association Rule Mining
- Feature Engineering and Data Leakage Prevention
- Model Evaluation and Threshold Optimization
- REST API Development
- Docker Containerization
- Automated Testing and Continuous Integration

## Getting Started

For the machine learning notebooks, create and activate a
Python 3.11 virtual environment and install dependencies:

    python -m pip install -r requirements.txt

Download the datasets using the links and instructions in
each project README. Datasets are not included.

For the MLOps application, follow the instructions in
the Industry_03_MLOps_Pipeline README.

## Limitations

These projects are educational prototypes. Their findings
do not establish causality or guarantee real-world
performance. The predictive maintenance system is not
certified for industrial safety applications.

## Author

Youssef Hossam Eldein Shafey Zaki

Computer Engineering Graduate interested in Artificial
Intelligence, Computer Vision and Software Development.

## Acknowledgments

Thanks to Elevvo for the project-based learning opportunity.
Dataset credits belong to their original providers.
