from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict

from matcher import rank_resumes
from resume_data import JOBS


app = FastAPI(
    title="Resume Matching API",
    description="Match resumes using TF-IDF and cosine similarity",
    version="1.0.0"
)


class MatchRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    ) 

    job_id: str = Field(min_length=1)


@app.post("/match")
def match_resumes(data: MatchRequest):

    job_id = data.job_id.upper()

    if job_id not in JOBS:

        raise HTTPException(
            status_code=404,
            detail="Job ID not found"
        )

    top_matches = rank_resumes(job_id)[:3]

    return {
        "job_id": job_id,
        "job_role": JOBS[job_id]["role"],
        "top_matches": top_matches
    }