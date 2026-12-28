# Day 07 – Resume to Job Matching Using TF-IDF & Cosine Similarity

## 1. Project Overview

An NLP-based resume matching system that ranks candidates according
to their textual relevance to a job description using TF-IDF and
Cosine Similarity. The system returns the top three matching resumes
with similarity scores and matched keywords through FastAPI.

## 2. Dataset

The project uses a synthetic dataset containing:

- 15 fictional resumes
- 5 job descriptions
- 5 professional roles

| Job ID | Job Role |
|--------|----------|
| J01 | Data Analyst |
| J02 | Machine Learning Engineer |
| J03 | Backend Developer |
| J04 | Frontend Developer |
| J05 | QA Automation Engineer |

All resumes exclude names, gender, age and college information.

## 3. Methodology

- Text cleaning and normalization
- Manual relevance labeling
- TF-IDF vectorization
- Cosine similarity calculation
- Resume ranking and top-three selection
- Matched keyword extraction

## 4. Evaluation

The resume matching system was evaluated using
Precision@3 by comparing the top three recommended
resumes against manually assigned relevance labels.

### Precision@3 Formula

Precision@3 = Number of Relevant Resumes in Top 3 / 3

### Evaluation Results

| Job ID | Job Role | Predicted Top 3 | Precision@3 |
|--------|----------|-----------------|-------------|
| J01 | Data Analyst | R01, R11, R06 | 100% |
| J02 | Machine Learning Engineer | R02, R07, R12 | 100% |
| J03 | Backend Developer | R03, R13, R15 | 66.67% |
| J04 | Frontend Developer | R04, R09, R14 | 100% |
| J05 | QA Automation Engineer | R05, R10, R13 | 100% |

### Overall Mean Precision@3

**93.33%**

The system correctly identified 14 out of 15
recommended resumes across five job descriptions.

### Error Analysis

R13, a QA Automation Engineer resume, ranked second
for the Backend Developer role with a cosine similarity
score of 0.6411 due to overlapping technical keywords
such as FastAPI, PostgreSQL and authentication.

This demonstrates a limitation of TF-IDF in
distinguishing between different professional
responsibilities that share similar technical vocabulary.

[View Jupyter Notebook](day07_resume_matcher.ipynb)

## 5. Fairness Considerations

- Keyword-based ranking may overlook relevant experience.
- Keyword stuffing may influence similarity scores.
- Different terminology may disadvantage qualified candidates.
- Manual relevance labels may introduce human bias.
- Recruitment decisions should include human review.

## 6. Technology Stack

Python, Pandas, Scikit-learn, TF-IDF, Cosine Similarity,
FastAPI, Pydantic, Uvicorn and Pytest.

## 7. Installation & Execution

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run FastAPI

```bash
python -m uvicorn main:app --reload
```

**Swagger UI:** http://127.0.0.1:8000/docs

## 8. API Usage

**Endpoint:** `POST /match`

### Sample Request

```json
{
  "job_id": "J01"
}
```

### Response Includes

- Job ID and job role
- Top three matching resume IDs
- Cosine similarity scores
- Matched keywords

### Swagger UI

![Swagger UI](screenshots/swagger_ui.png)

## 9. Automated Testing

```bash
python -m pytest -v
```

Test cases cover valid job IDs, ranking order, similarity
scores, matched keywords and invalid input handling.

![Pytest Results](screenshots/pytest_results.png)

---

