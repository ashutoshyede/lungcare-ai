"""Cox survival model: loading, predictions, and the text the chatbot uses for survival questions."""
import re
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from config import MODEL_PATH

# Safe defaults, so other files can import these even if the model file fails to load.
stage_map = {}
max_t, min_t, per_year = 1.0, 0.0, 1.0

# ---------------------------------------------------------------- model loading
@st.cache_resource
def load_bundle():
    return joblib.load(MODEL_PATH)


# ---------------------------------------------------------------- survival engine (shared)
try:
    _b = load_bundle()
    imputer, scaler, model = _b["imputer"], _b["scaler"], _b["model"]
    features, stage_map = _b["features"], _b["stage_map"]
    _times = np.asarray(model.unique_times_, dtype=float)
    max_t, min_t = float(_times.max()), float(_times.min())
    per_year = 365.25 if max_t > 1000 else 1.0  # days vs years guess
    SURV_OK, SURV_ERR = True, ""
except Exception as _e:  # model file missing/broken: chatbot still works
    SURV_OK, SURV_ERR = False, str(_e)


def predict_curve(age, sex, stage, cancer_type):
    row = {
        "age": float(age),
        "stage": float(stage_map[stage]),
        "male": 1.0 if sex == "Male" else 0.0,
        "lusc": 1.0 if cancer_type.startswith("Squamous") else 0.0,
    }
    X = pd.DataFrame([row])[features]
    X = scaler.transform(imputer.transform(X))
    return model.predict_survival_function(X)[0]


def surv_at(fn, years):
    t = years * per_year
    if t < min_t:
        return 1.0
    return float(fn(min(t, max_t)))


SURV_TRIGGER = re.compile(
    r"(surviv|jee?y|jiy|bachn|bacheg|chance|prognos|estimate|andaz|umeed|life expect|kitne saal|how long"
    r"|जीवित|ज़िंदा|जिंदा|बचने|बचेगा|बचेंगे|कितने\s*साल|उम्मीद|अनुमान|सर्वाइवल)",
    re.I,
)


def survival_context(info):
    """Returns (context_text, source_dict_or_None, still_waiting_for_details)."""
    missing = []
    age = info.get("age")
    try:
        age = int(age)
        if not 18 <= age <= 100:
            raise ValueError
    except (TypeError, ValueError):
        age = None
        missing.append("age (years)")
    sex = info.get("sex") if info.get("sex") in ("Male", "Female") else None
    if not sex:
        missing.append("sex (male/female)")
    stage = info.get("stage") if info.get("stage") in stage_map else None
    if not stage:
        missing.append("stage (I, II, III or IV)")

    if missing:
        ctx = (
            "\n\nSURVIVAL MODEL: The user wants a survival estimate but these details are missing or invalid: "
            + ", ".join(missing)
            + ". Ask for ONLY these details in one short friendly message (cancer type adenocarcinoma/squamous is optional). "
            "Do NOT invent any survival numbers."
        )
        return ctx, None, True

    ctype = info.get("cancer_type")
    names = {"LUAD": "Adenocarcinoma (LUAD)", "LUSC": "Squamous cell (LUSC)"}
    types = [ctype] if ctype in names else ["LUAD", "LUSC"]
    lines = []
    for t in types:
        fn = predict_curve(age, sex, stage, names[t])
        vals = ", ".join(f"{y}-year {surv_at(fn, y) * 100:.0f}%" for y in (1, 3, 5))
        lines.append(f"- {names[t]}: {vals}")
    given = "cancer type given" if ctype in names else "cancer type NOT given, so both types are listed"
    ctx = (
        "\n\nSURVIVAL MODEL RESULT (computed by the app's Cox model; research only):\n"
        f"Patient: age {age}, {sex}, stage {stage} ({given}).\n"
        "Estimated survival probability:\n" + "\n".join(lines) + "\n"
        "INSTRUCTIONS: Show these numbers exactly as given (a small list or table). In simple words explain: "
        "they are rough group statistics from a model that uses only 4 inputs (age, stage, sex, cancer type); "
        "its test C-index was about 0.68 (moderate) and it is weaker for stage III-IV; it cannot predict one "
        "person's outcome; newer treatments may do better than these historical numbers. Do not add other numbers. "
        "Encourage discussing it with the treating oncologist."
    )
    src = {
        "title": "LungCare Cox survival model",
        "source": "Penalized Cox on TCGA-LUAD + TCGA-LUSC; test C-index about 0.68; research only",
    }
    return ctx, src, False
