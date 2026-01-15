from app.db.mongodb import db
from langchain_huggingface import HuggingFaceEmbeddings

jobs_collection = db["jobs"]

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def embed_jobs():
    jobs = list(jobs_collection.find({"embedding": {"$exists": False}}))

    print(f"🔍 Found {len(jobs)} jobs to embed")

    for job in jobs:
        content = f"""
        Job Title: {job.get('title', '')}
        Company: {job.get('company', '')}
        Location: {job.get('location', '')}
        Skill: {job.get('skill', '')}
        Description: {job.get('summary', '')}
        """

        vector = embeddings.embed_query(content)

        jobs_collection.update_one(
            {"_id": job["_id"]},
            {"$set": {
                "content": content.strip(),
                "embedding": vector
            }}
        )

    print("✅ Job embeddings completed")

if __name__ == "__main__":
    embed_jobs()
