import requests
from config import LANGSMITH_API_KEY, LANGSMITH_ENDPOINT
import os

HEADERS = {
    "x-api-key": os.environ["LANGSMITH_API_KEY"],
    "Content-Type": "application/json",
}

def create_run(payload: dict):
    print("\n[SENDING TRACE]")
    print("Endpoint:", f"{LANGSMITH_ENDPOINT}/runs")
    print("Payload:", payload)

    response = requests.post(
        f"{LANGSMITH_ENDPOINT}/runs",
        json=payload,
        headers=HEADERS,
        timeout=10,
    )

    print("Status code:", response.status_code)
    print("Response text:", response.text)

    response.raise_for_status()
