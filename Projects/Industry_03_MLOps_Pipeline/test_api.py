from fastapi.testclient import TestClient

from main import app


client = TestClient(app)

valid_data = {
    "product_type": "M",
    "air_temperature": 298.1,
    "process_temperature": 308.6,
    "rotational_speed": 1551,
    "torque": 42.8,
    "tool_wear": 0
}


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["models_loaded"] == 6


def test_valid_prediction():
    response = client.post("/predict", json=valid_data)

    assert response.status_code == 200
    assert len(response.json()["predictions"]) == 6


def test_invalid_data_type():
    invalid_data = {**valid_data, "rotational_speed": "invalid"}

    response = client.post("/predict", json=invalid_data)

    assert response.status_code == 400


def test_negative_torque():
    invalid_data = {**valid_data, "torque": -10}

    response = client.post("/predict", json=invalid_data)

    assert response.status_code == 400


def test_missing_field():
    invalid_data = valid_data.copy()
    del invalid_data["torque"]

    response = client.post("/predict", json=invalid_data)

    assert response.status_code == 400


def test_disabled_models():
    response = client.post("/predict", json=valid_data)

    predictions = response.json()["predictions"]

    assert predictions["TWF"]["prediction"] is None
    assert predictions["RNF"]["prediction"] is None


def test_dashboard():
    response = client.get("/")

    assert response.status_code == 200
    assert "Industrial Predictive Maintenance" in response.text