"""Survival Estimate page."""
import numpy as np
import pandas as pd
import streamlit as st
import survival
import auth
import db
from survival import SURV_OK, SURV_ERR, predict_curve, surv_at


def show():
    if not SURV_OK:
        st.error(f"Could not load the survival model: {SURV_ERR}")
        st.stop()

    st.subheader("Patient details")
    if "age_num" not in st.session_state:
        st.session_state.age_num = 65
        st.session_state.age_sld = 65

    def _num_changed():
        st.session_state.age_sld = st.session_state.age_num

    def _sld_changed():
        st.session_state.age_num = st.session_state.age_sld

    st.number_input("Age (years)", min_value=18, max_value=100, step=1, key="age_num", on_change=_num_changed)
    st.slider("Drag to change age", min_value=18, max_value=100, key="age_sld", on_change=_sld_changed,
              label_visibility="collapsed")
    age = st.session_state.age_num

    c1, c2, c3 = st.columns(3)
    sex = c1.selectbox("Sex", ["Male", "Female"])
    stage = c2.selectbox("Stage", ["I", "II", "III", "IV"])
    cancer_type = c3.selectbox("Cancer type", ["Adenocarcinoma (LUAD)", "Squamous cell (LUSC)"])

    if st.button("Estimate survival  →", type="primary", width="stretch"):
        fn = predict_curve(age, sex, stage, cancer_type)
        st.session_state.surv_result = {"age": int(age), "sex": sex, "stage": stage, "cancer_type": cancer_type,
                                        "p1": surv_at(fn, 1), "p3": surv_at(fn, 3), "p5": surv_at(fn, 5)}

    r = st.session_state.get("surv_result")
    if r:
        _show_result(r)
    _show_history()


def _show_result(r):
    age, sex, stage, cancer_type = r["age"], r["sex"], r["stage"], r["cancer_type"]
    fn = predict_curve(age, sex, stage, cancer_type)

    st.subheader("Estimated survival probability")
    st.caption(f"For: age {age}, {sex}, stage {stage}, {cancer_type}")
    m1, m2, m3 = st.columns(3)
    for col, yrs in zip((m1, m2, m3), (1, 3, 5)):
        col.metric(f"{yrs}-year", f"{surv_at(fn, yrs) * 100:.0f}%")

    if auth.has_real_session():
        if st.button("💾 Save this estimate to my history"):
            try:
                db.add_estimate({"age": age, "sex": sex, "stage": stage, "cancer_type": cancer_type,
                                 "p1": round(r["p1"] * 100, 1), "p3": round(r["p3"] * 100, 1),
                                 "p5": round(r["p5"] * 100, 1)})
                st.success("Saved. You can see it under My saved estimates below.")
            except db.DBError as e:
                st.error(str(e))

    xs_years = np.linspace(0, min(10.0, survival.max_t / survival.per_year), 60)
    ys = [surv_at(fn, y) for y in xs_years]
    chart = pd.DataFrame({"Years": xs_years, "Survival probability": ys}).set_index("Years")
    st.line_chart(chart)

    st.subheader("Same patient, different stages")
    rows = []
    for s in ["I", "II", "III", "IV"]:
        f2 = predict_curve(age, sex, s, cancer_type)
        rows.append({"Stage": s, "1-year": f"{surv_at(f2, 1) * 100:.0f}%",
                     "3-year": f"{surv_at(f2, 3) * 100:.0f}%", "5-year": f"{surv_at(f2, 5) * 100:.0f}%"})
    st.table(pd.DataFrame(rows).set_index("Stage"))

    st.info(
        "This model uses only 4 inputs (age, stage, sex and cancer type), so it gives a very "
        "rough estimate and cannot predict the outcome for one person. The model is weaker for "
        "stage III-IV. Its C-index on the test data was 0.68 (moderate). "
        "For research only."
    )


def _show_history():
    with st.container(border=True):
        st.subheader("🗂️ My saved estimates")
        if not auth.has_real_session():
            st.write("Log in with a real account to save estimates and see how they change over time.")
            return
        try:
            rows = db.list_estimates()
        except db.DBError as e:
            st.error(str(e))
            return
        if not rows:
            st.write("Nothing saved yet. Make an estimate above and press Save.")
            return
        df = pd.DataFrame(rows)
        df["When"] = pd.to_datetime(df["created_at"]).dt.tz_convert("Asia/Kolkata").dt.strftime("%d %b %Y %H:%M")
        for c in ("p1", "p3", "p5"):
            df[c] = df[c].astype(float)
        if len(df) >= 2:
            st.line_chart(df.set_index("When")[["p1", "p3", "p5"]].rename(
                columns={"p1": "1-year %", "p3": "3-year %", "p5": "5-year %"}))
            st.caption("Each point is the model's estimate for the details entered at that time. "
                       "A change comes from changed inputs (for example age or stage), not from a measurement of health.")
        show = df[["When", "age", "sex", "stage", "cancer_type", "p1", "p3", "p5"]].rename(
            columns={"age": "Age", "sex": "Sex", "stage": "Stage", "cancer_type": "Cancer type",
                     "p1": "1-yr %", "p3": "3-yr %", "p5": "5-yr %"})
        st.dataframe(show.iloc[::-1], hide_index=True, width="stretch")
        if st.button("Clear my saved estimates"):
            try:
                db.delete_estimates()
                st.rerun()
            except db.DBError as e:
                st.error(str(e))
