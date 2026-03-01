"""
skill_extraction.py
-------------------
Intelligent Skill Extraction Module
Uses spaCy PhraseMatcher for accurate multi-word skill detection.

Author: Your Name
Project: Resume / Candidate Screening System (Future Interns 2026)
"""

import spacy
from spacy.matcher import PhraseMatcher

# Load spaCy model
nlp = spacy.load("en_core_web_sm")


# ----------------------------
# SKILL DATABASE
# ----------------------------
# You can expand this list anytime
SKILL_DB = [
    # Programming
    "python", "java", "c++", "sql", "javascript", "html", "css",

    # Data & ML
    "machine learning", "deep learning", "data analysis",
    "data science", "nlp", "natural language processing",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",

    # Tools
    "excel", "power bi", "tableau", "git", "docker",

    # Soft Skills
    "communication", "leadership", "teamwork", "problem solving"
]


def create_skill_matcher(skill_list):
    """
    Creates a spaCy PhraseMatcher using provided skill list.
    """
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

    patterns = [nlp.make_doc(skill) for skill in skill_list]
    matcher.add("SKILLS", patterns)

    return matcher


def extract_skills(text: str):
    """
    Extracts skills from given text using PhraseMatcher.
    Returns unique matched skills.
    """

    if not isinstance(text, str):
        return []

    doc = nlp(text)
    matcher = create_skill_matcher(SKILL_DB)

    matches = matcher(doc)

    found_skills = set()

    for match_id, start, end in matches:
        span = doc[start:end]
        found_skills.add(span.text.lower())

    return sorted(list(found_skills))


def extract_skills_with_frequency(text: str):
    """
    Extracts skills and counts frequency of each skill.
    Useful for weighted scoring.
    """

    doc = nlp(text)
    matcher = create_skill_matcher(SKILL_DB)

    matches = matcher(doc)

    skill_count = {}

    for match_id, start, end in matches:
        skill = doc[start:end].text.lower()
        skill_count[skill] = skill_count.get(skill, 0) + 1

    return skill_count


# Optional test block
if __name__ == "__main__":
    sample_resume = """
    I have strong experience in Python, Machine Learning,
    and Data Analysis. I also worked with SQL and Excel.
    """

    skills = extract_skills(sample_resume)
    print("Extracted Skills:", skills)

    skill_freq = extract_skills_with_frequency(sample_resume)
    print("Skill Frequency:", skill_freq)