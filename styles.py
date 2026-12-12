"""Look and feel. Colors: teal #0F766E, green #16A34A, mint #F0FDFA, white, ink #1F2937, blue #075985."""
import streamlit as st

CSS = """
<style>
.stApp {background: #F0FDFA;}
.block-container {padding-top: 1.2rem; padding-bottom: 7rem; max-width: 760px;}
h1, h2, h3 {color: #0F766E; font-weight: 800;}
a {color: #075985;}

/* hero card */
.hero {background: linear-gradient(135deg, #0F766E 0%, #14B8A6 100%); border-radius: 24px;
       padding: 24px 26px; margin-bottom: 16px; box-shadow: 0 10px 26px rgba(15,118,110,0.28);}
.hero h1 {color: #FFFFFF; margin: 0; font-size: 1.9rem;}
.hero p {color: rgba(255,255,255,0.92); margin: 6px 0 0 0; font-size: 1rem;}
.hero .badge {display: inline-block; background: #16A34A; color: #FFFFFF; border-radius: 999px;
              padding: 3px 12px; font-size: 0.75rem; font-weight: 700; margin-bottom: 10px;}

/* white cards: bordered containers, forms, expanders, metrics */
div[data-testid="stVerticalBlockBorderWrapper"] {background: #FFFFFF; border-radius: 20px;
       border: 1px solid rgba(15,118,110,0.15); box-shadow: 0 4px 18px rgba(15,118,110,0.08);}
div[data-testid="stMetric"] {background: #FFFFFF; border-radius: 18px; padding: 14px 16px;
       border: 1px solid rgba(15,118,110,0.15); border-left: 6px solid #16A34A;
       box-shadow: 0 4px 14px rgba(15,118,110,0.08);}
div[data-testid="stMetricValue"] {color: #0F766E; font-weight: 800; font-size: 2rem;}

/* top navigation pills */
div[data-testid="stMain"] div[role="radiogroup"] {gap: 8px; flex-wrap: wrap;}
div[data-testid="stMain"] div[role="radiogroup"] label {background: #FFFFFF; border-radius: 999px;
       padding: 8px 18px; border: 1.5px solid rgba(15,118,110,0.25); cursor: pointer;}
div[data-testid="stMain"] div[role="radiogroup"] label > div:first-child {display: none;}
div[data-testid="stMain"] div[role="radiogroup"] label p {font-weight: 700; margin: 0; color: #0F766E;}
div[data-testid="stMain"] div[role="radiogroup"] label:has(input:checked) {background: #0F766E; border-color: #0F766E;}
div[data-testid="stMain"] div[role="radiogroup"] label:has(input:checked) p {color: #FFFFFF;}

/* chat */
div[data-testid="stChatMessage"] {background: #FFFFFF; border-radius: 18px; padding: 12px 16px;
       border: 1px solid rgba(15,118,110,0.12); margin-bottom: 10px;}
div[data-testid="stChatInput"] {border-radius: 18px;}

/* buttons and inputs */
div.stButton > button, div[data-testid="stFormSubmitButton"] > button {border-radius: 14px; font-weight: 700;
       padding: 0.6rem 1.2rem; border: 1.5px solid #0F766E; color: #0F766E; background: #FFFFFF;}
div.stButton > button[kind="primary"], div[data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"] {
       background: #0F766E; color: #FFFFFF; border: none;}
div.stButton > button[kind="primary"]:hover {background: #16A34A;}
input, textarea, div[data-baseweb="select"] > div {border-radius: 12px !important;}
section[data-testid="stSidebar"] {background: #FFFFFF;}
</style>
"""


def apply_styles():
    st.markdown(CSS, unsafe_allow_html=True)


def hero(title, subtitle, badge=""):
    badge_html = f'<span class="badge">{badge}</span><br>' if badge else ""
    st.markdown(f'<div class="hero">{badge_html}<h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)
