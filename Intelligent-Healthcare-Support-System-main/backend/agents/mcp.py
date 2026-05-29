from typing import List


class ConversationManager:
    def __init__(self):
        self.history: List[dict] = []

    def add_message(self, role: str, content: str):
        self.history.append({"role": role, "content": content})

    def get_history(self):
        return self.history

    def format_conversation(self):
        return "\n".join([f"{message['role'].upper()}: {message['content']}" for message in self.history])
