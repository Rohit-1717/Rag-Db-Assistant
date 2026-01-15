from app.db.mongodb import workers_collection
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

workers_collection.delete_many({})  # Reset collection

workers = [
    {
        "name": "Ramesh Kumar",
        "skill": "Electrician",
        "experience_years": 6,
        "location": "Delhi",
        "daily_wage": 900,
        "availability": "Full-time",
        "languages": ["Hindi", "English"],
    },
    {
        "name": "Suresh Yadav",
        "skill": "Plumber",
        "experience_years": 4,
        "location": "Mumbai",
        "daily_wage": 800,
        "availability": "Part-time",
        "languages": ["Hindi"],
    },
    {
        "name": "Amit Verma",
        "skill": "Carpenter",
        "experience_years": 8,
        "location": "Bangalore",
        "daily_wage": 1100,
        "availability": "Full-time",
        "languages": ["Hindi", "English", "Kannada"],
    },
    {
        "name": "Raju Singh",
        "skill": "Welder",
        "experience_years": 5,
        "location": "Pune",
        "daily_wage": 950,
        "availability": "Full-time",
        "languages": ["Hindi", "Marathi"],
    },
]

for w in workers:
    content = (
        f"Name: {w['name']}. "
        f"Skill: {w['skill']}. "
        f"Experience: {w['experience_years']} years. "
        f"Location: {w['location']}. "
        f"Daily Wage: {w['daily_wage']} INR. "
        f"Availability: {w['availability']}. "
        f"Languages: {', '.join(w['languages'])}."
    )

    w["content"] = content
    w["embedding"] = embeddings.embed_query(content)

workers_collection.insert_many(workers)

print("✅ Workers seeded with embeddings")
