import os
import streamlit as st

st.set_page_config(page_title="LungCare AI", page_icon="🫁", layout="centered")

from knowledge import KB
from styles import apply_styles, hero
import auth
import page_login
import page_chat
import page_survival
import page_medicine

apply_styles()

# ---------------------------------------------------------------- login gate
if not auth.is_logged_in():
    page_login.show()
    st.stop()

# ---------------------------------------------------------------- sidebar (settings)
with st.sidebar:
    st.markdown("**Signed in as**")
    st.text(st.session_state.user["email"])
    if st.button("Log out"):
        auth.logout()
        st.rerun()
    st.divider()
    st.header("Settings")
    _typed_key = st.text_input("Gemini API key", type="password",
                               help="Needed only for the chatbot. Do not share it with anyone.")
    _env_key = os.environ.get("GEMINI_API_KEY", "")
    api_key = _typed_key.strip() or _env_key
    if _env_key and not _typed_key.strip():
        st.caption("This app has a shared key, so you do not need to enter your own.")
    custom_model = st.text_input("Model name (optional)", value="",
                                 help="Leave blank and the app will try its default models automatically.")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()
    st.caption(f"Knowledge base: {len(KB)} entries")
    st.caption("Research prototype. Not a substitute for a doctor's advice.")

# ---------------------------------------------------------------- header and navigation
hero(f"Hello, {auth.user_name()} 👋", "How can I help you today?")
page = st.radio("Page", ["💬 Chat", "📈 Survival", "💊 Medicine"], horizontal=True, label_visibility="collapsed")
st.warning(
    "This is for learning and research only. It is not a diagnosis or medical advice. "
    "Always verify any medicine or treatment with your doctor before using it."
)

# ---------------------------------------------------------------- pages
if page == "💬 Chat":
    page_chat.show(api_key, custom_model)
elif page == "📈 Survival":
    page_survival.show()
else:
    page_medicine.show()

st.divider()
st.caption("Survival model: penalized Cox, trained on TCGA-LUAD + TCGA-LUSC clinical data. Chatbot: Google Gemini + built-in knowledge base.")
