# 📄 Resume / Candidate Screening System
### Machine Learning Task 3 (2026)
### By Future Interns

---

## 🔍 Project Overview

Hiring teams receive hundreds of resumes for a single job role.
Manually screening resumes is slow and inconsistent.

This project builds an ML-based Resume Screening System that:

- Extracts skills from resumes
- Matches resumes with job descriptions
- Calculates similarity using TF-IDF
- Identifies missing skills
- Ranks candidates based on job fit

---

## 🎯 Features

✔ Resume text preprocessing (NLP)  
✔ Skill extraction using spaCy PhraseMatcher  
✔ TF-IDF vectorization  
✔ Cosine similarity scoring  
✔ Weighted ranking logic  
✔ Skill gap analysis  
✔ Supports PDF and CSV resumes  

---

## 🛠 Technologies Used

- Python
- spaCy
- Scikit-learn
- Pandas
- pdfplumber

---

## 📂 Project Structure
resume-screening-ml/
│
├── src/
│ ├── preprocessing.py
│ ├── skill_extraction.py
│ ├── similarity.py
│ ├── ranking.py
│ ├── file_loader.py
│
├── app.py
├── requirements.txt
├── README.md


---

## 🚀 How To Run

### 1️⃣ Create Virtual Environment


python -m venv venv
venv\Scripts\activate


### 2️⃣ Install Dependencies


pip install -r requirements.txt


### 3️⃣ Download spaCy Model


python -m spacy download en_core_web_sm


### 4️⃣ Run Application