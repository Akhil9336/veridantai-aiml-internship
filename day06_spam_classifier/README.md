# Day 06 – SMS Spam Detector Using TF-IDF & FastAPI

## 1. Project Overview

An NLP-based machine learning application that classifies SMS messages
as Spam or Ham using TF-IDF vectorization and supervised learning.
The trained model is served through a FastAPI endpoint.

## 2. Dataset & Key Insights

**Dataset:** [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

| Observation | Result |
|------------|--------|
| Original dataset | 5,574 messages |
| Original class distribution | 86.60% Ham, 13.40% Spam |
| Duplicate records removed | 415 |
| Final dataset | 5,159 unique messages |
| Average message length | Spam: 137.45, Ham: 70.90 characters |

## 3. Methodology

- Data cleaning and duplicate removal
- TF-IDF vectorization using unigrams and bigrams
- Stratified train-test split (80:20)
- Five-fold stratified cross-validation
- Model selection based on mean F1 score
- Model serialization using Joblib

## 4. Model Performance

The models were evaluated on 1,032 unseen test messages.

| Model | Accuracy | Precision | Recall | F1 Score |
|-------|---------:|----------:|-------:|---------:|
| Naive Bayes | 98.26% | 98.25% | 87.50% | 92.56% |
| Logistic Regression | 98.16% | 91.60% | 93.75% | 92.66% |
| **Linear SVM** | **98.64%** | **95.24%** | **93.75%** | **94.49%** |

**Selected Model:** Linear SVM  
**Mean Cross-Validation F1 Score:** 93.87%

### Confusion Matrix

| Actual / Predicted | Ham | Spam |
|--------------------|----:|-----:|
| Ham | 898 | 6 |
| Spam | 8 | 120 |

### Why Accuracy Alone Is Misleading

Predicting every message as Ham would achieve 87.60% test accuracy
while detecting zero spam messages. Precision, recall and F1 score
provide a more meaningful evaluation of spam detection performance.

### Error Analysis

The model produced 14 incorrect predictions, including 6 false
positives and 8 false negatives. Ten misclassified messages were
selected to investigate ambiguous wording, promotional keywords
and conversational spam.

[View Complete Notebook](day06_spam_classifier.ipynb)

## 5. Technology Stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn,
Joblib, FastAPI, Pydantic, Uvicorn and Pytest.

## 6. Installation & Execution

Run the following commands inside the project directory.

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Run the Jupyter Notebook to generate `spam_model.joblib`
if the trained model is unavailable.

### Start FastAPI

```bash
python -m uvicorn main:app --reload
```

**Swagger UI:** http://127.0.0.1:8000/docs

## 7. API Usage

**Endpoint:** `POST /classify`

### Sample Request

```json
{
  "message": "Congratulations! You have won a FREE prize. Call now to claim your cash reward!"
}
```

### Sample Response

```json
{
  "prediction": "Spam"
}
```

### Swagger UI

![Swagger API](screenshots/swagger_ui.png)

## 8. Automated Testing

```bash
python -m pytest -v
```

Six automated tests cover API availability, spam and ham
classification, empty messages, missing inputs and whitespace validation.

**Test Results:** 6 Passed | 0 Failed

![Pytest Results](screenshots/pytest_results.png)

## 9. Conclusion

Linear SVM achieved the highest test F1 score of 94.49%
and an accuracy of 98.64%. The trained pipeline was integrated
with FastAPI and successfully validated through automated testing.

---

