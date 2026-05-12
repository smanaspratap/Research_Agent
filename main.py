from agent import run_agent

def main():
    print("=" * 60)
    print("         RESEARCH AGENT - Powered by Gemini AI")
    print("=" * 60)
    print("Type 'quit' or 'exit' to stop the agent.\n")

    while True:
        # User se query lo
        user_query = input("Enter your research topic: ").strip()

        # Empty input check
        if not user_query:
            print("Please enter a valid topic.\n")
            continue

        # Exit condition
        if user_query.lower() in ["quit", "exit"]:
            print("\nAgent stopped. Goodbye!")
            break

        # Agent run karo
        report = run_agent(user_query)

        # Report print karo terminal mein bhi
        print("\n" + "=" * 60)
        print("FINAL REPORT")
        print("=" * 60)
        print(report)
        print("=" * 60)
        print("\nReport has been saved to the output folder.\n")
        print("Ready for next query...\n")


if __name__ == "__main__":
    main()