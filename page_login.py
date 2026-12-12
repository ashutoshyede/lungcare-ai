"""Login page (first page of the app)."""
import streamlit as st
import auth
from styles import hero


def show():
    hero("🫁 LungCare AI", "Your lung health companion: ask questions, understand your care, anytime, anywhere.",
         badge="Research prototype")
    if not auth.real_auth_ready():
        st.warning("Demo mode: this login is not secure yet and does not save accounts. Real accounts come next.")

    with st.container(border=True):
        tab_in, tab_up = st.tabs(["Log in", "Sign up"])
        with tab_in:
            with st.form("login_form"):
                email = st.text_input("Email", key="li_email")
                pw = st.text_input("Password", type="password", key="li_pw")
                go = st.form_submit_button("Log in", type="primary", use_container_width=True)
            if go:
                ok, msg = auth.login(email, pw)
                if ok:
                    st.rerun()
                st.error(msg)
        with tab_up:
            with st.form("signup_form"):
                email2 = st.text_input("Email", key="su_email")
                pw2 = st.text_input("Password (at least 6 characters)", type="password", key="su_pw")
                go2 = st.form_submit_button("Create account", type="primary", use_container_width=True)
            if go2:
                ok, msg = auth.signup(email2, pw2)
                if ok:
                    st.rerun()
                st.error(msg)

    st.caption("For learning and research only. Not a diagnosis or medical advice. Always ask your doctor.")
