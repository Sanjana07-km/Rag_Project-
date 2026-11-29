
from langchain_huggingface import HuggingFaceEmbeddings

# STEP 1: Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# STEP 2: Convert text into embeddings
text1 = "How do I reset my password?"
text2 = "What is the process to change my password?"
text3 = "Machine learning uses data to train models."

vector1 = embeddings.embed_query(text1)
vector2 = embeddings.embed_query(text2)
vector3 = embeddings.embed_query(text3)

# STEP 3: Display vectors
print("Vector dimensions:", len(vector1))
print("First 10 values:", vector1[:10])

# STEP 4: Calculate similarity
from sklearn.metrics.pairwise import cosine_similarity

similarity_12 = cosine_similarity([vector1], [vector2])[0][0]
similarity_13 = cosine_similarity([vector1], [vector3])[0][0]

print("\nSimilarity between text 1 and 2:", similarity_12)
print("Similarity between text 1 and 3:", similarity_13)
