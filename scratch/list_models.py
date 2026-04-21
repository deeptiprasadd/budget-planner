import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

try:
    client = genai.Client(api_key=api_key)
    print("Listing models...")
    for model in client.models.list():
        print(f"Model: {model.name}, Supported Actions: {model.supported_actions}")
except Exception as e:
    print(f"Error listing models: {e}")
