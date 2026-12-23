import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Shivansh GPT", page_icon="✦", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0b1020; color: #eef2ff; }
header, footer {visibility: hidden;}
.block-container {padding-top: 1.5rem; max-width: 1050px;}
.brand {display:flex; align-items:center; gap:12px; margin-bottom:28px;}
.logo {width:44px;height:44px;border-radius:15px;background:linear-gradient(135deg,#7c5cff,#29c5ff);display:flex;align-items:center;justify-content:center;font-size:24px;color:white;font-weight:800;box-shadow:0 8px 28px #604cff44;}
.brandname {font-size:23px;font-weight:800;letter-spacing:-.7px;color:#f8faff;}
.brandtag {font-size:11px;color:#94a3b8;margin-top:2px;letter-spacing:1.4px;text-transform:uppercase;}
.hero {text-align:center;padding:55px 10px 26px;}
.hero h1 {font-size:clamp(34px,5vw,54px);font-weight:800;letter-spacing:-2px;margin:0;color:#f8faff;}
.hero p {color:#a7b3cb;font-size:16px;margin-top:12px;}
.pill {display:inline-block;border:1px solid #283552;border-radius:30px;padding:7px 13px;color:#b8c7e5;font-size:12px;margin-bottom:18px;background:#121b30;}
div[data-testid="stChatMessage"] {background:#121b30;border:1px solid #263451;border-radius:18px;padding:15px;margin-bottom:12px;}
.stChatInput textarea {background:#121b30 !important;color:#fff !important;}
.stChatInput {border-color:#344565 !important;}
div.stButton > button {border-radius:12px;border:1px solid #2a3957;background:#121b30;color:#eaf0ff;font-weight:600;}
div.stButton > button:hover {border-color:#8b78ff;color:#fff;background:#1a2540;}
.caption {color:#7888a7;font-size:12px;text-align:center;margin-top:12px;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ✦ Shivansh GPT")
    st.caption("YOUR PERSONAL AI ASSISTANT")
    if st.button("＋  New chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.markdown("**About**")
    st.caption("A simple AI assistant created with Python.")
    st.markdown("---")
    st.caption("Made with curiosity ♥")

st.markdown("""
<div class="brand">
  <div class="logo">✦</div>
  <div><div class="brandname">Shivansh GPT</div><div class="brandtag">Think • Create • Discover</div></div>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.messages:
    st.markdown("""
    <div class="hero">
      <div class="pill">✦ YOUR AI COMPANION</div>
      <h1>What can I help you with?</h1>
      <p>Ask a question, explore an idea, or learn something new.</p>
    </div>
    """, unsafe_allow_html=True)
    cols = st.columns(3)
    suggestions = [
        ("📚  Explain something", "Explain photosynthesis in very simple words."),
        ("💡  Get creative", "Give me five creative ideas for a school project."),
        ("🧠  Learn something", "Teach me an interesting science fact.")
    ]
    for col, (label, prompt) in zip(cols, suggestions):
        with col:
            if st.button(label, use_container_width=True):
                st.session_state.pending_prompt = prompt
                st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Message Shivansh GPT...")
if "pending_prompt" in st.session_state:
    prompt = st.session_state.pop("pending_prompt")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    api_key = st.secrets.get("OPENAI_API_KEY", os.getenv("OPENAI_API_KEY", ""))
    if not api_key:
        answer = ("Your website is ready, but its AI connection hasn't been added yet. "
                  "To make me answer questions, add your OpenAI API key as OPENAI_API_KEY "
                  "in Streamlit secrets. Keep that key private.")
        with st.chat_message("assistant"):
            st.info(answer)
    else:
        try:
            client = OpenAI(api_key=api_key)
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[
                            {"role": "system", "content": "You are Shivansh GPT, a helpful, friendly, clear AI assistant. Explain things simply when useful."},
                            *st.session_state.messages
                        ]
                    )
                    answer = response.choices[0].message.content
                    st.markdown(answer)
        except Exception as e:
            answer = "I couldn't connect to the AI service. Please check the API key and try again."
            with st.chat_message("assistant"):
                st.error(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})

st.markdown('<div class="caption">Shivansh GPT can make mistakes. Check important information.</div>', unsafe_allow_html=True)
