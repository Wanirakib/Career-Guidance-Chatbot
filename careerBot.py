import os
from google import genai
import streamlit as st
import requests
import json
from dotenv import load_dotenv

if "GEMINI_API_KEY" in st.secrets:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
else:
    load_dotenv()
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("❌ API Key not found. Please check .env file or Streamlit secrets.")
    st.stop()

# ========== CONFIGURE YOUR GEMINI API KEY ==========
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"

# ========== GET CAREER ADVICE FUNCTION ==========



client = genai.Client(api_key=GEMINI_API_KEY)

def get_career_guidance(user_input: str) -> str:
    prompt = f"""
    You are a professional career guidance expert.

    Suggest 3 future-proof career options for this user:

    User Profile:
    {user_input}

    Be clear, supportive, and practical.
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text

    except Exception as e:
        return f"❌ Error: {str(e)}"

# ========== STREAMLIT UI CONFIG ==========
st.set_page_config(page_title="Career Guidance Chatbot", page_icon="🎯")

# ========== SIDEBAR ==========
with st.sidebar:
    st.title("🧭 About This App")
    st.info("This AI-powered chatbot helps you explore personalized career paths based on your skills, interests, and education.")
    st.markdown("🔗 Powered by [Gemini API](https://aistudio.google.com/)")

# ========== MAIN INTERFACE ==========
st.title("🎯 Career Guidance Chatbot")
st.markdown("Describe your **skills**, **interests**, and **education background**. Get personalized and practical career suggestions.")

# ========== SESSION STATE ==========
if "history" not in st.session_state:
    st.session_state.history = []

# ========== INPUT ==========
user_input = st.text_area("🧑‍🎓 Your Background", height=150, placeholder="E.g., I love tech and solving problems, have a B.Sc. in Computer Science, and enjoy designing websites...")

# ========== BUTTON & RESPONSE ==========
if st.button("Get Career Advice"):
    if user_input.strip():
        with st.spinner("🤖 Thinking..."):
            result = get_career_guidance(user_input)
            st.session_state.history.append((user_input, result))
    else:
        st.warning("⚠️ Please enter your background info to get advice.")

# ========== CHAT HISTORY ==========
if st.session_state.history:
    st.markdown("### 📌 Suggested Careers")
    for i, (q, a) in enumerate(reversed(st.session_state.history), 1):
        st.markdown(f"**🧑‍🎓 You:** {q}")
        st.markdown(f"**🤖 Chatbot:**\n{a}", unsafe_allow_html=True)
        st.markdown("---")

# ========== FOOTER ==========
st.markdown("<hr>", unsafe_allow_html=True)
st.caption("💡 Tip: Ask again with different skills or interests to explore more career paths.")
