from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
query = input("Ask your question: ")
query_embedding = model.encode(query)
print("Query:",query)
print("Embedding dimensions:",len(query_embedding))
print("First 5 values:", query_embedding[:5])