# Customer Segmentation

## Overview

This project applies unsupervised machine learning to
segment mall customers based on their annual income
and spending behavior.

Developed as Task 2 of the Elevvo Machine Learning Internship.

## Dataset

- Dataset: Mall Customer Segmentation Data
- Samples: 200
- Original columns: 5
- Dataset filename: Mall_Customers.csv
- Source: https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python

## Machine Learning Algorithm

- K-Means Clustering

## Selected Features

- Annual Income (k$)
- Spending Score (1-100)

## Project Workflow

1. Data loading and inspection
2. Exploratory data analysis
3. Feature selection
4. Feature scaling using StandardScaler
5. Elbow method analysis
6. Silhouette score analysis
7. K-Means clustering
8. Cluster visualization
9. Customer profiling and business interpretation

## Results

- Optimal number of clusters: 5
- Silhouette Score: 0.5547
- Total customers segmented: 200

## Customer Segments

| Segment | Customers | Avg. Income (k$) | Avg. Spending Score |
|---|---:|---:|---:|
| Average Customers | 81 | 55.30 | 49.52 |
| Premium Customers | 39 | 86.54 | 82.13 |
| Enthusiastic Shoppers | 22 | 25.73 | 79.36 |
| Potential Customers | 35 | 88.20 | 17.11 |
| Budget Customers | 23 | 26.30 | 20.91 |

## Business Applications

- Personalized marketing campaigns
- Customer retention strategies
- Customer loyalty programs
- Targeted promotional offers
- Marketing resource allocation

## Technologies

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn,
and Jupyter Notebook.

## How to Run

1. Install the dependencies from the root requirements.txt.
2. Download Mall_Customers.csv from the dataset source.
3. Place the dataset in this project directory.
4. Open customer_segmentation.ipynb.
5. Restart the kernel and run all cells.

## Limitations and Future Improvements

- The dataset contains only 200 customers.
- Clustering uses only two input features.
- K-Means is sensitive to feature selection and scaling.
- Customer segments require real-world business validation.
- Additional clustering algorithms could be explored.

## Author

Youssef Hossam Eldein Shafey Zaki

Elevvo Machine Learning Internship

## Bonus Experiments

### DBSCAN Clustering

| Metric | K-Means | DBSCAN |
|---|---:|---:|
| Clusters | 5 | 6 |
| Noise Points | 0 | 23 |
| Silhouette Score | 0.5547 | 0.5577 |

DBSCAN parameters:

- EPS: 0.35
- Min Samples: 5
- Noise Percentage: 11.5%

DBSCAN silhouette was calculated on non-noise points,
so the scores are not directly comparable.

K-Means provides comprehensive customer segmentation,
while DBSCAN helps identify irregular customer patterns.
