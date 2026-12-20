"""Login and sign-up.
Real mode: Supabase Auth (needs SUPABASE_URL and SUPABASE_KEY in Streamlit secrets).
Demo mode: used when those secrets are missing. It accepts any valid-looking email, so it is NOT secure."""
import os
import re
import urllib.parse
from urllib.parse import urlparse
import requests
import streamlit as st


def _get(name):
    try:
        return st.secrets[name]
    except Exception:
        return os.environ.get(name, "")


def real_auth_ready():
    return bool(_get("SUPABASE_URL") and _get("SUPABASE_KEY"))


def _valid(email, password):
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email or ""):
        return "Please enter a valid email address."
    if len(password or "") < 6:
        return "Password must be at least 6 characters."
    return ""


def _base():
    u = urlparse(str(_get("SUPABASE_URL")).strip().strip('"').strip("'"))
    return f"{u.scheme}://{u.netloc}"  # keep only https://xxxx.supabase.co, drop any extra path


def _post(path, body):
    r = requests.post(_base() + path, headers={"apikey": _get("SUPABASE_KEY"), "Content-Type": "application/json"},
                      json=body, timeout=20)
    try:
        data = r.json() if r.content else {}
    except ValueError:
        data = {}
    if not isinstance(data, dict):
        data = {}
    return r.status_code, data


def _call(path, email, password):
    return _post(path, {"email": email, "password": password})


def _why(code, data, default):
    """Readable error: our text, plus the status code and whatever Supabase said."""
    said = data.get("msg") or data.get("error_description") or data.get("message") or data.get("error") or ""
    return f"{default} ({code}: {said})" if said else f"{default} (status code {code})"


def _start_session(email, data=None):
    st.session_state.user = {"email": email, "name": email.split("@")[0].replace(".", " ").title()}
    if data:
        st.session_state.user["id"] = (data.get("user") or {}).get("id")
        st.session_state.user["access_token"] = data.get("access_token")
        st.session_state.user["refresh_token"] = data.get("refresh_token")


def has_real_session():
    """True only for a real Supabase login (demo mode has no token)."""
    return bool((st.session_state.get("user") or {}).get("access_token"))


def refresh_session():
    """Get a new access token when the old one has expired. Returns True on success."""
    u = st.session_state.get("user") or {}
    if not u.get("refresh_token"):
        return False
    try:
        code, data = _post("/auth/v1/token?grant_type=refresh_token", {"refresh_token": u["refresh_token"]})
    except requests.RequestException:
        return False
    if code == 200 and data.get("access_token"):
        u["access_token"] = data["access_token"]
        u["refresh_token"] = data.get("refresh_token", u["refresh_token"])
        return True
    return False


def login(email, password):
    """Returns (ok, message)."""
    email = (email or "").strip().lower()
    err = _valid(email, password)
    if err:
        return False, err
    if not real_auth_ready():
        _start_session(email)
        return True, ""
    try:
        code, data = _call("/auth/v1/token?grant_type=password", email, password)
    except requests.RequestException:
        return False, "Could not reach the login service. Please try again."
    if code == 200 and data.get("access_token"):
        _start_session(email, data)
        return True, ""
    return False, _why(code, data, "Login failed. Check your email and password.")


def signup(email, password):
    """Returns (ok, message)."""
    email = (email or "").strip().lower()
    err = _valid(email, password)
    if err:
        return False, err
    if not real_auth_ready():
        _start_session(email)
        return True, ""
    try:
        code, data = _call("/auth/v1/signup", email, password)
    except requests.RequestException:
        return False, "Could not reach the sign-up service. Please try again."
    if code == 200:
        if data.get("access_token"):
            _start_session(email, data)
            return True, ""
        return False, "Account created. Check your email to confirm it, then log in."
    return False, _why(code, data, "Sign-up failed.")


def is_logged_in():
    return bool(st.session_state.get("user"))


def user_name():
    return (st.session_state.get("user") or {}).get("name", "there")


def logout():
    for k in ("user", "messages", "awaiting_patient", "surv_result", "_cookie_saved", "profile_export"):
        st.session_state.pop(k, None)
    st.session_state["no_restore"] = True
    st.session_state["_clear_cookie"] = True


# ---------------------------------------------------------------- stay signed in after a page refresh
# The refresh token is kept in a browser cookie (30 days). Logging out removes it.
COOKIE = "lc_rt"


def _js(code):
    st.html(f"<script>{code}</script>", unsafe_allow_javascript=True)


def save_cookie():
    rt = (st.session_state.get("user") or {}).get("refresh_token")
    if not rt or st.session_state.get("_cookie_saved") == rt:
        return
    safe = urllib.parse.quote(rt, safe="")
    _js("document.cookie = '" + COOKIE + "=" + safe + "; max-age=2592000; path=/; SameSite=Strict'"
        " + (location.protocol === 'https:' ? '; Secure' : '');")
    st.session_state["_cookie_saved"] = rt


def housekeeping():
    """Runs at the top of every page load: removes the cookie right after a logout."""
    if st.session_state.pop("_clear_cookie", False):
        _js("document.cookie = '" + COOKIE + "=; max-age=0; path=/';")


def try_restore():
    """If a valid cookie exists, sign the user in again without asking for the password."""
    if is_logged_in() or not real_auth_ready():
        return
    if st.session_state.get("no_restore") or st.session_state.get("restore_tried"):
        return
    st.session_state["restore_tried"] = True
    raw = st.context.cookies.get(COOKIE)
    if not raw:
        return
    try:
        code, data = _post("/auth/v1/token?grant_type=refresh_token", {"refresh_token": urllib.parse.unquote(raw)})
    except requests.RequestException:
        return
    email = (data.get("user") or {}).get("email")
    if code == 200 and data.get("access_token") and email:
        _start_session(email, data)
