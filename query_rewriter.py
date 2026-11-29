
import requests


def rewrite_query(query, chat_history):

    # If there is no previous conversation,
    # use the original question.
    if not chat_history.strip():
        return query

    prompt = f"""
You are a query rewriting assistant.

Your task is to rewrite the latest user question
as a standalone question using the conversation history.

Rules:
1. Resolve pronouns such as it, they, its and them.
2. Understand the previous conversation.
3. Preserve the original meaning.
4. Do not answer the question.
5. Return only the rewritten question.

Conversation History:
{chat_history}

Latest User Question:
{query}

Standalone Question:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    rewritten_query = response.json()["response"].strip()

    return rewritten_query


if __name__ == "__main__":

    history = """
    User: What is Artificial Intelligence?
    Assistant: AI is a field of computer science
    that performs tasks requiring human intelligence.
    """

    question = "What are its applications?"

    rewritten = rewrite_query(question, history)

    print("Original Question:", question)
    print("Rewritten Question:", rewritten)
