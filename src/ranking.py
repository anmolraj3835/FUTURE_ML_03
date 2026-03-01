"""
ranking.py
----------
Final Candidate Ranking Logic

Combines:
- TF-IDF similarity score
- Skill match score
- Optional weighting logic

Author: Your Name
Project: Resume / Candidate Screening System (Future Interns 2026)
"""

from typing import List, Dict


def compute_skill_match_score(job_skills: List[str], resume_skills: List[str]) -> float:
    """
    Computes skill match ratio.
    Returns score between 0 and 1.
    """

    if not job_skills:
        return 0.0

    matched = set(job_skills).intersection(set(resume_skills))
    score = len(matched) / len(set(job_skills))

    return round(score, 4)


def compute_final_score(similarity_score: float,
                        skill_score: float,
                        similarity_weight: float = 0.6,
                        skill_weight: float = 0.4) -> float:
    """
    Combines similarity score and skill match score.
    Default weights:
        Similarity → 60%
        Skills → 40%
    """

    final_score = (similarity_score * similarity_weight) + \
                  (skill_score * skill_weight)

    return round(final_score, 4)


def rank_candidates(job_text: str,
                    job_skills: List[str],
                    candidates: List[Dict],
                    similarity_function,
                    preprocess_function,
                    skill_extraction_function):
    """
    Main ranking pipeline.

    candidates format:
    [
        {"name": "John", "resume_text": "..."},
        {"name": "Alice", "resume_text": "..."}
    ]
    """

    ranked_results = []

    clean_job = preprocess_function(job_text)

    for candidate in candidates:

        name = candidate["name"]
        resume_text = candidate["resume_text"]

        # Preprocess
        clean_resume = preprocess_function(resume_text)

        # Similarity
        similarity_score = similarity_function(clean_job, clean_resume)

        # Skill Extraction
        resume_skills = skill_extraction_function(resume_text)

        # Skill Match Score
        skill_score = compute_skill_match_score(job_skills, resume_skills)

        # Final Score
        final_score = compute_final_score(similarity_score, skill_score)

        missing_skills = list(set(job_skills) - set(resume_skills))

        ranked_results.append({
            "name": name,
            "similarity_score": similarity_score,
            "skill_match_score": skill_score,
            "final_score": final_score,
            "matched_skills": list(set(job_skills).intersection(set(resume_skills))),
            "missing_skills": missing_skills
        })

    # Sort by final_score (descending)
    ranked_results.sort(key=lambda x: x["final_score"], reverse=True)

    return ranked_results