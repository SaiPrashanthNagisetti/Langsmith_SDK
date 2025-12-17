import os
from dotenv import load_dotenv

load_dotenv()

LANGSMITH_API_KEY = os.getenv("LANGCHAIN_API_KEY")
LANGSMITH_ENDPOINT = os.getenv(
    "LANGSMITH_ENDPOINT", "https://api.smith.langchain.com"
)

ENABLE_TRACING = os.getenv(
    "ENABLE_LANGSMITH_TRACING", "true"
).lower() == "true"
