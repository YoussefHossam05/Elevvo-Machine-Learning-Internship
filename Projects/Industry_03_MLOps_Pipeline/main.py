import math
import joblib
import pandas as pd

from pathlib import Path
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from schemas import MachineInput


app = FastAPI(
    title="Predictive Maintenance API",
    version="1.0.0",
    description="Machine failure prediction using trained ML models."
)


MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "Industry_02_Predictive_Maintenance"
    / "artifacts"
    / "predictive_maintenance.pkl"
)

artifact = joblib.load(MODEL_PATH)

models = artifact["models"]
thresholds = artifact["thresholds"]


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):

    errors = [
        {
            "field": list(error["loc"]),
            "message": error["msg"]
        }
        for error in exc.errors()
    ]

    return JSONResponse(
        status_code=400,
        content={"detail": errors}
    )


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "model_version": artifact["model_version"],
        "models_loaded": len(models)
    }


@app.post("/predict")
def predict(data: MachineInput):

    features = pd.DataFrame([{
        "Type": data.product_type,
        "Air temperature [K]": data.air_temperature,
        "Process temperature [K]": data.process_temperature,
        "Rotational speed [rpm]": data.rotational_speed,
        "Torque [Nm]": data.torque,
        "Tool wear [min]": data.tool_wear,

        "Temperature Difference": (
            data.process_temperature - data.air_temperature
        ),

        "Mechanical Power": (
            data.torque * data.rotational_speed * 2 * math.pi / 60
        ),

        "Tool Wear Torque": data.tool_wear * data.torque
    }])

    features = features[artifact["engineered_features"]]

    results = {}

    for target, model in models.items():

        probability = float(
            model.predict_proba(features)[0, 1]
        )

        threshold = thresholds[target]
        enabled = threshold <= 1.0

        results[target] = {
            "probability": round(probability, 4),
            "threshold": threshold if enabled else None,
            "alert_enabled": enabled,
            "prediction": int(probability >= threshold)
                          if enabled else None
        }

    return {
        "model_version": artifact["model_version"],
        "predictions": results
    }
from fastapi.responses import FileResponse


@app.get("/", include_in_schema=False)
def dashboard():

    return FileResponse(
        Path(__file__).resolve().parent / "index.html"
    )