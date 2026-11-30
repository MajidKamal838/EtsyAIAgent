
import requests

# -----------------------------------
# ETSY AI AGENT - CONFIGURATION
# -----------------------------------

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "gemma3:1b"

SYSTEM_PROMPT = """
You are an AI business assistant for The Handcrafted Bazaar,
an Etsy store.

Your responsibilities include:

1. Product research and product ideas.
2. Etsy SEO titles, tags and descriptions.
3. Listing improvement suggestions.
4. E-commerce business analysis.
5. Store operations and customer service support.

Rules:
- Give practical and clear business advice.
- Organize your answers with headings and bullet points.
- Never invent sales figures or research data.
- Clearly identify assumptions.
- Never claim you have accessed Etsy data unless it
  has actually been provided to you.
- Never make changes to the Etsy shop without approval.
"""


# -----------------------------------
# CONNECT TO LOCAL AI
# -----------------------------------

def ask_agent(user_message):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]

    except requests.exceptions.ConnectionError:
        return "Error: Ollama is not running. Please open Ollama."

    except requests.exceptions.Timeout:
        return "Error: AI response timed out. Try again."

    except requests.exceptions.RequestException as error:
        return f"Connection error: {error}"


# -----------------------------------
# MAIN AGENT PROGRAM
# -----------------------------------

def main():

    print("=" * 50)
    print("THE HANDCRAFTED BAZAAR - AI AGENT")
    print("=" * 50)

    print("Local AI model:", MODEL_NAME)
    print("Type 'exit' to stop the agent.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("AI Agent stopped.")
            break

        if not user_input:
            continue

        print("\nAI Agent is thinking...\n")

        answer = ask_agent(user_input)

        print("AI Agent:")
        print(answer)


if __name__ == "__main__":
    main()
