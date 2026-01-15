from app.rag.llm import get_llm

llm = get_llm()


def generate_job_answer(query: str, jobs: list, chat_history: list):
    if not jobs:
        return "Is query ke liye abhi koi relevant job nahi mili. Thoda different keywords try karo jaise location ya skill."

    # -------- Build Job Context (FULL DETAILS) --------
    context_blocks = []

    for j in jobs:
        block = f"""
Job Title: {j.get('title', 'N/A')}
Company: {j.get('company', 'N/A')}
Location: {j.get('location', 'N/A')}
Skill: {j.get('skill', 'N/A')}
Summary: {j.get('summary', 'N/A')}
Source: {j.get('source', 'N/A')}
Scraped At: {j.get('scraped_at', 'N/A')}
"""
        context_blocks.append(block)

    context = "\n".join(context_blocks)

    # -------- Build Chat History --------
    history_text = ""
    for msg in chat_history:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        history_text += f"{role}: {content}\n"

    # -------- Prompt (Language + Details Control) --------
    prompt = f"""
You are an AI Job Assistant for blue-collar workers in India.

VERY IMPORTANT RULES:
1. Always reply in the SAME language as the user's question.
   - If user uses Hinglish → reply in Hinglish
   - If user uses Hindi → reply in Hindi
   - If user uses English → reply in English
2. Be simple, friendly, and practical.
3. Do NOT hallucinate. Use ONLY the job data provided.
4. Always include:
   - Company name
   - Location
   - Job title
   - Summary
   - Source
   - Scraped date

Conversation so far:
{history_text}

Available Job Data:
{context}

User Question:
{query}

Now answer clearly in user's language with full details.
"""

    response = llm.invoke(prompt)
    return response.content
