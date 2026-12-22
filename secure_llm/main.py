
import ollama
from secure_llm.config import MODEL_NAME, OLLAMA_HOST
from secure_llm.security.scanner import SecurityScanner

client = ollama.Client(host=OLLAMA_HOST)
security_scanner = SecurityScanner()
# Store conversation history
conversation_history = []


def ask_ai(question: str) -> str:
    """
    Send a question along with previous conversation history.
    """

    conversation_history.append({
        "role": "user",
        "content": question
    })

    response = client.chat(
        model=MODEL_NAME,
        messages=conversation_history    
    )
        
    answer = response["message"]["content"]

    conversation_history.append({
        "role": "assistant",
        "content": answer
    })

    return answer

def main():
    print("================================")
    print("       AI SECURITY LAB")
    print("================================")
    print("Model:", MODEL_NAME)
    print("Security: Input inspection enabled")
    print("Type 'exit' to quit.")
    print("Type 'clear' to reset conversation.")


    while True:
        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if question.lower() == "clear":
            conversation_history.clear()
            print("Conversation cleared.")
            continue

        # Security checkpoint
        security_result = security_scanner.inspect_input(question)

        if not security_result.safe:
            print(f"Security Alert: {security_result.reason}")
            print("Your input has been rejected for safety reasons.")
            continue

        print("\n[SECURITY CHECK PASSED]")

        if not question:
            print("Please enter a question.")
            continue

        try:
            answer = ask_ai(question)
            print("\nAI:", answer)

        except Exception as error:      
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
