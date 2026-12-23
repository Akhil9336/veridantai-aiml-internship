from fastapi import FastAPI
from pydantic import BaseModel, Field, ConfigDict
from pathlib import Path
import joblib


# Initialize application
app = FastAPI(
    title="SMS Spam Classifier API",
    description="Classifies SMS messages as Spam or Ham",
    version="1.0.0"
)


# Load trained model
model_path = Path(__file__).parent / "spam_model.joblib"

model = joblib.load(model_path)


# Define input structure
class SMSRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(min_length=1)


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "SMS Spam Classifier API is running"
    }


# Prediction endpoint
@app.post("/classify")
def classify_sms(data: SMSRequest):

    prediction = model.predict([data.message])[0]

    return {
        "prediction": "Spam" if prediction == 1 else "Ham"
    }