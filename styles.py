"""Look and feel. Brand colors: teal #0F766E, green #16A34A, blue #075985.
Light and dark colour sets are switched by the browser or Streamlit theme (prefers-color-scheme)."""
import streamlit as st

CSS = """
<style>
/*VARS*/

.block-container {padding-top: 1.2rem; padding-bottom: 7rem; max-width: 760px;}
h1, h2, h3 {color: var(--brand); font-weight: 800;}
a {color: var(--link); text-decoration: none;}
header[data-testid="stHeader"] {background: transparent;}

/* hero card */
.hero {background: linear-gradient(135deg, #0F766E 0%, #14B8A6 100%); border-radius: 24px;
       padding: 24px 26px; margin-bottom: 16px; box-shadow: 0 10px 26px var(--shadow);}
.hero h1 {color: #FFFFFF; margin: 0; font-size: 1.9rem;}
.hero p {color: rgba(255,255,255,0.92); margin: 6px 0 0 0; font-size: 1rem;}
.hero .badge {display: inline-block; background: #16A34A; color: #FFFFFF; border-radius: 999px;
              padding: 3px 12px; font-size: 0.75rem; font-weight: 700; margin-bottom: 10px;}

/* cards */
div[data-testid="stVerticalBlockBorderWrapper"] {background: var(--card); border-radius: 20px;
       border: 1px solid var(--border); box-shadow: 0 4px 18px var(--shadow);}
div[data-testid="stMetric"] {background: var(--card); border-radius: 18px; padding: 14px 16px;
       border: 1px solid var(--border); border-left: 6px solid var(--accent); box-shadow: 0 4px 14px var(--shadow);}
div[data-testid="stMetricValue"] {color: var(--brand); font-weight: 800; font-size: 2rem;}
div[data-testid="stExpander"] {background: var(--card); border-radius: 16px; border: 1px solid var(--border);}
div[data-testid="stAlert"] {border-radius: 16px;}

/* navigation: three comfortable rounded buttons in a row */
div[data-testid="stElementContainer"]:has(> div[data-testid="stRadio"]) {width: 100% !important;}
div[data-testid="stRadio"] {width: 100%;}
div[data-testid="stRadioGroup"] {display: flex !important; flex-wrap: nowrap !important; gap: 10px; width: 100% !important;}
div[data-testid="stRadioGroup"] > div {flex: 1 1 0 !important; min-width: 0; margin: 0 !important;}
div[data-testid="stRadioGroup"] label[data-testid="stRadioOption"] {width: 100%; justify-content: center;
       background: var(--pill-bg); border-radius: 16px; padding: 12px 8px; min-height: 52px;
       border: 1.5px solid var(--border); cursor: pointer; box-shadow: 0 3px 10px var(--shadow);
       box-sizing: border-box;}
div[data-testid="stRadioGroup"] label[data-testid="stRadioOption"] > div {justify-content: center; width: 100%;}
div[data-testid="stRadioGroup"] label[data-testid="stRadioOption"] > div > div:first-child {display: none;}
div[data-testid="stRadioGroup"] label[data-testid="stRadioOption"] p {font-weight: 700; font-size: 1rem; white-space: nowrap;
       margin: 0; color: var(--pill-ink) !important; text-align: center;}
div[data-testid="stRadioGroup"] > div[data-selected="true"] label[data-testid="stRadioOption"] {
       background: var(--pill-on-bg); border-color: var(--pill-on-bg);}
div[data-testid="stRadioGroup"] > div[data-selected="true"] label[data-testid="stRadioOption"] p {
       color: var(--pill-on-ink) !important;}

/* chat */
div[data-testid="stChatMessage"] {background: var(--card); border-radius: 18px; padding: 12px 16px;
       border: 1px solid var(--border); margin-bottom: 10px;}
div[data-testid="stChatInput"] {border-radius: 18px;}

/* buttons and inputs */
div.stButton > button, div[data-testid="stFormSubmitButton"] > button {border-radius: 14px; font-weight: 700;
       padding: 0.6rem 1.2rem; border: 1.5px solid var(--brand); color: var(--brand); background: var(--card);}
div.stButton > button[kind="primary"], div[data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"] {
       background: #0F766E; color: #FFFFFF; border: none;}
div.stButton > button[kind="primary"] {
       background: linear-gradient(135deg, #0F766E 0%, #16A34A 100%); color: #FFFFFF; border: none;
       min-height: 64px; font-size: 1.25rem; font-weight: 800; letter-spacing: 0.6px;
       border-radius: 18px; box-shadow: 0 8px 22px var(--shadow); transition: transform .15s ease, box-shadow .15s ease;}
div.stButton > button[kind="primary"] p {font-size: 1.25rem; font-weight: 800; color: #FFFFFF !important;}
div.stButton > button[kind="primary"]:hover {background: linear-gradient(135deg, #16A34A 0%, #0F766E 100%);
       transform: translateY(-2px); box-shadow: 0 12px 28px var(--shadow);}
/* survival numbers: bigger and bolder */
div[data-testid="stMetricValue"] {font-size: 2.6rem !important; font-weight: 900 !important; letter-spacing: -0.5px;}
div[data-testid="stMetricLabel"] p {font-weight: 700; font-size: 1rem; text-transform: uppercase; letter-spacing: 0.8px;}
input, textarea, div[data-baseweb="select"] > div {border-radius: 12px !important;}

/* age slider */
div[data-testid="stSlider"] {padding-top: 4px;}
div[data-testid="stSlider"] [data-baseweb="slider"] > div > div {height: 8px; border-radius: 8px;}
div[data-testid="stSlider"] div[role="slider"] {background: #0F766E; height: 26px; width: 26px;
       box-shadow: 0 2px 8px var(--shadow);}
div[data-testid="stSlider"] [data-testid="stSliderThumbValue"] {color: var(--brand); font-weight: 800;}
</style>
"""


LIGHT = """:root {--bg:#F0FDFA; --card:#FFFFFF; --ink:#1F2937; --muted:#6B7280; --brand:#0F766E; --accent:#16A34A;
  --link:#075985; --border:rgba(15,118,110,0.18); --shadow:rgba(15,118,110,0.10);
  --pill-bg:#FFFFFF; --pill-ink:#0F766E; --pill-on-bg:#0F766E; --pill-on-ink:#FFFFFF;}"""
DARK = """:root {--bg:#0B1B1A; --card:#12302D; --ink:#E5F4F1; --muted:#9DB8B3; --brand:#2DD4BF; --accent:#4ADE80;
  --link:#7DD3FC; --border:rgba(45,212,191,0.28); --shadow:rgba(0,0,0,0.35);
  --pill-bg:#12302D; --pill-ink:#99F6E4; --pill-on-bg:#14B8A6; --pill-on-ink:#06201D;}"""


def _theme_is_dark():
    try:
        return st.context.theme.type == "dark"
    except Exception:
        return False


def apply_styles():
    st.markdown(CSS.replace("/*VARS*/", DARK if _theme_is_dark() else LIGHT), unsafe_allow_html=True)


def hero(title, subtitle, badge=""):
    badge_html = f'<span class="badge">{badge}</span><br>' if badge else ""
    st.markdown(f'<div class="hero">{badge_html}<h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)
