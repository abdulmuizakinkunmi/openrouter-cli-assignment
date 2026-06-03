import os
import sys
import requests
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Get API key and model name
API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")


def generate_text(prompt):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(url, headers=headers, json=payload)

    response.raise_for_status()

    data = response.json()

    return data["choices"][0]["message"]["content"]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py \"Your prompt here\"")
        sys.exit(1)

    prompt = " ".join(sys.argv[1:])

    answer = generate_text(prompt)

    print("\nResponse:")
    print(answer)