
import sqlite3

from rank_bm25 import BM25Okapi


def bm25_search(query, top_k=3):

    # STEP 1: Connect to database
    connection = sqlite3.connect("rag_vectors.db")
    cursor = connection.cursor()

    # STEP 2: Retrieve actual document chunks
    cursor.execute("""
        SELECT id, content, source, page_number, chunk_index
        FROM documents
    """)

    rows = cursor.fetchall()
    connection.close()

    if not rows:
        return []

    # STEP 3: Tokenize documents
    tokenized_documents = [
        row[1].lower().split()
        for row in rows
    ]

    # STEP 4: Build BM25 index
    bm25 = BM25Okapi(tokenized_documents)

    # STEP 5: Tokenize query
    tokenized_query = query.lower().split()

    # STEP 6: Calculate BM25 scores
    scores = bm25.get_scores(tokenized_query)

    # STEP 7: Rank documents
    ranked_indices = scores.argsort()[::-1]

    results = []

    for index in ranked_indices[:top_k]:

        row = rows[index]

        results.append({
            "id": row[0],
            "content": row[1],
            "source": row[2],
            "page_number": row[3],
            "chunk_index": row[4],
            "score": float(scores[index])
        })

    return results


# STEP 8: Test BM25
if __name__ == "__main__":

    query = input("Ask your question: ")

    results = bm25_search(query)

    print("\nBM25 Search Results:")

    for result in results:

        print("\nSource:", result["source"])
        print("Page:", result["page_number"])
        print("BM25 Score:", round(result["score"], 4))
        print("Content:", result["content"])
