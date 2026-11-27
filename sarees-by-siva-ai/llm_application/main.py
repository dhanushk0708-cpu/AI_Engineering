from conversation import ConversationManager
from llm_service import LLMService


def main():

    conversation = ConversationManager()
    llm = LLMService()

    print("================================")
    print("   SAREES BY SIVA AI ASSISTANT")
    print("================================")

    print("Type 'exit' to stop.\n")

    try:

        while True:

            user_message = input("Customer: ").strip()

            if user_message.lower() == "exit":
                break

            if not user_message:
                continue

            conversation.add_user_message(user_message)

            try:

                answer = llm.generate_response(
                    conversation.get_history()
                )

                conversation.add_assistant_message(answer)

            except Exception as error:

                print("\nAI service is temporarily unavailable.")
                print("Error:", error)

                # Remove the unanswered user message.
                conversation.history.pop()

    finally:

        llm.close()

        print("\nThank you for using Sarees by Siva AI!")


if __name__ == "__main__":
    main()