import streamlit as st
import json
import os
from datetime import datetime

# --- Data Management (Core Functional Scope) ---
# Store habit data locally using JSON as specified [cite: 26]
DATA_FILE = "fitness_habits.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"habits": [], "logs": {}}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

# --- Rule-Based Intent Recognition  ---
def get_intent(user_input):
    user_input = user_input.lower()
    if any(word in user_input for word in ["add", "want to", "create", "remind"]):
        return "add_habit"
    elif any(word in user_input for word in ["show", "view", "list", "what are"]):
        return "view_habits"
    elif any(word in user_input for word in ["done", "complete", "track", "finished", "did i"]):
        return "track_progress"
    return "greeting"

def process_response(user_input, data):
    intent = get_intent(user_input)
    today = datetime.now().strftime("%Y-%m-%d")
    
    # User Input Handling [cite: 15]
    if intent == "add_habit":
        # Basic extraction: removes trigger phrases to find the habit name [cite: 20]
        clean_input = user_input.lower()
        for phrase in ["i want to", "add habit", "remind me to", "add"]:
            clean_input = clean_input.replace(phrase, "")
        
        habit_name = clean_input.strip().capitalize()
        if habit_name:
            data["habits"].append(habit_name)
            save_data(data)
            return f"✅ Success! I've added '{habit_name}' to your list. [cite: 54]"
        return "What habit would you like to add?"

    elif intent == "view_habits":
        if not data["habits"]:
            return "Your habit list is currently empty. Try saying 'I want to exercise daily'."
        habits_list = "\n".join([f"• {h}" for h in data["habits"]])
        return f"📋 **Current Habits:**\n{habits_list} [cite: 55]"

    elif intent == "track_progress":
        if not data["habits"]:
            return "You haven't added any habits to track yet!"
        
        # Daily Tracking & Motivational Feedback [cite: 27, 31]
        data["logs"][today] = len(data["habits"])
        save_data(data)
        count = len(data["habits"])
        return f"🌟 Great job staying consistent! You completed {count} out of {count} habits today. [cite: 30, 34]"

    else:
        return "Hello! I'm your Daily Fitness Chatbot. You can add habits, view them, or track your progress! [cite: 83]"

# --- Streamlit UI (HCI Considerations) [cite: 81] ---
st.set_page_config(page_title="Fitness Chatbot", page_icon="🏃")
st.title("🏃 Daily Fitness Chatbot")
st.caption("A University of the Cumberlands Group Project [cite: 3]")

# Sidebar for project info (HCI Simplicity) [cite: 83]
with st.sidebar:
    st.header("Project Info")
    st.write("**Members:** Shreya Dama, Prashant Nayak, Prashant Sharma [cite: 4]")
    if st.button("Reset All Data"):
        save_data({"habits": [], "logs": {}})
        st.rerun()

# Maintain simple multi-turn conversation context [cite: 40]
if "messages" not in st.session_state:
    st.session_state.messages = []

user_data = load_data()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept natural language inputs [cite: 16]
if prompt := st.chat_input("Ex: 'I want to drink water daily'"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = process_response(prompt, user_data)
    
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})