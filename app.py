import re

import streamlit as st
from PyPDF2 import PdfReader

from utils import build_index, calculate_match_score, encode_text


# --- LLM FUNCTION (paste your watsonx function here) ---
def evaluate_candidate(resume_text, job_text):
    return "Evaluation for candidate based on job match"


# --- PDF reader ---
def extract_text(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


def _normalize(s: str) -> str:
    return re.sub(r"[^a-z0-9\+\-\s]", " ", (s or "").lower()).strip()


def skill_gap(resume_text: str, job_description_text: str):
    """Return (matched_skills, missing_skills) based on per-resume keyword extraction.

    Critical skills are derived from the job description; matching is then evaluated
    separately for the current resume.
    """
    resume_norm = _normalize(resume_text)
    job_norm = _normalize(job_description_text)

    skills_pool = [
        "python",
        "machine learning",
        "deep learning",
        "llm",
        "nlp",
        "aws",
        "docker",
        "fastapi",
        "vector databases",
        "ml",
        "agents",
        "kubernetes",
        "sql",
        "pytorch",
        "tensorflow",
    ]

    # Skills relevant to THIS job (critical set)
    critical = [skill for skill in skills_pool if _normalize(skill) in job_norm]
    if not critical:
        # If the job description doesn't contain any of our known skills,
        # fall back to the pool.
        critical = skills_pool

    matched = []
    missing = []
    for skill in critical:
        if _normalize(skill) and _normalize(skill) in resume_norm:
            matched.append(skill)
        else:
            missing.append(skill)

    return matched, missing





def main():
    st.title("🧠 AI Resume Screening System (FAISS + watsonx.ai)")

    uploaded_files = st.file_uploader(
        "Upload Resume PDFs",
        type=["pdf"],
        accept_multiple_files=True,
    )

    job_description = st.text_area("Paste Job Description")

    if st.button("Run Screening"):
        if not uploaded_files:
            st.warning("Upload resumes first")
            st.stop()

        resumes = []
        names = []

        for file in uploaded_files:
            resumes.append(extract_text(file))
            names.append(file.name)

        # FAISS index
        index, _ = build_index(resumes)

        job_vector = encode_text(job_description)
        distances, indices = index.search(job_vector, k=len(resumes))

        st.subheader("🏆 Ranked Candidates")
        st.write("Number of resumes uploaded:", len(resumes))
        st.write("FAISS returned indices shape:", indices.shape)

        for rank, idx in enumerate(indices[0]):
            st.markdown("---")
            st.write(f"### Rank {rank + 1}: {names[idx]}")

            resume_text = resumes[idx]

            # Skill gap + scoring
            matched, missing = skill_gap(resume_text, job_description)
            score = calculate_match_score(matched, missing)

            st.write("#### 📊 Match Score")
            st.progress(int(score))
            st.metric(label="Match Percentage", value=f"{score}%")

            st.write("#### ✅ Matched Skills")
            st.write(matched)

            st.write("#### ❌ Missing Skills")
            st.write(missing)

            st.write("#### 🧠 AI Evaluation")
            st.write(evaluate_candidate(resume_text, job_description))


if __name__ == "__main__":
    main()


