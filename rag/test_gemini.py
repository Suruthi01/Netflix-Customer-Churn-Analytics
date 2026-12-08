import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

print("API key loaded successfully.")
print("Connecting to Gemini...")

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=120000)
)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Explain customer churn in two simple sentences."
    )

    print("\nGemini connection successful!")
    print(response.text)

except Exception as e:
    print("\nGemini request failed:")
    print(type(e).__name__, str(e))