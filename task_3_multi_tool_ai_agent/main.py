
"""
BGIE Healthcare Multi-Tool AI Agent
Command-Line Interface
"""

from app.agent import run_agent


def main():
    print("=" * 65)
    print("BGIE™ HEALTHCARE MULTI-TOOL AI AGENT")
    print("=" * 65)

    print("\nDeveloper: Omobuwa Blessed Adeoye")
    print("Organisation: Blessedera GlowTechies Innovative Enterprises™")

    print("\nAvailable capabilities:")
    print("1. Mathematical calculations")
    print("2. Healthcare and HIM knowledge search")
    print("3. General conversational responses")

    print("\nType 'exit' or 'quit' to close the application.")
    print("-" * 65)

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("\nThank you for using the BGIE Healthcare AI Agent.")
            break

        if not question:
            print("Please enter a question.")
            continue

        print("\nAgent: Thinking...")

        try:
            answer = run_agent(question)
            print(f"\nAgent: {answer}")

        except Exception as error:
            print(f"\nAgent Error: {error}")
            print(
                "Please check your Gemini API configuration "
                "and internet connection."
            )


if __name__ == "__main__":
    main()
