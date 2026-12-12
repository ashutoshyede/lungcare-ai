"""Chatbot page."""
import streamlit as st
from knowledge import retrieve, make_context
from gemini_client import ask_gemini, extract_patient
from survival import SURV_OK, SURV_TRIGGER, survival_context


def show_sources(sources):
    if sources:
        with st.expander("📚 Sources used"):
            for s in sources:
                st.markdown(f"- **{s['title']}**  \n  _{s['source']}_")


def show(api_key, custom_model):
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if not st.session_state.messages:
        st.info(
            "Ask me anything, for example:\n\n"
            "- What does stage 3 lung cancer mean?\n"
            "- I have a fever, what should I do?\n"
            "- What are the symptoms of lung cancer?"
        )

    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])
            if m["role"] == "assistant":
                show_sources(m.get("sources"))

    user_text = st.chat_input("Type your question...")
    if user_text:
        st.session_state.messages.append({"role": "user", "content": user_text})
        with st.chat_message("user"):
            st.markdown(user_text)

        with st.chat_message("assistant"):
            if not api_key:
                reply = "Please enter your Gemini API key in the left sidebar first."
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            else:
                entries = retrieve(st.session_state.messages)
                surv_ctx, surv_src = "", None
                if SURV_OK and (st.session_state.get("awaiting_patient") or SURV_TRIGGER.search(user_text)):
                    with st.spinner("Reading patient details..."):
                        pinfo = extract_patient(api_key, st.session_state.messages, custom_model)
                    if pinfo and pinfo.get("wants_estimate"):
                        surv_ctx, surv_src, waiting = survival_context(pinfo)
                        st.session_state.awaiting_patient = waiting
                    else:
                        st.session_state.awaiting_patient = False
                with st.spinner("Thinking..."):
                    text, info = ask_gemini(
                        api_key, st.session_state.messages, custom_model, make_context(entries) + surv_ctx
                    )
                if text:
                    st.markdown(text)
                    srcs = [{"title": e["title"], "source": e["source"]} for e in entries]
                    if surv_src:
                        srcs.insert(0, surv_src)
                    show_sources(srcs)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": text, "sources": srcs}
                    )
                else:
                    st.error(info)
                    st.session_state.messages.pop()
