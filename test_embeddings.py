from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

text = "Electrician with 5 years experience in Delhi"
embedding = model.encode(text)

print("Embedding length:", len(embedding))
print("First 5 values:", embedding[:5])
