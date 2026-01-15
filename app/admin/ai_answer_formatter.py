from app.rag.llm import get_llm

llm = get_llm()

def format_answer(user_query: str, db_result):
    prompt = f"""
You are a professional database assistant.

User Question:
{user_query}

Database Result:
{db_result}

Answer clearly, completely, and in human-friendly format.
If list, show each item clearly.
If count, explain what it means.
"""

    response = llm.invoke(prompt)
    return response.content
