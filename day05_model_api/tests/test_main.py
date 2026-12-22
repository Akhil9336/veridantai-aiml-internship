import pytest

from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():

    # Context manager triggers FastAPI startup and shutdown
    with TestClient(app) as test_client:
        yield test_client


def test_health_endpoint(client):

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "ok",
        "model_loaded": True
    }


def test_valid_prediction(client):

    payload = {
        "MedInc": 5.0,
        "HouseAge": 25,
        "AveRooms": 6.0,
        "AveBedrms": 1.0,
        "Population": 1000,
        "AveOccup": 3.0,
        "Latitude": 34.05,
        "Longitude": -118.25
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert isinstance(result["predicted_price"], (int, float))
    assert result["predicted_price"] > 0
    assert result["currency"] == "USD"


def test_missing_feature(client):

    payload = {
        "MedInc": 5.0,
        "HouseAge": 25,
        "AveRooms": 6.0,
        "AveBedrms": 1.0,
        "Population": 1000,
        "AveOccup": 3.0,
        "Latitude": 34.05
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_negative_feature(client):

    payload = {
        "MedInc": -5.0,
        "HouseAge": 25,
        "AveRooms": 6.0,
        "AveBedrms": 1.0,
        "Population": 1000,
        "AveOccup": 3.0,
        "Latitude": 34.05,
        "Longitude": -118.25
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422