"""
preprocessing.py
----------------
Text preprocessing module for Resume Screening System.

Functions:
- clean_text()
- preprocess_resume()
- preprocess_job_description()

Author: Your Name
Project: Resume / Candidate Screening System (Future Interns 2026)
"""

import re
import spacy

# Load spaCy English model
# Run this once in terminal if not installed:
# python -m spacy download en_core_web_sm
nlp = spacy.load("en_core_web_sm")


def clean_text(text: str) -> str:
    """
    Basic text cleaning:
    - Lowercasing
    - Removing numbers
    - Removing special characters
    - Removing extra spaces
    """

    if not isinstance(text, str):
        return ""

    # Convert to lowercase
    text = text.lower()

    # Remove numbers
    text = re.sub(r'\d+', '', text)

    # Remove special characters
    text = re.sub(r'[^a-z\s]', '', text)

    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()

    return text


def lemmatize_text(text: str) -> str:
    """
    Lemmatize text using spaCy.
    Removes stopwords and punctuation.
    """

    doc = nlp(text)

    tokens = [
        token.lemma_
        for token in doc
        if not token.is_stop
        and not token.is_punct
        and len(token) > 2
    ]

    return " ".join(tokens)


def preprocess_resume(text: str) -> str:
    """
    Complete preprocessing pipeline for resume text.
    """

    cleaned = clean_text(text)
    lemmatized = lemmatize_text(cleaned)

    return lemmatized


def preprocess_job_description(text: str) -> str:
    """
    Complete preprocessing pipeline for job description text.
    """

    cleaned = clean_text(text)
    lemmatized = lemmatize_text(cleaned)

    return lemmatized


# Optional: test block
if __name__ == "__main__":
    sample_text = """
    Experienced Python Developer with 3 years of experience in
    Machine Learning, SQL, and Data Analysis.
    """

    processed = preprocess_resume(sample_text)
    print("Processed Text:\n", processed)