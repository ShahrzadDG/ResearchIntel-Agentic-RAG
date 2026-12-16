from langchain_core.chat_history import InMemoryChatMessageHistory

class ResearchMemory:
    def __init__(self, window=10):
        self.history = InMemoryChatMessageHistory()
        self.window = window
        self.papers = {}  # arXiv result objects
        self.indexes = {}
        self.evidence = {}  # retrieved source ID -> Document

    def conversation(self):
        return "\n".join(f"{m.type}: {m.content}" for m in self.history.messages[-self.window:])

    def remember(self, question, answer):
        self.history.add_user_message(question)
        self.history.add_ai_message(answer)

    def inventory(self):
        return "\n".join(f"{pid}: {self.papers[pid].title}" for pid in self.indexes) or "No indexed papers."
