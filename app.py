import streamlit as st
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv
from modules.chatbot import build_context, ask
from modules.utils import get_destination_image

# --- CONFIGURATION ---
# Load environment variables (e.g., API keys if any)
load_dotenv()

# Configure the Streamlit page layout and icon
st.set_page_config(
    page_title="Personal Budget Advisor",
    page_icon="✈️",
    layout="wide"
)

# --- CUSTOM CSS FOR PREMIUM LOOK ---
# This section defines the visual aesthetic of the app using glassmorphism and custom colors.
st.markdown("""
    <style>
    /* Dark background with a subtle gradient */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
    }
    
    /* Global Text Styles for high readability */
    h1, h2, h3, p {
        color: #f8fafc !important;
        font-family: 'Outfit', sans-serif;
    }

    /* Modern Gradient for headers */
    .main-header {
        background: linear-gradient(to right, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem;
        margin-bottom: 0.5rem;
    }

    /* Sidebar Styling: Translucent and blurred (glassmorphism) */
    section[data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Metric Cards Styling */
    div.stMetric {
        background: rgba(255, 255, 255, 0.05);
        padding: 15px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Individual Chat Bubble Styling */
    .stChatMessage {
        background: rgba(255, 255, 255, 0.03) !important;
        border-radius: 15px !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
        margin-bottom: 10px !important;
    }

    /* Clean UI: Hide default desktop menu components */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- APP HEADER ---
st.markdown('<h1 class="main-header">Budget Advisor and Planner</h1>', unsafe_allow_html=True)
st.caption("Your personalized local AI Travel & Budget Advisor powered by Ollama")

# --- SIDEBAR: FINANCIAL INPUTS ---
with st.sidebar:
    st.header("💰 Financial Context")
    st.write("Enter your monthly finances to get tailored advice.")
    
    income = st.number_input("Monthly Income (₹)", min_value=0, value=50000, key="input_income")
    
    st.divider()
    st.subheader("Monthly Expenses")
    # Using specific inputs for detailed breakdown
    food = st.number_input("Food", min_value=0, value=5000, key="input_food")
    rent = st.number_input("Rent", min_value=0, value=15000, key="input_rent")
    transport = st.number_input("Transport", min_value=0, value=3000, key="input_transport")
    shopping = st.number_input("Shopping", min_value=0, value=2000, key="input_shopping")
    entertainment = st.number_input("Entertainment", min_value=0, value=2000, key="input_ent")

    # Business Logic: Calculate totals and savings
    total_expense = food + rent + transport + shopping + entertainment
    savings = income - total_expense
    
    # Store financials in session state for context retrieval by the chatbot
    st.session_state.context_data = {
        "income": income,
        "food": food,
        "rent": rent,
        "transport": transport,
        "shopping": shopping,
        "entertainment": entertainment,
        "total_expense": total_expense,
        "savings": savings
    }

    st.divider()
    # Display the calculated savings with a percentage delta
    st.metric("Estimated Savings", f"₹{savings}", delta=f"{round((savings/income)*100, 1)}% of income")

# --- MAIN LAYOUT: DATA ANALYSIS & AI CHAT ---
col1, col2 = st.columns([1, 1.5], gap="large")

with col1:
    # --- VISUALIZATION SECTION ---
    st.subheader("📊 Budget Breakdown")
    # Prepare data for the donut chart
    df = pd.DataFrame({
        "Category": ["Food", "Rent", "Transport", "Shopping", "Entertainment"],
        "Amount": [food, rent, transport, shopping, entertainment]
    })
    
    # Create an interactive donut chart using Plotly
    fig = px.pie(
        df, 
        names="Category", 
        values="Amount", 
        hole=0.6,
        color_discrete_sequence=["#38bdf8", "#818cf8", "#60a5fa", "#c084fc", "#fb7185"]
    )
    # Customize the chart appearance to match the dark theme
    fig.update_layout(
        showlegend=True, 
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#f8fafc")
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    # --- AI CHAT ASSISTANT SECTION ---
    st.subheader("🗨️ AI Travel Assistant")
    
    # Ensure chat history exists across reruns
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Display scrollable chat interface
    chat_container = st.container(height=500)
    with chat_container:
        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                # Show destination image if it was retrieved in a previous turn
                if "image" in msg:
                    st.image(msg["image"], caption=f"View of {msg.get('destination', 'the destination')}", use_container_width=True)

    # Handle User Input
    if prompt := st.chat_input("Ask about trip recommendations or itineraries..."):
        # Log user message
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        
        # Display user message immediately for responsiveness
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt)

        # Generate and display AI response
        with st.chat_message("assistant"):
            # Construct the persona and financial context for the chatbot
            context_str = build_context(st.session_state.context_data)
            
            with st.spinner("Consulting Budget Advisor..."):
                # Call the local Ollama LLM
                response_text = ask(context_str, prompt, st.session_state.chat_history[:-1])
                
                # Logic to detect destination names and fetch related images
                img_url = None
                dest_name = "the destination"
                if "### Destination:" in response_text:
                    try:
                        # Extract destination name using shared convention
                        dest_name = response_text.split("### Destination:")[1].split("\n")[0].strip()
                        img_url = get_destination_image(dest_name)
                    except Exception:
                        pass # Fail gracefully if image retrieval fails
                
                st.markdown(response_text)
                if img_url:
                    st.image(img_url, caption=f"Discovery in {dest_name}", use_container_width=True)
            
            # Store the assistant response and associated metadata
            history_item = {"role": "assistant", "content": response_text}
            if img_url:
                history_item["image"] = img_url
                history_item["destination"] = dest_name
            st.session_state.chat_history.append(history_item)
            
        # Rerun to clear input box and update state
        st.rerun()

