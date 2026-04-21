import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print(f"API Key found: {api_key[:5]}...{api_key[-5:] if api_key else 'None'}")

if not api_key:
    print("Error: GEMINI_API_KEY not found in environment.")
else:
    try:
        client = genai.Client(api_key=api_key)
        try:
            print("Testing with gemini-2.0-flash-lite...")
            response = client.models.generate_content(
                model="gemini-2.0-flash-lite",
                contents="Hello"
            )
            print("Success with gemini-2.0-flash-lite!")
        except Exception as e:
            print(f"gemini-2.0-flash failed: {e}")
            print("Testing with gemini-1.5-flash...")
            response = client.models.generate_content(
                model="gemini-1.5-flash",
                contents="Hello"
            )
            print("Success with gemini-1.5-flash!")
        
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Final Error: {e}")
