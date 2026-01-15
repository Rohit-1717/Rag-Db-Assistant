import json
from app.rag.llm import get_llm
from app.admin.db_schema import DB_SCHEMA

llm = get_llm()

def generate_mongo_query(user_query: str):
    prompt = f"""
You are an expert MongoDB query generator.

CRITICAL RULES:
- ALL string filters must use case-insensitive regex.
- Example: {{ "skill": {{ "$regex": "plumber", "$options": "i" }} }}
- Never use exact string match.
- Always assume user input may have different casing.

Database Schema:
{DB_SCHEMA}

User Question:
{user_query}

Return ONLY valid JSON in this format:
{{
  "collection": "workers" | "jobs",
  "operation": "find" | "count" | "aggregate",
  "filter": {{}},
  "projection": {{}},
  "limit": number
}}
"""
    response = llm.invoke(prompt)
    text = response.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)
