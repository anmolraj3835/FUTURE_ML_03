"""
similarity.py
-------------
TF-IDF + Cosine Similarity Module
Used to compute similarity between Resume and Job Description.

Author: Your Name
Project: Resume / Candidate Screening System (Future Interns 2026)
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List


def compute_similarity(job_text: str, resume_text: str) -> float:
    """
    Computes cosine similarity between job description and a single resume.

    Returns:
        similarity score between 0 and 1
    """

    if not job_text or not resume_text:
        return 0.0

    documents = [job_text, resume_text]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_score = cosine_similarity(
        tfidf_matrix[0:1],  # Job description vector
        tfidf_matrix[1:2]   # Resume vector
    )[0][0]

    return round(float(similarity_score), 4)


def batch_similarity(job_text: str, resume_list: List[str]) -> List[float]:
    """
    Computes similarity scores between job description
    and multiple resumes.

    Returns:
        List of similarity scores
    """

    if not resume_list:
        return []

    documents = [job_text] + resume_list

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    job_vector = tfidf_matrix[0:1]
    resume_vectors = tfidf_matrix[1:]

    scores = cosine_similarity(job_vector, resume_vectors)[0]

    return [round(float(score), 4) for score in scores]


def similarity_percentage(score: float) -> float:
    """
    Converts similarity score (0-1) into percentage.
    """
    return round(score * 100, 2)


# Optional test block
if __name__ == "__main__":
    job = "Looking for Python developer with machine learning and SQL experience."

    resume = "Experienced Python engineer skilled in machine learning and data analysis."

    score = compute_similarity(job, resume)
    print("Similarity Score:", score)
    print("Match Percentage:", similarity_percentage(score), "%")