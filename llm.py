import requests
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "gemma3:1b"  # adjust if needed

def summarize_with_ollama(user_text: str) -> tuple[str, float]:
    """
    Summarize user-provided text using Ollama Gemma 3 1B.
    Returns (summary, latency_seconds).
    """

    prompt = f"""
Summarize the following text concisely and clearly.

Text:
{user_text}

Summary:
"""

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
    }

    start_time = time.time()
    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()
    latency = time.time() - start_time

    data = response.json()
    return data.get("response", "").strip(), latency
