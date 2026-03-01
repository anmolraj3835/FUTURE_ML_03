"""
file_loader.py
--------------
Handles loading resumes from PDF and CSV files.
"""

import os
import pdfplumber
import pandas as pd


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts text from a single PDF file.
    """

    text = ""

    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")

    return text


def load_resumes_from_folder(folder_path: str):
    """
    Loads all resumes from folder.
    Supports:
    - PDF files
    - CSV files

    Returns:
        List of candidate dictionaries:
        [
            {"name": "filename", "resume_text": "..."}
        ]
    """

    candidates = []

    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        # -----------------------
        # PDF FILE
        # -----------------------
        if file.lower().endswith(".pdf"):

            text = extract_text_from_pdf(file_path)

            candidates.append({
                "name": file.replace(".pdf", ""),
                "resume_text": text
            })

        # -----------------------
        # CSV FILE
        # -----------------------
        elif file.lower().endswith(".csv"):

            try:
                df = pd.read_csv(file_path)

                # Assumes CSV has column named 'Resume' or similar
                for index, row in df.iterrows():
                    resume_text = str(row.iloc[0])  # first column
                    candidates.append({
                        "name": f"{file}_row_{index}",
                        "resume_text": resume_text
                    })

            except Exception as e:
                print(f"Error reading CSV {file}: {e}")

    return candidates