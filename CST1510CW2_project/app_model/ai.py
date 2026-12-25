"""
ai.py - Ask an AI model questions about the data.
"""

import requests

AI_PROVIDER = "Groq"
API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-20b"
MAX_ROWS = 100   # how many rows we send to the AI


def ask_ai(question, df, api_key, chat):
    """Send the question and some of the data to the AI. Returns its answer."""
    data_text = df.head(MAX_ROWS).to_csv(index=False)

    messages = [
        {
            "role": "system",
            "content": "You answer questions about this student results data:\n" + data_text,
        }
    ]
    messages += chat
    messages.append({"role": "user", "content": question})

    try:
        response = requests.post(
            API_URL,
            headers={"Authorization": f"Bearer {api_key}"},
            json={"model": MODEL, "messages": messages},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except requests.RequestException as error:
        return f"Could not reach the AI: {error}"