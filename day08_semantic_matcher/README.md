# Day 08 – Smarter Resume Matching Using Sentence Embeddings, TF-IDF & Hybrid Scoring

## 1. Project Overview

This project extends the Day 7 Resume Matching System by introducing
Sentence Embeddings and Hybrid Scoring to improve resume relevance
ranking and identify semantic similarities between resumes and
job descriptions.

Three matching approaches are implemented and evaluated using
Precision@3.

## 2. Dataset

The original Day 7 dataset was extended with five fictional resumes
describing similar professional skills using alternative terminology.

| Dataset Information | Count |
|---------------------|------:|
| Original Resumes | 15 |
| Additional Resumes | 5 |
| Total Resumes | 20 |
| Job Descriptions | 5 |
| Relevant Resumes per Job | 4 |

All resumes contain fictional information and exclude personal
identifiers such as names, gender, age and college details.

## 3. Matching Approaches

### TF-IDF

Converts textual information into numerical vectors based on
word frequency and importance to measure keyword similarity.

### Sentence Embeddings

Uses the pretrained `all-MiniLM-L6-v2` model from Sentence
Transformers to generate 384-dimensional embeddings and measure
semantic similarity between resumes and job descriptions.

### Hybrid Scoring

Combines TF-IDF and sentence embedding similarity scores
using a weighted average.

**Formula:**

Hybrid Score = α × TF-IDF Score + (1 − α) × Embedding Score

| Alpha (α) | TF-IDF Weight | Embedding Weight |
|----------:|--------------:|-----------------:|
| 0.25 | 25% | 75% |
| 0.50 | 50% | 50% |
| 0.75 | 75% | 25% |

## 4. Model Evaluation

All matching approaches were evaluated using Precision@3
against manually assigned relevance labels.

**Precision@3 = Relevant resumes in the top 3 / 3**

### Performance Comparison

| Job Role | TF-IDF | Embedding | Hybrid 0.25 | Hybrid 0.50 | Hybrid 0.75 |
|----------|-------:|----------:|------------:|------------:|------------:|
| Data Analyst | 100% | 100% | 100% | 100% | 100% |
| Machine Learning Engineer | 100% | 100% | 100% | 100% | 100% |
| Backend Developer | 66.67% | 100% | 66.67% | 66.67% | 66.67% |
| Frontend Developer | 100% | 100% | 100% | 100% | 100% |
| QA Automation Engineer | 100% | 100% | 100% | 100% | 100% |
| **Mean Precision@3** | **93.33%** | **100%** | **93.33%** | **93.33%** | **93.33%** |

**Best Performing Method:** Sentence Embeddings  
**Mean Precision@3:** 100%  
**Improvement over TF-IDF:** 6.67 percentage points

## 5. Ranking Analysis

| Job Role | Resume ID | TF-IDF Rank | Embedding Rank | Hybrid Rank (0.50) |
|----------|-----------|------------:|---------------:|-------------------:|
| Data Analyst | R11 | 2 | 1 | 2 |
| Backend Developer | R08 | 4 | 3 | 4 |
| Frontend Developer | R19 | 4 | 3 | 4 |

- **Data Analyst:** R11 improved due to the contextual relevance
  of financial reporting, revenue analysis and sales trends.

- **Backend Developer:** R08 entered the top three because its
  server-side development experience aligned closely with the
  job responsibilities. R13 primarily described software testing.

- **Frontend Developer:** R19 improved because its description of
  responsive layouts and reusable browser components expressed
  relevant frontend development skills using different terminology.

[View Complete Notebook](day08_semantic_matcher.ipynb)

## 6. Limitations

- The evaluation contains only 20 fictional resumes and five jobs.
- Manually assigned relevance labels may introduce subjective bias.
- Precision@3 ignores ranking improvements beyond the first three positions.
- A single correct recommendation changes the overall mean by
  approximately 6.67 percentage points.
- A larger independent dataset is required to evaluate generalization
  and determine the most suitable hybrid weight.

## 7. Technology Stack

Python, Pandas, NumPy, Scikit-learn, Sentence Transformers,
PyTorch, FastAPI, Pydantic, Uvicorn and Pytest.

## 8. Installation & Execution

Run the following commands inside the project directory.

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The pretrained MiniLM model is downloaded automatically during
the first execution and cached locally.

### Start FastAPI

```bash
python -m uvicorn main:app --port 8000
```

**Swagger UI:** http://127.0.0.1:8000/docs

## 9. API Usage

**Endpoint:** `POST /match`

### Supported Methods

| Method | Description |
|--------|-------------|
| `tfidf` | Keyword-based matching |
| `embedding` | Semantic similarity matching |
| `hybrid` | Weighted combination of both methods |

### Sample Request

```json
{
  "job_id": "J03",
  "method": "hybrid",
  "alpha": 0.5
}
```

### Response Includes

- Job ID and job role
- Selected matching method
- Top three resume IDs
- Similarity scores
- Matched keywords

The embedding model is loaded once per server process and
reused across API requests using caching.

### Swagger UI

![Swagger UI](screenshots/swagger_ui.png)

## 10. Automated Testing

```bash
python -m pytest -v
```

Automated test cases cover:

- TF-IDF matching
- Sentence embedding matching
- Hybrid matching
- Top-three ranking validation
- Invalid matching methods
- Invalid job IDs
- Invalid hybrid weights
- Model loading and reuse

### Pytest Results

![Pytest Results](screenshots/pytest_results.png)

## 11. Conclusion

Sentence Embeddings achieved the highest mean Precision@3 of
100%, compared with 93.33% for TF-IDF and all three tested
hybrid configurations.

The results demonstrate the potential of semantic matching
to identify relevant resumes containing alternative terminology.
Further evaluation on larger datasets is required to establish
the reliability of these findings.

---

