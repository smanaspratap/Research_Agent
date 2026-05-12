from google import genai
from search_tool import search_web
from config import GEMINI_API_KEY
from pathlib import Path
from datetime import datetime

# New SDK se client banao
client = genai.Client(api_key=GEMINI_API_KEY)

def run_agent(user_query: str) -> str:
    """
    Main agent function:
    1. Search karo
    2. Gemini se summarize karo
    3. Report save karo
    """

    print(f"\nAgent starting for: '{user_query}'")
    print("=" * 50)

    # Step 1 — Web se data fetch karo
    print("\nStep 1: Searching the web...")
    search_results = search_web(user_query, max_results=8)
    print("Search done!")

    # Step 2 — Gemini ko prompt bhejo
    print("\nStep 2: Asking Gemini to analyze...")

    prompt = f"""
You are a helpful research assistant.

The user wants to research: "{user_query}"

Here is the raw data collected from the web:
---
{search_results}
---

Based on this data, write a clean, well-structured research report with:
1. A brief introduction (2-3 lines)
2. Key findings (bullet points)
3. Important details or facts
4. A short conclusion

Keep the language simple and informative.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    final_report = response.text
    print("Gemini analysis done!")

    # Step 3 — Report save karo
    print("\nStep 3: Saving report...")
    save_report(user_query, final_report)

    return final_report


def save_report(query: str, content: str):
    """
    Report ko output folder mein save karta hai
    """
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_query = query[:30].replace(" ", "_").replace("/", "_")
    filename = output_dir / f"report_{safe_query}_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Research Report\n")
        f.write(f"Query: {query}\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 50 + "\n\n")
        f.write(content)

    print(f"Report saved: {filename}")