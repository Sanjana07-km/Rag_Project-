
from sentence_transformers import CrossEncoder
from hybrid_retrieval import hybrid_search


# STEP 1: Load cross-encoder model

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


# STEP 2: Reranking function

def rerank_chunks(query, top_k=3, candidate_k=10):

    # Retrieve candidates using hybrid search
    candidates = hybrid_search(
        query,
        top_k=candidate_k
    )

    if not candidates:
        return []

    # STEP 3: Create query-document pairs
    pairs = [
        [query, chunk["content"]]
        for chunk in candidates
    ]

    # STEP 4: Calculate relevance scores
    scores = reranker.predict(pairs)

    # STEP 5: Attach reranking scores
    for chunk, score in zip(candidates, scores):
        chunk["rerank_score"] = float(score)

    # STEP 6: Sort by reranking score
    reranked_results = sorted(
        candidates,
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    return reranked_results[:top_k]


# STEP 7: Test reranking

if __name__ == "__main__":

    query = input("Ask your question: ")

    results = rerank_chunks(query)

    print("\nReranked Results:")

    for result in results:

        print("\nSource:", result["source"])
        print("Page:", result["page_number"])
        print("Rerank Score:", round(result["rerank_score"], 4))
        print("Content:", result["content"])
