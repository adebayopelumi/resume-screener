"""Semantic similarity between resumes and a job description.

The embedding model reads at most 256 tokens per input and silently drops the
rest, so a whole resume can't be embedded in one go. Each document is split
into overlapping chunks and every chunk is embedded. A resume's score is how
well it *covers* the job description: for each JD chunk, take the most similar
resume chunk, then average those best matches.
"""
from sentence_transformers import SentenceTransformer
import numpy as np

MODEL_NAME = "all-MiniLM-L6-v2"
CHUNK_TOKENS = 128   # the model was trained on inputs of this length
CHUNK_OVERLAP = 32   # so a sentence cut at a chunk edge still appears whole once

_model = None


def get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def chunk_text(text: str) -> list[str]:
    """Split text into overlapping windows of at most CHUNK_TOKENS tokens."""
    text = text.strip()
    if not text:
        return []
    enc = get_model().tokenizer(
        text, add_special_tokens=False, return_offsets_mapping=True, verbose=False
    )
    spans = enc["offset_mapping"]
    if len(spans) <= CHUNK_TOKENS:
        return [text]

    step = CHUNK_TOKENS - CHUNK_OVERLAP
    chunks = []
    for start in range(0, len(spans), step):
        window = spans[start:start + CHUNK_TOKENS]
        chunks.append(text[window[0][0]:window[-1][1]])
        if start + CHUNK_TOKENS >= len(spans):
            break
    return chunks


def embed_documents(texts: list[str]) -> list[np.ndarray]:
    """Return one (n_chunks, dim) array of unit-length vectors per text.

    All chunks of all texts are encoded in a single batched call.
    """
    chunks_per_doc = [chunk_text(t) for t in texts]
    flat = [c for chunks in chunks_per_doc for c in chunks]
    if not flat:
        return [np.empty((0, 0)) for _ in texts]

    vectors = get_model().encode(
        flat, batch_size=64, normalize_embeddings=True, convert_to_numpy=True
    )
    out, i = [], 0
    for chunks in chunks_per_doc:
        out.append(vectors[i:i + len(chunks)])
        i += len(chunks)
    return out


def coverage_similarity(resume_vecs: np.ndarray, jd_vecs: np.ndarray) -> float:
    """Mean over JD chunks of the best cosine similarity to any resume chunk (0-1)."""
    if len(resume_vecs) == 0 or len(jd_vecs) == 0:
        return 0.0
    sims = jd_vecs @ resume_vecs.T  # cosine similarity, as vectors are unit length
    return float(np.clip(sims.max(axis=1).mean(), 0.0, 1.0))


def similarity_scores(resume_texts: list[str], jd_text: str) -> list[float]:
    """Similarity (0-1) of each resume to the job description, in input order."""
    *resume_vecs, jd_vecs = embed_documents(list(resume_texts) + [jd_text])
    return [coverage_similarity(v, jd_vecs) for v in resume_vecs]


def compute_similarity(resume_text: str, jd_text: str) -> float:
    return similarity_scores([resume_text], jd_text)[0]
