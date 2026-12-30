# Day 09 – Skill Extraction and Skill-Gap Analysis

## Overview

An NLP-based skill extraction system that identifies
technical skills from fictional resumes and compares
them against mandatory job requirements.

The system provides matched skills, missing skills
and skill coverage percentages to support human reviewers.

## Dataset

- 20 enhanced fictional resumes
- 5 job descriptions
- 61 standard technical skills with alternative names
- 10 manually labeled resumes
- 100 resume-job comparisons

All data is fictional and excludes personal identifiers.

## Features

- Dictionary-based skill extraction
- Regular expression matching
- Skill alias normalization
- Special handling of C, C++, C#, R and Go
- Matched and missing skill identification
- Skill coverage calculation

## Skill Coverage

Coverage (%) = (Matched Skills / Required Skills) × 100

## Evaluation

| Extraction Method | Precision | Recall |
|---|---:|---:|
| Standard Matching | 98.00% | 60.49% |
| Alias-Based Matching | 98.63% | 88.89% |

The extraction system is evaluated using manually labeled
resumes with precision and recall.

The notebook includes a comparison of standard and
alias-based matching, extraction error analysis
and system limitations.

[View Jupyter Notebook](day09_skill_gap.ipynb)

## Technology Stack

Python, Pandas, Regular Expressions, FastAPI,
Pydantic, Uvicorn and Pytest.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run the API

```bash
python -m uvicorn main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

## API Endpoint

`POST /skill-gap`

### Sample Request

```json
{
  "job_id": "J03",
  "resume_id": "R03"
}
```

### Response Includes

- Required skills
- Matched skills
- Missing skills
- Total required and matched skills
- Skill coverage percentage

## Swagger UI

![Swagger UI](screenshots/swagger_ui.png)

## Automated Testing

```bash
python -m pytest -v
```

The test suite covers valid requests, unknown IDs,
missing inputs, zero skill matches, skill aliases
and programming language recognition.

![Pytest Results](screenshots/pytest_results.png)

## Limitations and Responsible Use

Missing skills indicate skills that were not detected
in the resume text.

The system does not measure proficiency, experience
or practical ability. Its reports support human review.