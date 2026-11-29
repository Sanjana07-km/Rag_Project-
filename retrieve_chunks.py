
import sqlite3
import json

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# STEP 1: Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# STEP 2: Create retrieval function
def retrieve_chunks(query, top_k=3):

    # Generate query embedding
    query_embedding = model.encode([query])

    # Connect to database
    connection = sqlite3.connect("rag_vectors.db")
    cursor = connection.cursor()

    # Retrieve chunks and metadata
    cursor.execute("""
        SELECT id, content, embedding, source,
               page_number, chunk_index
        FROM documents
    """)

    rows = cursor.fetchall()
    connection.close()

    if not rows:
        return []

    results = []

    # Calculate similarity
    for row in rows:

        chunk_id, content, embedding_json, source, page, index = row

        document_embedding = json.loads(embedding_json)

        score = cosine_similarity(
            query_embedding,
            [document_embedding]
        )[0][0]

        results.append({
            "id": chunk_id,
            "content": content,
            "source": source,
            "page_number": page,
            "chunk_index": index,
            "score": float(score)
        })

    # Sort by similarity
    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:top_k]


# STEP 3: Test retrieval
if __name__ == "__main__":

    query = input("Ask your question: ")

    results = retrieve_chunks(query)

    print("\nRetrieved chunks:")

    for result in results:

        print("\nSource:", result["source"])
        print("Page:", result["page_number"])
        print("Chunk index:", result["chunk_index"])
        print("Similarity:", round(result["score"], 4))
        print("Content:", result["content"])
