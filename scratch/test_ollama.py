import ollama

def test_connection():
    """
    Checks if the local Ollama service is reachable and can respond using the specific model.
    """
    try:
        print("Testing Ollama connection...")
        
        # We use a very simple prompt with the llama3.2:3b model to keep it fast.
        # This confirms both the service is running and the model is downloaded.
        response = ollama.chat(model='llama3.2:3b', messages=[
            {'role': 'user', 'content': 'Say hello only.'}
        ])
        
        print("✅ Success!")
        print(f"Ollama Response: {response['message']['content']}")
        
    except Exception as e:
        print(f"❌ Error connecting to Ollama: {e}")
        print("\nTroubleshooting Steps:")
        print("1. Ensure Ollama Desktop is running.")
        print("2. Run 'ollama pull llama3.2:3b' in your terminal.")
        print("3. Check if the Ollama API is listening on http://localhost:11434.")

if __name__ == "__main__":
    # This script is intended to be run manually for debugging.
    test_connection()

