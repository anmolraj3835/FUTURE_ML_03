import os
from src.preprocessing import preprocess_resume
from src.skill_extraction import extract_skills
from src.similarity import compute_similarity
from src.ranking import rank_candidates
from src.file_loader import load_resumes_from_folder


def get_valid_folder_path():
    """
    Keeps asking user until a valid folder path is entered.
    """

    while True:
        folder_path = input("\nEnter full path of resume folder: ").strip()

        # Remove quotes if user copies path with quotes
        folder_path = folder_path.replace('"', '')

        if os.path.exists(folder_path) and os.path.isdir(folder_path):
            return folder_path
        else:
            print("Invalid path. Please try again.")


def main():

    # Ask user for folder path
    resume_folder_path = get_valid_folder_path()

    print("\nLoading resumes...\n")

    candidates = load_resumes_from_folder(resume_folder_path)

    if not candidates:
        print("No valid PDF or CSV resumes found in folder.")
        return

    print(f"Loaded {len(candidates)} resumes.\n")

    # Job Description
    job_description = """
    Looking for Python developer with machine learning,
    SQL and communication skills.
    """

    job_skills = extract_skills(job_description)

    # Ranking
    results = rank_candidates(
        job_text=job_description,
        job_skills=job_skills,
        candidates=candidates,
        similarity_function=compute_similarity,
        preprocess_function=preprocess_resume,
        skill_extraction_function=extract_skills
    )

    # Display Results
    print("\nCandidate Ranking Results:\n")

    for idx, candidate in enumerate(results, start=1):
        print(f"Rank #{idx}")
        print("Name:", candidate["name"])
        print("Final Match Score:", round(candidate["final_score"] * 100, 2), "%")
        print("Matched Skills:", candidate["matched_skills"])
        print("Missing Skills:", candidate["missing_skills"])
        print("-" * 50)


if __name__ == "__main__":
    main()