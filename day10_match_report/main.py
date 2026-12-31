import json

from pathlib import Path

from fastapi import FastAPI, HTTPException

# Import data validation components
from pydantic import BaseModel, ConfigDict, Field

# Import ranking function
from scoring import rank_reports


# Initialize FastAPI application
app = FastAPI(

    title="Explainable Resume Match API",

    description=(
        "Generate explainable resume matching reports "
        "using hybrid similarity and skill coverage."
    ),

    version="1.0.0"

)


DATA_PATH = Path(__file__).with_name("report_data.json")


with DATA_PATH.open("r", encoding="utf-8") as file:

    DATA = json.load(file)


JOBS = DATA["jobs"]

WEIGHT = DATA["selected_weight"]


# Define the input structure
class MatchRequest(BaseModel):

    # Remove unnecessary whitespace
    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    # Accept a valid job ID
    job_id: str = Field(
        min_length=1,
        examples=["J03"]
    )

    # Accept between one and ten results
    top_k: int = Field(

        default=3,

        ge=1,

        le=10,

        strict=True

    )


# Define the required API endpoint
@app.post("/match-report")
def match_report(request: MatchRequest):

    # Check whether the job exists
    if request.job_id not in JOBS:

        raise HTTPException(

            status_code=404,

            detail="Unknown job ID"

        )


    # Retrieve the selected job
    job = JOBS[request.job_id]


    # Rank all twenty resumes
    ranked = rank_reports(

        job["candidates"],

        WEIGHT

    )


    return {

        "job_id": request.job_id,

        "job_role": job["role"],

        "selected_weight": WEIGHT,

        "total_results": request.top_k,

        "results": ranked[:request.top_k],

        "note": (

            "For human review only. Missing skills indicate "
            "skills not identified in the resume text."

        )

    }