
# Day 5 – California Housing Prediction API

## Project Overview

This project converts the trained California Housing regression model into a prediction service using FastAPI and Streamlit.

It allows users to submit housing district characteristics and receive an estimated median house value through a REST API and an interactive web interface.

## Technology Stack

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic
- Scikit-learn
- Streamlit
- Pandas and NumPy
- Joblib
- Pytest

## Selected Machine Learning Model

HistGradientBoostingRegressor was selected after comparison with Random Forest.

| Evaluation Metric | Result |
|---|---:|
| Tuned CV RMSE | 0.4623 |
| Test RMSE | 0.4435 |
| Test MAE | 0.2915 |
| Test R² | 0.8499 |
| Model Size | 1.17 MB |

The model reduced storage requirements by approximately 99.60% compared with the original Random Forest artifact.

## Project Structure

```text
day05_model_api/
├── app/
│   └── main.py
├── tests/
│   └── test_main.py
├── docs/
│   ├── swagger_health.png
│   ├── swagger_predict.png
│   ├── pytest_results.png
│   └── streamlit_app.png
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 1. Model Training

The model is trained in the Day 4 notebook:

`../day04_housing_regression.ipynb`

Open and execute the notebook to regenerate the tuned HistGradientBoosting model.

After training, copy the generated model into this project folder:

```powershell
Copy-Item ..\housing_model.joblib .\housing_model.joblib
```

The generated model artifact is excluded from Git. It must be regenerated locally before starting the API.

## 2. Environment Setup

Activate the Conda environment and navigate to this folder:

```powershell
conda activate veridantai
cd day05_model_api
```

Install the pinned dependencies:

```powershell
python -m pip install -r requirements.txt
```

## 3. Run the FastAPI Service

Start the API:

```powershell
python -m uvicorn app.main:app --reload
```

Swagger documentation:

http://127.0.0.1:8000/docs

## 4. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API and model availability |
| POST | `/predict` | Predict median housing value |

The prediction endpoint accepts eight district-level housing features and returns:

```json
{
  "predicted_price": 279542.76,
  "currency": "USD"
}
```

The predicted target is converted from units of $100,000 into USD.

## 5. Run Automated Tests

Execute:

python -m pytest -v

Four tests cover health status, successful prediction, missing input validation and negative input validation.

## 6. Run the Streamlit Application

Keep FastAPI running in another terminal.

Start Streamlit:

```powershell
streamlit run streamlit_app.py
```

Open:

http://localhost:8501

## 7. Application Screenshots

### Swagger API – Successful Prediction

![Swagger prediction](docs/swagger_predict.png)

### Streamlit – Housing Price Prediction Interface

![Streamlit application](docs/streamlit_app.pdf)

### Automated Test Results

[View the pytest screenshot](docs/pytest_results.png)

## 8. Model File Management

The generated `housing_model.joblib` file is excluded from Git using `.gitignore`.

To regenerate it, execute the Day 4 notebook and copy the output model into this directory.

## Conclusion

The Day 5 implementation integrates the trained HistGradientBoosting model with a FastAPI backend, Pydantic input validation, automated testing and a Streamlit frontend.

The application provides a reusable interface for California housing value predictions.
