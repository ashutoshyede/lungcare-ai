"""Privacy page: what is stored, download my data, delete my account."""
import json
import streamlit as st
import auth
import db


def show():
    with st.container(border=True):
        st.subheader("🔒 Privacy and my data")
        st.markdown(
            "**What this app stores**\n"
            "- Your email address and login, in a Supabase database (a cloud service).\n"
            "- The cancer details, medicines and saved survival estimates that **you** enter. "
            "Database rules make each row visible only to the account that created it.\n"
            "- Chat messages are **not saved**. A model running on the same computer as the app answers them, "
            "and they disappear when you close the page or press Clear chat.\n"
            "- A login cookie in your browser keeps you signed in for up to 30 days. Logging out removes it.\n\n"
            "**What it does not do:** it does not share your data with other users or sell it. "
            "This is a research prototype, not a certified medical system, so please do not rely on it for care. "
            "Do not type your name or other personal details into the chat."
        )

    if not auth.has_real_session():
        st.info("Downloading or deleting data needs a real account. In demo mode nothing is saved.")
        return

    with st.container(border=True):
        st.subheader("⬇️ Download my data")
        st.write("Get a file with your cancer details, medicines and saved estimates.")
        if st.button("Prepare my data file"):
            try:
                st.session_state["profile_export"] = json.dumps(db.export_all(), indent=2, ensure_ascii=False)
            except db.DBError as e:
                st.error(str(e))
        if st.session_state.get("profile_export"):
            st.download_button("Download my data (JSON)", st.session_state["profile_export"],
                               file_name="my_lungcare_data.json", mime="application/json")

    with st.container(border=True):
        st.subheader("🗑️ Delete my account")
        st.warning("This permanently deletes your account, cancer details, medicines and saved estimates. "
                   "It cannot be undone. Download your data first if you want a copy.")
        typed = st.text_input("Type DELETE to confirm", key="delete_confirm")
        if st.button("Delete my account permanently", disabled=typed.strip() != "DELETE"):
            try:
                db.delete_account()
            except db.DBError as e:
                if "404" in str(e):
                    st.error("Account deletion is not set up in the database yet. Run the SQL setup step first.")
                else:
                    st.error(str(e))
            else:
                auth.logout()
                st.rerun()
