"""Survival Estimate page."""
import numpy as np
import pandas as pd
import streamlit as st
import survival
from survival import SURV_OK, SURV_ERR, predict_curve, surv_at


def show():
    if not SURV_OK:
        st.error(f"Could not load the survival model: {SURV_ERR}")
        st.stop()

    st.subheader("Patient details")
    c1, c2 = st.columns(2)
    with c1:
        age = st.number_input("Age (years)", min_value=18, max_value=100, value=65)
        sex = st.selectbox("Sex", ["Male", "Female"])
    with c2:
        stage = st.selectbox("Stage", ["I", "II", "III", "IV"])
        cancer_type = st.selectbox("Cancer type", ["Adenocarcinoma (LUAD)", "Squamous cell (LUSC)"])

    if st.button("Estimate survival", type="primary"):
        fn = predict_curve(age, sex, stage, cancer_type)

        st.subheader("Estimated survival probability")
        m1, m2, m3 = st.columns(3)
        for col, yrs in zip((m1, m2, m3), (1, 3, 5)):
            col.metric(f"{yrs}-year", f"{surv_at(fn, yrs) * 100:.0f}%")

        xs_years = np.linspace(0, min(10.0, survival.max_t / survival.per_year), 60)
        ys = [surv_at(fn, y) for y in xs_years]
        chart = pd.DataFrame({"Years": xs_years, "Survival probability": ys}).set_index("Years")
        st.line_chart(chart)

        st.subheader("Same patient, different stages")
        rows = []
        for s in ["I", "II", "III", "IV"]:
            f2 = predict_curve(age, sex, s, cancer_type)
            rows.append(
                {
                    "Stage": s,
                    "1-year": f"{surv_at(f2, 1) * 100:.0f}%",
                    "3-year": f"{surv_at(f2, 3) * 100:.0f}%",
                    "5-year": f"{surv_at(f2, 5) * 100:.0f}%",
                }
            )
        st.table(pd.DataFrame(rows).set_index("Stage"))

        st.info(
            "This model uses only 4 inputs (age, stage, sex and cancer type), so it gives a very "
            "rough estimate and cannot predict the outcome for one person. The model is weaker for "
            "stage III-IV. Its C-index on the test data was 0.68 (moderate). "
            "For research only."
        )
