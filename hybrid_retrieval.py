
from retrieve_chunks import retrieve_chunks
from bm25_search import bm25_search


def hybrid_search(query, top_k=3, candidate_k=5):

    # STEP 1: Get vector search results
    vector_results = retrieve_chunks(
        query,
        top_k=candidate_k
    )

    # STEP 2: Get BM25 results
    bm25_results = bm25_search(
        query,
        top_k=candidate_k
    )

    # STEP 3: Initialize RRF scores
    rrf_scores = {}
    chunk_data = {}

    k = 60

    # STEP 4: Add vector ranking scores
    for rank, result in enumerate(vector_results, start=1):

        chunk_id = result["id"]

        rrf_scores[chunk_id] = (
            rrf_scores.get(chunk_id, 0) + 1 / (k + rank)
        )

        chunk_data[chunk_id] = result

    # STEP 5: Add BM25 ranking scores
    for rank, result in enumerate(bm25_results, start=1):

        chunk_id = result["id"]

        rrf_scores[chunk_id] = (
            rrf_scores.get(chunk_id, 0) + 1 / (k + rank)
        )

        chunk_data[chunk_id] = result

    # STEP 6: Sort using combined scores
    ranked_ids = sorted(
        rrf_scores,
        key=rrf_scores.get,
        reverse=True
    )

    # STEP 7: Return final hybrid results
    final_results = []

    for chunk_id in ranked_ids[:top_k]:

        result = chunk_data[chunk_id].copy()

        result["rrf_score"] = rrf_scores[chunk_id]

        final_results.append(result)

    return final_results


# STEP 8: Test hybrid retrieval
if __name__ == "__main__":

    query = input("Ask your question: ")

    results = hybrid_search(query)

    print("\nHybrid Search Results:")

    for result in results:

        print("\nSource:", result["source"])
        print("Page:", result["page_number"])
        print("Vector/BM25 fused score:", round(result["rrf_score"], 5))
        print("Content:", result["content"])
