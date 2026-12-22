from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field


# Locate the trained model
MODEL_PATH = Path(__file__).resolve().parent.parent / "housing_model.joblib"


# Load model once when the application starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}"
        )

    app.state.model = joblib.load(MODEL_PATH)

    yield

    app.state.model = None


app = FastAPI(
    title="California Housing Price Prediction API",
    description="Predict California housing values using HistGradientBoosting.",
    version="1.0.0",
    lifespan=lifespan
)


# Input validation
class HousingFeatures(BaseModel):

    MedInc: float = Field(ge=0)
    HouseAge: float = Field(ge=0, le=100)
    AveRooms: float = Field(gt=0)
    AveBedrms: float = Field(ge=0)
    Population: float = Field(ge=0)
    AveOccup: float = Field(gt=0)
    Latitude: float = Field(ge=-90, le=90)
    Longitude: float = Field(ge=-180, le=180)


@app.get("/health")
def health(request: Request):

    return {
        "status": "ok",
        "model_loaded": request.app.state.model is not None
    }


@app.post("/predict")
def predict(
    features: HousingFeatures,
    request: Request
):

    model = request.app.state.model

    # Convert input into DataFrame
    input_data = pd.DataFrame([features.model_dump()])

    # Generate engineered features
    input_data["rooms_per_household"] = (
        input_data["AveRooms"] / input_data["AveOccup"]
    )

    input_data["bedrooms_ratio"] = (
        input_data["AveBedrms"] / input_data["AveRooms"]
    )

    input_data["population_per_household"] = (
        input_data["Population"] / input_data["AveOccup"]
    )

    # Match the training feature order
    feature_order = [
        "MedInc",
        "HouseAge",
        "AveRooms",
        "AveBedrms",
        "Population",
        "AveOccup",
        "Latitude",
        "Longitude",
        "rooms_per_household",
        "bedrooms_ratio",
        "population_per_household"
    ]

    input_data = input_data[feature_order]

    # Generate prediction
    predicted_value = float(model.predict(input_data)[0])

    # California Housing target is in units of $100,000
    predicted_price_usd = predicted_value * 100000

    return {
        "predicted_price": round(predicted_price_usd, 2),
        "currency": "USD"
    }