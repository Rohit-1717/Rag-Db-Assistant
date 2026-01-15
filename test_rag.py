from app.rag.retriever import retrieve_workers
from app.rag.chain import generate_answer

query = "Electrician in Delhi with good experience"

workers = retrieve_workers(query)
answer = generate_answer(query, workers)

print(answer)
