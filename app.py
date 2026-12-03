import os
from datetime import datetime

import streamlit as st
from openai import OpenAI

APP_NAME = "NEXORA AI"
DEFAULT_MODEL = "google/gemini-2.5-flash"
SYSTEM_PROMPT = """You are NEXORA AI, a helpful and accurate assistant.
Default language: Roman Urdu written with English/Roman letters.
Do not reply in Hindi or Devanagari script unless the user explicitly asks for it.
If the user writes in English, you may reply in English.
Be clear, friendly, concise, and beginner-friendly.
Never claim you performed an action outside this app. If unsure, say so rather than inventing facts."""

st.set_page_config(page_title=APP_NAME, page_icon="✦", layout="wide")
st.markdown("""
<style>
.stApp { background: #10131b; color: #f3f5f7; }
[data-testid="stSidebar"] { background: #151a24; }
.hero { padding: 18px 22px; border: 1px solid #30394a; border-radius: 18px;
        background: linear-gradient(135deg,#191f2b,#22213d); margin-bottom: 18px; }
.hero h1 { margin: 0; color: #fff; font-size: 2rem; }
.hero p { color: #b7c0d0; margin: 5px 0 0; }
.stChatMessage { border: 1px solid #30394a; border-radius: 14px; }
.stChatInput textarea { border-radius: 14px !important; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>✦ NEXORA AI</h1><p>Your smart AI assistant · Roman Urdu & English</p></div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("# ✦ NEXORA AI")
    st.caption("Web Edition")
    model_choice = st.selectbox("AI Model", ["Gemini Flash", "OpenRouter Free", "GPT-4o Mini"])
    model_map = {
        "Gemini Flash": "google/gemini-2.5-flash",
        "OpenRouter Free": "openrouter/free",
        "GPT-4o Mini": "openai/gpt-4o-mini",
    }
    if st.button("＋ New chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.divider()
    st.caption("Chat history is kept in this browser session. Refreshing or closing the session may clear it.")
    st.caption("NEXORA AI Web · Early version")

if "messages" not in st.session_state:
    st.session_state.messages = []

# API key is read only from Streamlit Secrets or the hosting environment.
api_key = None
try:
    api_key = st.secrets.get("OPENROUTER_API_KEY", None)
except Exception:
    api_key = None
api_key = api_key or os.getenv("OPENROUTER_API_KEY")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if not api_key:
    st.info("Website interface ready. Hosting settings mein OPENROUTER_API_KEY add karne ke baad AI replies kaam karenge.")

prompt = st.chat_input("NEXORA AI se kuch bhi poochhein...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        if not api_key:
            reply = "API key abhi configure nahi hui. Website ke Secrets settings mein OPENROUTER_API_KEY add karein."
            st.warning(reply)
        else:
            try:
                client = OpenAI(
                    base_url="https://openrouter.ai/api/v1",
                    api_key=api_key,
                    timeout=45.0,
                )
                history = st.session_state.messages[-12:]
                with st.spinner("NEXORA AI soch raha hai..."):
                    response = client.chat.completions.create(
                        model=model_map[model_choice],
                        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + history,
                        max_tokens=700,
                    )
                reply = response.choices[0].message.content or "Mujhe is dafa jawab nahi mila. Dobara try karein."
                st.markdown(reply)
            except Exception as exc:
                reply = "Connection ya API error aaya. API key, credits aur model settings check karein.\n\nTechnical detail: " + str(exc)[:500]
                st.error(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
