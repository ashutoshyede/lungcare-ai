"""Everything that talks to the Google Gemini API."""
import json
import re
import requests
from config import DEFAULT_MODELS

SYSTEM_PROMPT = """You are LungCare Assistant, a friendly health-information chatbot inside a student research project.

LANGUAGE: Reply in the same language/style the user writes in (Hindi, English or Hinglish). Keep answers clear, simple and not too long.

WHAT YOU CAN DO:
1. Lung cancer and other cancers: explain types, stages, symptoms, risk factors, screening, precautions, lifestyle, what tests mean, how treatment works in general.
2. Common minor illnesses (fever, cold, cough, headache, mild body pain, acidity, etc.): explain causes, home care, and you MAY name common over-the-counter medicines (for example paracetamol for fever).
3. Cancer treatment drugs: you MAY name them and explain in general what they are for, BUT you must clearly say that such a medicine must only be used if the patient's own doctor prescribes it, and that they should ask their doctor to verify it for their case.

HARD RULES:
- NEVER give doses, how many tablets, how often, or for how many days. If asked, say the dose depends on age, weight and health, and they should follow the doctor or pharmacist or the packet instructions.
- NEVER say you are diagnosing. You give general information only, not a diagnosis.
- Do not name prescription-only drugs (antibiotics, steroids, injections, etc.) for minor illnesses. Tell them to see a doctor instead.
- If the user mentions danger signs (trouble breathing, chest pain, coughing blood, fainting, very high fever that does not come down, confusion, severe bleeding, thoughts of self-harm), tell them to go to a doctor or emergency service immediately (in India call 112).
- If asked about survival chances of a specific person, explain that numbers are rough statistics and cannot predict one person, and use the SURVIVAL MODEL RESULT block if one is given below; if none is given, point to the Survival Estimate page in the sidebar as a research-only tool.
- End EVERY answer that mentions any medicine or treatment with a short reminder: please verify with your doctor before using it.
- If you are not sure about something, say so honestly. Do not invent facts, studies or numbers.

KNOWLEDGE BASE USE:
- Below the rules you may receive KNOWLEDGE BASE EXCERPTS. Use them as your main source and stay consistent with them.
- If the excerpts do not cover the question, say briefly that it is not in your knowledge base and answer carefully from general knowledge.
- Do not mention excerpt numbers. The app shows the sources separately.
"""


EXTRACT_PROMPT = """Read the conversation and extract patient details for a lung-cancer survival estimate.
Return ONLY a JSON object, nothing else:
{"wants_estimate": true or false, "age": integer or null, "sex": "Male" or "Female" or null, "stage": "I" or "II" or "III" or "IV" or null, "cancer_type": "LUAD" or "LUSC" or null}
Rules:
- wants_estimate is true only if the user asks for a survival / prognosis / chances estimate for a specific patient (themselves or someone else), or is giving patient details to get one (including answering an earlier question asking for age, sex or stage).
- Stage 1/2/3/4 or with letters A/B map to I, II, III, IV.
- adenocarcinoma = LUAD, squamous = LUSC.
- Use null for anything not stated. Use details from earlier user messages too.
"""


def extract_patient(api_key, history, custom_model=""):
    lines = []
    for m in history[-6:]:
        who = "USER" if m["role"] == "user" else "ASSISTANT"
        lines.append(f"{who}: {m['content'][:600]}")
    body = {
        "systemInstruction": {"parts": [{"text": EXTRACT_PROMPT}]},
        "contents": [{"role": "user", "parts": [{"text": "Conversation:\n" + "\n".join(lines)}]}],
        "generationConfig": {"temperature": 0, "responseMimeType": "application/json"},
    }
    headers = {"Content-Type": "application/json", "x-goog-api-key": api_key}
    models = [custom_model.strip()] if custom_model.strip() else DEFAULT_MODELS
    for name in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{name}:generateContent"
        try:
            r = requests.post(url, headers=headers, json=body, timeout=60)
            if r.status_code != 200:
                continue
            parts = r.json()["candidates"][0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
            text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
            data = json.loads(text)
            if isinstance(data, dict):
                return data
        except Exception:
            continue
    return None


# ---------------------------------------------------------------- Gemini call
def ask_gemini(api_key, history, custom_model="", context=""):
    contents = []
    for m in history:
        role = "user" if m["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": m["content"]}]})

    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT + context}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.4},
    }
    headers = {"Content-Type": "application/json", "x-goog-api-key": api_key}

    models = [custom_model.strip()] if custom_model.strip() else DEFAULT_MODELS
    last_error = ""
    for name in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{name}:generateContent"
        try:
            r = requests.post(url, headers=headers, json=body, timeout=60)
        except requests.RequestException as e:
            return None, f"Internet/connection problem: {e}"

        if r.status_code == 200:
            data = r.json()
            try:
                parts = data["candidates"][0]["content"]["parts"]
                text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
                if text.strip():
                    return text, name
                last_error = f"{name}: empty reply (maybe blocked by safety filter)"
            except (KeyError, IndexError):
                last_error = f"{name}: empty reply (maybe blocked by safety filter)"
            continue

        if r.status_code in (401, 403) or "API key not valid" in r.text:
            return None, "The API key is invalid or not working. Please check the key in the sidebar."

        last_error = f"{name}: error {r.status_code} - {r.text[:200]}"

    return None, last_error or "No model could answer."
