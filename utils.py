import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def encode_text(text):
    return embedding_model.encode([text]).astype("float32")


def build_index(resumes):
    embeddings = embedding_model.encode(resumes).astype("float32")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return index, embeddings

def calculate_match_score(matched, missing):
    """ATS-style scoring with weighted penalty.

    matched: list[str]
    missing: list[str]
    """
    if not matched and not missing:
        return 0

    base_score = len(matched) / (len(matched) + len(missing))

    # Weighted penalty to avoid inflated scores when many skills are missing.
    penalty = len(missing) * 0.08  # 0.08 per missing skill

    score = (base_score * 100) - (penalty * 100)
    return round(max(0, score), 2)

