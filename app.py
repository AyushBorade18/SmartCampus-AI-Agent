import streamlit as st
import requests

st.set_page_config(
    page_title="SmartCampus AI - VIT Pune",
    page_icon="🎓",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .stApp { background-color: #0e1117; }
    .stChatMessage { border-radius: 10px; }
    .stButton > button {
        background-color: #16a34a;
        color: white;
        border: none;
        border-radius: 6px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("# 🎓 SmartCampus AI")
st.markdown("**VIT Pune — FY B.Tech CS (AI) — Even Semester 2026**")
st.divider()

# Sidebar
with st.sidebar:
    st.markdown("### 👤 About You")
    name = st.text_input("Your name", value="Student")
    email = st.text_input("Email (for reminders)", value="demo@vit.edu")

    st.divider()
    st.markdown("### 💡 Try asking:")
    questions = [
        "When is my mid-sem exam? 📅",
        "How many days till end-sem?",
        "Plan my study schedule for C programming",
        "What units are in Linear Algebra?",
        "Any holiday before mid-sem?",
        "When is Assignment 1 due?",
        "What is the attendance rule?"
    ]
    for q in questions:
        st.markdown(f"- {q}")

# Chat history initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
    welcome = (
        f"Hey {name}! 👋 I'm your SmartCampus AI for VIT Pune.\n\n"
        "Ask me anything about exams, syllabus, holidays, or study plans! 🎯"
    )
    st.session_state.messages.append({"role": "assistant", "content": welcome})

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input box
if prompt := st.chat_input("Ask about your exams, subjects, deadlines..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call your FastAPI backend
    with st.chat_message("assistant"):
        with st.spinner("Checking your VIT data... 🔍"):
            try:
                response = requests.post(
                    "http://localhost:8000/chat",
                    json={"message": prompt, "student_name": name},
                    timeout=30
                )
                reply = response.json()["reply"]
            except Exception as e:
                reply = f"Error connecting to backend. Is uvicorn running? Details: {str(e)}"

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

# n8n Reminder section
st.divider()
st.markdown("### ⏰ Set a Reminder")
st.markdown("*Triggers n8n → sends email automatically*")

col1, col2 = st.columns([3, 1])
with col1:
    reminder_event = st.selectbox("Remind me about:", [
        "Mid-Sem exams start in 2 days! (March 14)",
        "Assignment 1 due tomorrow! (Feb 25)",
        "Project submission deadline tomorrow! (May 1)",
    ])
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    send = st.button("🔔 Send Reminder", type="primary")

if send:
    with st.spinner("Triggering n8n automation... ⚡"):
        try:
            r = requests.post(
                "http://localhost:8000/trigger-reminder",
                params={"event": reminder_event, "student_email": email},
                timeout=10
            )
            st.success("✅ Reminder sent!")
            st.balloons()
        except Exception as e:
            st.error(f"Error: {e}")


            # .\venv\Scripts\activateD
            # streamlit run app.py