from modules.chatbot import build_context, ask

def test_chatbot():
    data = {
        "income": 60000,
        "food": 5000,
        "rent": 10000,
        "transport": 2000,
        "shopping": 3000,
        "entertainment": 2000
    }
    
    context = build_context(data)
    history = []
    question = "Where should I go for a trip? My savings are good."
    
    print("Asking AI Travel Advisor (Local)...")
    response = ask(context, question, history)
    print(f"AI Response:\n{response}")

if __name__ == "__main__":
    test_chatbot()
