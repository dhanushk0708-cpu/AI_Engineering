from google.genai import types


class ConversationManager:

    def __init__(self):
        self.history = []

    def add_user_message(self, message):

        self.history.append(
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=message)
                ]
            )
        )

    def add_assistant_message(self, message):

        self.history.append(
            types.Content(
                role="model",
                parts=[
                    types.Part.from_text(text=message)
                ]
            )
        )

    def get_history(self):

        return self.history