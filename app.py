import os
import streamlit as st

st.set_page_config(page_title="LungCare AI", page_icon="🫁", layout="centered")

from knowledge import KB
from config import OLLAMA_DEFAULT_URL, OLLAMA_DEFAULT_MODEL, LANGUAGES
import llm
from styles import apply_styles, hero
import auth
import page_login
import page_chat
import page_survival
import page_medicine
import page_privacy
import status

apply_styles()
auth.housekeeping()
auth.try_restore()

# ---------------------------------------------------------------- login gate
if not auth.is_logged_in():
    page_login.show()
    st.stop()

auth.save_cookie()

# ---------------------------------------------------------------- sidebar (settings)
with st.sidebar:
    st.markdown("**Signed in as**")
    st.text(st.session_state.user["email"])
    if st.button("Log out"):
        auth.logout()
        st.rerun()
    st.divider()
    st.header("Settings")
    ollama_url = st.text_input("Ollama address", value=OLLAMA_DEFAULT_URL,
                               help="Ollama runs on your own computer. The default address is usually right.")
    _models = llm.list_models(ollama_url)
    if _models is None:
        st.error("Ollama is not running. Open the Ollama app, then press R to refresh.")
        model = st.text_input("Model name", value=OLLAMA_DEFAULT_MODEL)
    elif not _models:
        st.warning(f"Ollama is running, but no model is installed. In a terminal run: ollama pull {OLLAMA_DEFAULT_MODEL}")
        model = st.text_input("Model name", value=OLLAMA_DEFAULT_MODEL)
    else:
        _idx = next((i for i, n in enumerate(_models) if n.startswith(OLLAMA_DEFAULT_MODEL.split(":")[0])), 0)
        model = st.selectbox("Model", _models, index=_idx)
    language = st.selectbox("Reply language", LANGUAGES)
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()
    with st.expander("🩺 System status"):
        if st.button("Check now"):
            for _name, _ok, _detail in status.run_checks(ollama_url, model):
                st.write(("✅ " if _ok else "➖ " if _ok is None else "❌ ") + f"**{_name}:** {_detail}")
    st.caption(f"Knowledge base: {len(KB)} entries")
    st.caption("Research prototype. Not a substitute for a doctor's advice.")

# ---------------------------------------------------------------- header and navigation
hero(f"Hello, {auth.user_name()} 👋", "How can I help you today?")
page = st.radio("Page", ["💬 Chat", "📈 Survival", "💊 Medicine", "🔒 Privacy"], horizontal=True, label_visibility="collapsed")
st.warning(
    "This is for learning and research only. It is not a diagnosis or medical advice. "
    "Always verify any medicine or treatment with your doctor before using it."
)

# ---------------------------------------------------------------- pages
if page == "💬 Chat":
    page_chat.show(model, ollama_url, language)
elif page == "📈 Survival":
    page_survival.show()
elif page == "💊 Medicine":
    page_medicine.show()
else:
    page_privacy.show()

st.divider()
st.caption("Survival model: penalized Cox, trained on TCGA-LUAD + TCGA-LUSC clinical data. Chatbot: local Ollama model + built-in knowledge base.")
