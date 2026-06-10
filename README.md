# Resume AI Screening Dashboard (Streamlit + FAISS)

This project is a simple resume screening dashboard that:
- extracts text from uploaded PDF resumes
- uses **Sentence Transformers** embeddings
- builds a **FAISS** vector index for semantic retrieval
- computes an ATS-style match score using job-derived critical skills
- (placeholder) displays an LLM evaluation hook for later integration with Watsonx.ai

## Features
- Upload multiple resume PDFs
- Paste a job description
- Ranks candidates using FAISS semantic similarity
- Shows matched/missing skills and a match percentage score

## Setup

### 1) Install dependencies
```bash
pip install -r requirements.txt
```

> Note: `requirements.txt` pins `huggingface_hub<0.24` to avoid an incompatibility with `sentence-transformers`.

### 2) Run the app
```bash
streamlit run app.py
```

Then open the local URL shown in the terminal.

## Project Structure
- `app.py` - Streamlit UI and screening flow
- `utils.py` - embeddings, FAISS index helpers, scoring logic
- `resume_loader.py` - (present but not required by the current UI)

## Configuration / Customization
### Skill scoring
The ATS-style scoring lives in:
- `app.py` -> `skill_gap()`
- `utils.py` -> `calculate_match_score()`

To tailor results, edit the `skills_pool` list in `skill_gap()`.

### LLM evaluation
In `app.py`, replace `evaluate_candidate()` with your Watsonx.ai call.

## Notes
- FAISS ranking is semantic similarity.
- The displayed match score is skill extraction quality based on keywords.

## License
MIT

