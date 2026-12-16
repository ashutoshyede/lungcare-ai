"""Medicine page: cancer details and the medicine timetable (entered from the doctor's prescription)."""
import datetime as dt
from zoneinfo import ZoneInfo
import streamlit as st
import auth
import db

CANCER_TYPES = ["Adenocarcinoma (LUAD)", "Squamous cell (LUSC)", "Small cell lung cancer", "Other / not sure"]
STAGES = ["I", "II", "III", "IV", "Not sure"]
TIMES = [f"{h:02d}:{m:02d}" for h in range(5, 24) for m in (0, 30)]


def _today():
    return dt.datetime.now(ZoneInfo("Asia/Kolkata")).date()


def _date(value):
    return dt.date.fromisoformat(value) if value else None


def _profile_section():
    with st.container(border=True):
        st.subheader("🩺 My cancer details")
        p = db.get_profile()
        with st.form("profile_form"):
            name = st.text_input("Full name", value=p.get("full_name") or "")
            c1, c2 = st.columns(2)
            ct = p.get("cancer_type")
            cancer = c1.selectbox("Cancer type", CANCER_TYPES, index=CANCER_TYPES.index(ct) if ct in CANCER_TYPES else 3)
            sg = p.get("stage")
            stage = c2.selectbox("Stage", STAGES, index=STAGES.index(sg) if sg in STAGES else 4)
            c3, c4 = st.columns(2)
            diag = c3.date_input("Diagnosis date", value=_date(p.get("diagnosis_date")), max_value=_today(),
                                 min_value=dt.date(1990, 1, 1))
            doctor = c4.text_input("Treating doctor", value=p.get("doctor_name") or "")
            notes = st.text_area("Treatment plan or notes (from your doctor)", value=p.get("notes") or "", height=100)
            saved = st.form_submit_button("Save details", type="primary", width="stretch")
        if saved:
            db.save_profile({"full_name": name.strip(), "cancer_type": cancer, "stage": stage,
                             "diagnosis_date": diag.isoformat() if diag else None,
                             "doctor_name": doctor.strip(), "notes": notes.strip()})
            st.success("Details saved.")


def _timetable(meds):
    today = _today()
    rows = []
    for m in meds:
        if not m.get("active"):
            continue
        start, end = _date(m.get("start_date")), _date(m.get("end_date"))
        if (start and today < start) or (end and today > end):
            continue
        for t in m.get("times") or []:
            rows.append({"Time": t, "Medicine": m["name"], "As written by your doctor": m.get("instructions") or ""})
    rows.sort(key=lambda r: r["Time"])
    with st.container(border=True):
        st.subheader("⏰ Today's timetable")
        if rows:
            st.dataframe(rows, hide_index=True, width="stretch")
        else:
            st.write("Nothing scheduled for today. Add a medicine below.")
        st.caption("This is a timetable only. Phone reminders are not available yet.")


def _add_section():
    with st.container(border=True):
        st.subheader("➕ Add a medicine")
        st.caption("Enter only what your doctor prescribed. The app never suggests a medicine or a dose.")
        with st.form("add_med", clear_on_submit=True):
            name = st.text_input("Medicine name (as on the prescription)")
            instr = st.text_input("Doctor's instructions (for example: after food)")
            times = st.multiselect("Times of day", TIMES)
            c1, c2 = st.columns(2)
            start = c1.date_input("Start date", value=_today())
            end = c2.date_input("End date (optional)", value=None)
            add = st.form_submit_button("Add medicine", type="primary", width="stretch")
        if add:
            if not name.strip():
                st.error("Please enter the medicine name.")
            elif not times:
                st.error("Please choose at least one time.")
            elif end and start and end < start:
                st.error("The end date cannot be before the start date.")
            else:
                db.add_medicine({"name": name.strip(), "instructions": instr.strip(), "times": sorted(times),
                                 "start_date": start.isoformat() if start else None,
                                 "end_date": end.isoformat() if end else None})
                st.success("Medicine added.")
                st.rerun()


def _list_section(meds):
    with st.container(border=True):
        st.subheader("💊 My medicines")
        if not meds:
            st.write("No medicines added yet.")
        for m in meds:
            c1, c2, c3 = st.columns([5, 2, 2])
            state = "" if m.get("active") else "  (paused)"
            c1.markdown(f"**{m['name']}**{state}  \n{', '.join(m.get('times') or [])}"
                        + (f"  \n_{m['instructions']}_" if m.get("instructions") else ""))
            if c2.button("Resume" if not m.get("active") else "Pause", key=f"tg_{m['id']}"):
                db.update_medicine(m["id"], {"active": not m.get("active")})
                st.rerun()
            if c3.button("Delete", key=f"del_{m['id']}"):
                db.delete_medicine(m["id"])
                st.rerun()


def show():
    if not auth.has_real_session():
        with st.container(border=True):
            st.subheader("💊 My medicines")
            st.info("Saving medicines needs a real account. Log out, then sign up or log in with a real account.")
        return
    try:
        _profile_section()
        meds = db.list_medicines()
        _timetable(meds)
        _add_section()
        _list_section(meds)
    except db.DBError as e:
        st.error(str(e))
        st.caption("If this keeps happening, log out and log in again.")
