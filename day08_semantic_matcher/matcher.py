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

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_model():

    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )

    return model

@lru_cache(maxsize=1)
def get_embedding_scores():

    model = load_model()

    # Combine all resumes and job descriptions

    documents = resume_texts + job_texts

    # Generate sentence embeddings

    embeddings = model.encode(
        documents,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    # Separate resume and job embeddings

    resume_embeddings = embeddings[:len(resume_texts)]

    job_embeddings = embeddings[len(resume_texts):]

    # Calculate cosine similarity

    embedding_scores = cosine_similarity(
        job_embeddings,
        resume_embeddings
    )

    return embedding_scores


def get_hybrid_scores(alpha=0.5):

    if not 0 <= alpha <= 1:
        raise ValueError(
            "Alpha must be between 0 and 1"
        )

    embedding_scores = get_embedding_scores()

    hybrid_scores = (
        alpha * tfidf_scores
        + (1 - alpha) * embedding_scores
    )

    return hybrid_scores


def get_scores(method="tfidf", alpha= 0.5):
    
    if method =="tfidf":
        return tfidf_scores
    
    elif method == "embedding":
        return get_embedding_scores()
    
    elif method == "hybrid":
        return get_hybrid_scores(alpha)
    else:
        raise ValueError("Invalid matching method")
    
    
def get_matched_keywords(job_id, resume_id):

    row = job_ids.index(job_id)

    col = resume_ids.index(resume_id)

    feature_names = vectorizer.get_feature_names_out()

    common_terms = job_vectors[row:row+1].multiply(
        resume_vectors[col:col+1]
    ).tocoo()

    keywords = []

    for index, weight in zip(
        common_terms.col,
        common_terms.data
    ):

        if weight > 0:

            keywords.append(
                (str(feature_names[index]), weight)
            )

    keywords.sort(
        key=lambda item: (-item[1], item[0])
    )

    return [
        word for word, weight in keywords[:5]
    ]    