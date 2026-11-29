
from cross_entropy import rerank_chunks


def search_knowledge_base(query: str) -> str:
    """
    Search the local PDF knowledge base.
    Use this tool to retrieve relevant information
    for questions about uploaded documents.
    """

    results = rerank_chunks(
        query,
        top_k=3,
        candidate_k=10
    )

    if not results:
        return "No relevant information found."

    output = []

    for result in results:
        output.append(
            f"""
Source: {result['source']}
Page: {result['page_number']}
Content: {result['content']}
"""
        )

    return "\n".join(output)


if __name__ == "__main__":

    question = input("Ask your knowledge base: ")

    result = search_knowledge_base(question)

    print("\nRetrieved Information:")
    print(result)
