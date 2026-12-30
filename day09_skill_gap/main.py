from fastapi import FastAPI, HTTPException

from pydantic import BaseModel, ConfigDict, Field

from resume_data import JOBS , RESUMES

from extractor import skill_gap

# Initialize FastApi application

app = FastAPI(
    
    title = "Resume Skill-Gap Analysis API",
    
    description=(
        "Compare fictional resumes against mandatory "
        "job requirements and identify matched and "
        "missing technical skills."
    ),
    
    version="1.0.0"
)

# Define Input structure

class SkillGapRequest(BaseModel):
    
    model_config = ConfigDict(
        str_strip_whitespace=True
    )
    
    job_id: str = Field(
        min_length =1,
        examples=["J03"]
    )
    
    resume_id: str = Field(
        min_length=1,
        examples=["R03"]
    )


# Skill-gap endpoint

@app.post("/skill-gap")
def generate_skill_gap(data: SkillGapRequest):

    if data.job_id not in JOBS:

        raise HTTPException(

            status_code=404,

            detail="Unknown job ID"

        )


    if data.resume_id not in RESUMES:

        raise HTTPException(

            status_code=404,

            detail="Unknown resume ID"

        )


    return skill_gap(

        data.job_id,

        data.resume_id

    )

