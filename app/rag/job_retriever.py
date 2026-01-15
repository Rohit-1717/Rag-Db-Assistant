import numpy as np
from app.db.mongodb import db
from langchain_huggingface import HuggingFaceEmbeddings

jobs_collection = db["jobs"]

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def retrieve_jobs(query: str, top_k: int = 5):
    query_vec = embeddings.embed_query(query)

    jobs = list(jobs_collection.find({"embedding": {"$exists": True}}))

    if not jobs:
        return []

    scored = []

    for job in jobs:
        score = cosine_similarity(query_vec, job["embedding"])
        scored.append((score, job))

    scored.sort(key=lambda x: x[0], reverse=True)

    return [job for _, job in scored[:top_k]]
