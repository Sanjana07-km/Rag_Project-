
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain.agents import create_agent

from rag_tool import search_knowledge_base


# STEP 1: Define RAG as an agent tool

@tool
def rag_search(query: str) -> str:
    """
    Search the local PDF knowledge base
    to retrieve relevant document information.
    """
    return search_knowledge_base(query)


# STEP 2: Initialize Ollama model

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

# STEP 3: Create the agent

agent = create_agent(
    model=llm,
    tools=[rag_search],
    system_prompt="""
    You are an intelligent document research assistant.

    Use the rag_search tool whenever the user asks
    questions about information in the local documents.

    Answer using the retrieved information.
    Do not invent facts.
    Mention document sources when available.
    """
)


# STEP 4: Run the agent

if __name__ == "__main__":

    print("Agentic RAG Assistant Started!")
    print("Type exit to stop.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        result = agent.invoke({
            "messages": [
                {"role": "user", "content": question}
            ]
        })

        print("\nAssistant:")
        print(result["messages"][-1].content)

        print("\n" + "-" * 50)
