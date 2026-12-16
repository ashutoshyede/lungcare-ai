"""Login and sign-up.
Real mode: Supabase Auth (needs SUPABASE_URL and SUPABASE_KEY in Streamlit secrets).
Demo mode: used when those secrets are missing. It accepts any valid-looking email, so it is NOT secure."""
import os
import re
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
    for k in ("user", "messages", "awaiting_patient"):
        st.session_state.pop(k, None)
