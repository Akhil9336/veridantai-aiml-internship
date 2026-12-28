# Import libraries and clean text

import re

from functools import lru_cache

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from resume_data import RESUMES, JOBS

def clean_text(text):

    text = text.lower()

    text = re.sub(r"[^a-z0-9+#\s]", " ", text)

    text = re.sub(r"\s+", " ", text).strip()

    return text

# Store IDs
resume_ids = sorted(RESUMES.keys())

job_ids = sorted(JOBS.keys())


# Prepare original text for embeddings
resume_texts = [
    " ".join(RESUMES[rid].split())
    for rid in resume_ids
]

job_texts = [
    " ".join(JOBS[jid]["description"].split())
    for jid in job_ids
]


# Prepare cleaned text for TF-IDF
cleaned_resumes = [
    clean_text(text)
    for text in resume_texts
]

cleaned_jobs = [
    clean_text(text)
    for text in job_texts
]

# Initialize TF-IDF vectorizer

vectorizer = TfidfVectorizer(
    stop_words="english",
    token_pattern=r"(?u)\b\w[\w+#]*"
)

# Learn vocabulary from resumes

resume_vectors = vectorizer.fit_transform(
    cleaned_resumes
)

# Transform job description

job_vectors = vectorizer.transform(
    cleaned_jobs
)

# Calculate cosine similarity

tfidf_scores = cosine_similarity(
    job_vectors,
    resume_vectors
)

def rank_resumes(job_id, score_matrix, top_k=3):

    row = job_ids.index(job_id)

    scores = score_matrix[row]

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: (-scores[i], resume_ids[i])
    )

    results = []

    for i in ranked_indices[:top_k]:

        results.append({
            "resume_id": resume_ids[i],
            "score": round(float(scores[i]), 4)
        })

    return results