import os
from dotenv import load_dotenv
import ollama

# Load environment variables (not strictly needed for local Ollama but good practice)
load_dotenv()


def build_context(data):
    """
    Constructs a detailed system prompt for the AI based on the user's financial data.
    
    Args:
        data (dict): Dictionary containing income, savings, and expense breakdown.
        
    Returns:
        str: A formatted context string that defines the AI's persona and rules.
    """

    income = data["income"]
    food = data["food"]
    rent = data["rent"]
    transport = data["transport"]
    shopping = data["shopping"]
    entertainment = data["entertainment"]

    total_expense = food + rent + transport + shopping + entertainment
    savings = income - total_expense

    # This prompt defines the AI's knowledge of the user's finances and its behavioral constraints.
    context = f"""
User Financial Summary

Income: ₹{income}

Expenses:
Food: ₹{food}
Rent: ₹{rent}
Transport: ₹{transport}
Shopping: ₹{shopping}
Entertainment: ₹{entertainment}

Total Expenses: ₹{total_expense}

Savings: ₹{savings}

You are a travel advisor. Your goal is to suggest budget-friendly trips.

Travel Recommendation Rules:
- If Savings < 15,000 → Suggest ONLY local/hidden gem trips (budget < 10k).
- If Savings 15,000–50,000 → Suggest domestic trips (budget 15k-40k).
- If Savings > 50,000 → Suggest international or premium domestic trips.

CRITICAL INSTRUCTION:
If you recommend a destination, always start your response with "### Destination: [Place Name]" 
(e.g., "### Destination: Munnar, Kerala"). This allows the UI to fetch a photo.
Then provide a short, enthusiastic itinerary and explain why it fits their budget.
"""

    return context


def ask(context, question, history):
    """
    Sends a prompt to the local Ollama LLM and returns the response.
    
    Args:
        context (str): The system prompt (background info).
        question (str): The user's current message.
        history (list): List of previous chat messages for conversational memory.
        
    Returns:
        str: The AI's generated response.
    """

    # Start with the system context (the persona and rules)
    messages = [
        {"role": "system", "content": context}
    ]

    # Append past conversation history to maintain flow
    for msg in history:
        messages.append({"role": msg["role"], "content": msg["content"]})

    # Append the latest user query
    messages.append({"role": "user", "content": question})

    # Call the local Llama model via Ollama
    response = ollama.chat(
        model="llama3.2:3b",
        messages=messages
    )

    return response["message"]["content"]
