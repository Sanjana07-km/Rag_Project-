
import requests

from cross_entropy import rerank_chunks
from conversation_memory import ConversationMemory
from query_rewriter import rewrite_query


# Initialize conversation memory
memory = ConversationMemory()


def generate_answer(query):

    # STEP 1: Retrieve previous conversation history
    chat_history = memory.get_history()

    # STEP 2: Rewrite the question using conversation history
    search_query = rewrite_query(query, chat_history)

    print("\nRewritten Search Query:", search_query)

    # STEP 3: Retrieve and rerank relevant chunks
    results = rerank_chunks(
        search_query,
        top_k=3,
        candidate_k=10
    )

    if not results:
        return "No relevant information found.", []

    # STEP 4: Build context from retrieved documents
    context = "\n\n".join(
        result["content"] for result in results
    )

    # STEP 5: Construct the final prompt
    prompt = f"""
You are a helpful AI assistant.

Answer the user's question using the provided document context
and previous conversation history.

Rules:
1. Give accurate and relevant answers.
2. Use the document context as your primary source.
3. Use conversation history to understand follow-up questions.
4. Do not invent information.
5. If the answer is unavailable in the context,
   clearly state that.

Previous Conversation:
{chat_history}

Retrieved Document Context:
{context}

Current User Question:
{query}

Answer:
"""

    # STEP 6: Generate answer using Ollama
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

    answer = response.json()["response"].strip()

    # STEP 7: Collect source citations
    sources = []

    for result in results:

        source_info = {
            "source": result["source"],
            "page": result["page_number"],
            "content": result["content"]
        }

        if source_info not in sources:
            sources.append(source_info)

    # STEP 8: Store the original question and answer
    memory.add_message(query, answer)

    return answer, sources


# STEP 9: Run the interactive RAG chatbot
if __name__ == "__main__":

    print("=" * 60)
    print("CONTEXTUAL RAG CHATBOT")
    print("=" * 60)

    print("\nModel: Phi-3 Mini")
    print("Retrieval: Hybrid Search + Cross-Encoder")
    print("Memory: Conversation Memory")
    print("Query Rewriting: Enabled")

    print("\nType 'exit' to stop.")
    print("Type 'clear' to clear conversation memory.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            print("\nChatbot closed.")
            break

        if question.lower() == "clear":
            memory.clear()
            print("\nConversation memory cleared.\n")
            continue

        if not question:
            continue

        try:

            answer, sources = generate_answer(question)

            print("\nAssistant:")
            print(answer)

            print("\nSources:")

            if sources:
                for source in sources:
                    print(f"\nDocument: {source['source']}")
                    print(f"Page: {source['page']}")
                    print(
                        "Relevant Content:",
                        source["content"][:250],
                        "..."
                    )
            else:
                print("No sources found.")

        except requests.exceptions.RequestException as error:
            print("\nOllama connection error:", error)

        except Exception as error:
            print("\nError:", error)

        print("\n" + "-" * 60 + "\n")
