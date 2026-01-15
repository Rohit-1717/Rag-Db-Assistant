from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vec = embeddings.embed_query(
    "Plumber in Mumbai with 3 years experience"
)

print("Vector length:", len(vec))
