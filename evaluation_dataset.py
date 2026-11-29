
from datasets import Dataset

questions = [
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "What is Deep Learning?",
    "What is Retrieval-Augmented Generation?"
]

answers = [
    "AI creates systems capable of tasks requiring human intelligence.",
    "Machine Learning learns patterns from data and makes predictions.",
    "Deep Learning uses neural networks with multiple layers.",
    "RAG combines information retrieval with text generation."
]

contexts = [
    ["AI is a field of computer science focused on creating systems that perform tasks requiring human intelligence."],
    ["Machine Learning develops models that learn patterns from data and make predictions."],
    ["Deep Learning uses neural networks with multiple layers."],
    ["RAG blends information retrieval with text generation."]
]

references = answers.copy()

dataset = Dataset.from_dict({
    "user_input": questions,
    "response": answers,
    "retrieved_contexts": contexts,
    "reference": references
})

print(dataset)
print("\nRAGAS evaluation dataset ready!")
