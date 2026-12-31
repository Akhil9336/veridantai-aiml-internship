# Day 10 – Explainable Match Report

## Overview

MatchLens is an explainable resume matching application
that combines hybrid textual similarity with technical
skill coverage.

The application generates ranked resume reports containing
matching scores, identified skills, missing skills and
plain-English explanations.

## Dataset

- 20 enhanced fictional resumes
- 5 job descriptions
- 61 standard technical skills
- 100 resume-job combinations

The enhanced Day 9 dataset is used consistently across
all matching methods.

The Day 8 hybrid algorithm is reused to recalculate
similarity scores while preserving the original
relevance labels.

## Combined Scoring

Combined Score = w × Hybrid Score + (1 − w) × Skill Coverage

Both component scores are normalized between 0 and 1.

Three combination weights were evaluated — 0.25, 0.50
and 0.75.

The internal Day 8 hybrid weight was fixed at 0.50.

## Evaluation Strategy

- Validation jobs — J01, J02 and J03
- Held-out test jobs — J04 and J05
- Evaluation metric — Precision@3

The best combination weight was selected using only
the validation jobs.

## Performance Comparison

PASTE THE ACTUAL CELL 26 OUTPUT HERE

[View Jupyter Notebook](day10_match_report.ipynb)

## Technology Stack

Python, Pandas, NumPy, Scikit-learn, Sentence Transformers,
FastAPI, Streamlit, Uvicorn and Pytest.

## Installation

```bash
python -m pip install -r requirements.txt
```

The included report_data.json contains precomputed
matching information.

To regenerate the matching data, execute the notebook
with the Day 8 and Day 9 project directories available
in the same repository.

## Run FastAPI

```bash
python -m uvicorn main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

## API Endpoint

`POST /match-report`

### Sample Request

```json
{
  "job_id": "J03",
  "top_k": 3
}
```

### Response Includes

- Resume ID and rank
- Combined score
- Hybrid similarity
- Skill coverage
- Matched and missing skills
- Plain-English explanation

## Run Streamlit

```bash
python -m streamlit run streamlit_app.py
```

Application: http://localhost:8501

## Automated Testing

```bash
python -m pytest -v
```

## Screenshots

### Swagger UI

![Swagger UI](screenshots/swagger_ui.png)

### Streamlit Application

![Streamlit Application](screenshots/streamlit_app.png)

### Pytest Results

![Pytest Results](screenshots/pytest_results.png)

## Limitations

1. The small fictional dataset and two held-out jobs
   limit the generalization of evaluation results.

2. Dictionary-based skill extraction may miss indirectly
   expressed skills, and a single combination weight
   may not be equally suitable for every job role.

## Responsible Use

The application supports human reviewers by presenting
matching evidence and identified skill gaps.

The results do not measure actual proficiency,
professional experience or overall candidate suitability.