FROM python:3.11-slim

WORKDIR /app

COPY Projects/Industry_03_MLOps_Pipeline/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY Projects/Industry_03_MLOps_Pipeline/main.py Projects/Industry_03_MLOps_Pipeline/
COPY Projects/Industry_03_MLOps_Pipeline/schemas.py Projects/Industry_03_MLOps_Pipeline/
COPY Projects/Industry_03_MLOps_Pipeline/test_api.py Projects/Industry_03_MLOps_Pipeline/

COPY Projects/Industry_02_Predictive_Maintenance/artifacts/predictive_maintenance.pkl Projects/Industry_02_Predictive_Maintenance/artifacts/
COPY Projects/Industry_03_MLOps_Pipeline/index.html Projects/Industry_03_MLOps_Pipeline/

WORKDIR /app/Projects/Industry_03_MLOps_Pipeline

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]