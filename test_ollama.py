
import requests

def ask_ai(prompt):
    url = "http://localhost:11434/api/generate"

    data = {
        "model": "gemma3:1b",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=data, timeout=180)
    response.raise_for_status()

    return response.json()["response"]


if __name__ == "__main__":
    answer = ask_ai("You are my Etsy business assistant. Introduce yourself.")
    print("\nMY ETSY AI AGENT:\n")
    print(answer)
