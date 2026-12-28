from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict

from resume_data import JOBS
from matcher import (
    load_model,
    get_embedding_scores,
    get_scores,
    rank_resumes,
    get_matched_keywords
)

# Load model once during application startup

@asynccontextmanager
async def lifespan(app: FastAPI):
    
    load_model()
    
    get_embedding_scores()
    
    print("MiniLM model loaded successfully!")
    
    yield
    
app = FastAPI(
    title="Semantic Resume Matching API",
    description="TF-IDF, MiniLM and Hybrid Resume Matching",
    version="1.0.0",
    lifespan=lifespan
)    

# Request validation

class MatchRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    job_id: str = Field(min_length=1)

    method: Literal[
        "tfidf",
        "embedding",
        "hybrid"
    ] = "tfidf"

    alpha: float = Field(
        default=0.5,
        ge=0,
        le=1
    )


# Matching endpoint

@app.post("/match")
def match_resumes(data: MatchRequest):

    job_id = data.job_id.upper()

    if job_id not in JOBS:

        raise HTTPException(
            status_code=404,
            detail="Job ID not found"
        )

    scores = get_scores(
        data.method,
        data.alpha
    )

    matches = rank_resumes(
        job_id,
        scores,
        top_k=3
    )

    for item in matches:

        item["matched_keywords"] = (
            get_matched_keywords(
                job_id,
                item["resume_id"]
            )
        )

    return {

        "job_id": job_id,

        "job_role": JOBS[job_id]["role"],

        "method": data.method,

        "alpha": (
            data.alpha
            if data.method == "hybrid"
            else None
        ),

        "top_matches": matches

    }