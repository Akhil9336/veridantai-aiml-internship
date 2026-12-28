import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from resume_data import RESUMES, JOBS

def clean_text(text):

    text = text.lower()

    text = re.sub(r"[^a-z0-9+#\s]", " ", text)

    text = re.sub(r"\s+", " ", text).strip()

    return text

# Store resume IDs
resume_ids = list(RESUMES.keys())

# Clean all resumes
cleaned_resumes = [
    clean_text(text)
    for text in RESUMES.values()
]

# Initialize TF-IDF
vectorizer = TfidfVectorizer(
    stop_words="english",
    token_pattern=r"(?u)\b\w[\w+#]*"
)
# Create resume vectors
resume_vectors = vectorizer.fit_transform(
    cleaned_resumes
)

def get_matched_keywords(job_vector, resume_vector):

    feature_names = vectorizer.get_feature_names_out()

    common_terms = job_vector.multiply(resume_vector)

    common_terms = common_terms.tocoo()

    keywords = []

    for index, weight in zip(
        common_terms.col,
        common_terms.data
    ):

        if weight > 0:
            keywords.append(
                (feature_names[index], weight)
            )

    keywords.sort(
        key=lambda item: item[1],
        reverse=True
    )

    return [word for word, weight in keywords[:5]]

def rank_resumes(job_id):

    # Retrieve job description
    job_text = JOBS[job_id]["description"]

    # Clean job description
    cleaned_job = clean_text(job_text)

    # Transform using existing vocabulary
    job_vector = vectorizer.transform([cleaned_job])

    # Calculate similarity scores
    scores = cosine_similarity(
        job_vector,
        resume_vectors
    ).flatten()

    # Sort resume indices using similarity scores
    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: (-scores[i], resume_ids[i])
    )

    results = []

    for i in ranked_indices:

        keywords = get_matched_keywords(
            job_vector,
            resume_vectors[i]
        )

        results.append({
            "resume_id": resume_ids[i],
            "score": round(float(scores[i]), 4),
            "matched_keywords": keywords
        })

    return results