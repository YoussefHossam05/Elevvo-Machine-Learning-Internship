# End-to-End MLOps Pipeline

## Overview

Industry-Level Task 3 of the Elevvo Machine Learning Internship.

A containerized machine learning application for industrial
predictive maintenance.

## Technologies

Python, FastAPI, Pydantic, Scikit-learn, Joblib, Docker,
Pytest, GitHub Actions, HTML, CSS and JavaScript.

## Features

- Six trained Random Forest classifiers
- Physics-inspired feature engineering
- Strict input validation
- HTTP 400 responses for invalid requests
- Model versioning and classification thresholds
- Interactive dashboard with JSON file upload
- Automated API testing
- Docker-based Continuous Integration

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Interactive dashboard |
| GET | /health | Health check |
| POST | /predict | Machine failure prediction |
| GET | /docs | Swagger documentation |

## Run with Docker

Execute from the repository root:

    docker build -t predictive-maintenance-api:1.0.0 -f Projects/Industry_03_MLOps_Pipeline/Dockerfile .

    docker run --rm -p 127.0.0.1:8000:8000 predictive-maintenance-api:1.0.0

Dashboard: http://127.0.0.1:8000

Swagger: http://127.0.0.1:8000/docs

## Automated Testing

Seven tests passed on Windows and inside Linux Docker.

GitHub Actions is configured to build the Docker image
and run automated tests on pushes and pull requests.

## Limitations

- Learning prototype trained on synthetic data.
- Model scores are not calibrated risk estimates.
- TWF and RNF automatic alerts are disabled.
- Not certified for industrial safety applications.
- Production continuous deployment is not included.

## Author

Youssef Hossam Eldein Shafey Zaki
