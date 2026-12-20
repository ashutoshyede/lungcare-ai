"""Database access (Supabase REST). Every call runs as the logged-in user, so the row-level
security rules we created make sure each patient only sees their own rows."""
import datetime as dt
import requests
import streamlit as st
import auth


class DBError(Exception):
    pass


def _req(method, table, params=None, body=None, prefer=None, _retry=True):
    u = st.session_state.get("user") or {}
    headers = {"apikey": auth._get("SUPABASE_KEY"), "Authorization": f"Bearer {u.get('access_token', '')}",
               "Content-Type": "application/json"}
    if prefer:
        headers["Prefer"] = prefer
    try:
        r = requests.request(method, f"{auth._base()}/rest/v1/{table}", headers=headers,
                             params=params, json=body, timeout=20)
    except requests.RequestException:
        raise DBError("Could not reach the database. Please try again.")
    if r.status_code == 401 and _retry and auth.refresh_session():
        return _req(method, table, params, body, prefer, _retry=False)
    if r.status_code >= 400:
        try:
            said = (r.json() or {}).get("message", "")
        except ValueError:
            said = ""
        raise DBError(f"Database error ({r.status_code}): {said}" if said else f"Database error ({r.status_code})")
    return r.json() if r.content else None


def get_profile():
    rows = _req("GET", "patient_profile", params={"select": "*"})
    return rows[0] if rows else {}


def save_profile(fields):
    uid = (st.session_state.get("user") or {}).get("id")
    row = {**fields, "user_id": uid, "updated_at": dt.datetime.now(dt.timezone.utc).isoformat()}
    _req("POST", "patient_profile", body=row, prefer="resolution=merge-duplicates,return=minimal")


def list_medicines():
    return _req("GET", "medicines", params={"select": "*", "order": "created_at.asc"}) or []


def add_medicine(row):
    _req("POST", "medicines", body=row, prefer="return=minimal")


def update_medicine(med_id, fields):
    _req("PATCH", "medicines", params={"id": f"eq.{med_id}"}, body=fields, prefer="return=minimal")


def delete_medicine(med_id):
    _req("DELETE", "medicines", params={"id": f"eq.{med_id}"}, prefer="return=minimal")


# ---------------------------------------------------------------- survival history
def add_estimate(row):
    _req("POST", "survival_history", body=row, prefer="return=minimal")


def list_estimates():
    return _req("GET", "survival_history", params={"select": "*", "order": "created_at.asc"}) or []


def delete_estimates():
    _req("DELETE", "survival_history", params={"id": "not.is.null"}, prefer="return=minimal")


# ---------------------------------------------------------------- export and delete account
def _clean(row):
    """Leave out internal database ids, so the file only holds things the user can read."""
    return {k: v for k, v in row.items() if k not in ("id", "user_id", "updated_at")}


def export_all():
    u = st.session_state.get("user") or {}
    return {
        "exported_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "account_email": u.get("email"),
        "cancer_details": _clean(get_profile()),
        "medicines": [_clean(m) for m in list_medicines()],
        "saved_survival_estimates": [_clean(e) for e in list_estimates()],
    }


def delete_account():
    """Deletes the logged-in user's account and, by cascade, all their data."""
    _req("POST", "rpc/delete_my_account", body={})
