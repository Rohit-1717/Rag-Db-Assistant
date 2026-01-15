from app.rag.retriever import retrieve_workers
results = retrieve_workers(
    "Electrician in Delhi with experience",
    top_k=2
)

for r in results:
    print(r["name"],"-",r["content"])