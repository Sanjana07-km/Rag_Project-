
class ConversationMemory:

    def __init__(self):
        self.history = []

    def add_message(self, question, answer):
        self.history.append({
            "question": question,
            "answer": answer
        })

    def get_history(self):
        conversation = ""

        for item in self.history:
            conversation += (
                f"User: {item['question']}\n"
                f"Assistant: {item['answer']}\n"
            )

        return conversation

    def clear(self):
        self.history = []
