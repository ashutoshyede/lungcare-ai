"""Everything that talks to a local Ollama server (no internet, no API key)."""
import json
import re
import requests
from config import OLLAMA_DEFAULT_URL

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
- The conversation may be in English, Hindi (Devanagari) or Hinglish. पुरुष/आदमी/मर्द = Male, महिला/औरत = Female.
"""



# ---------------------------------------------------------------- safety nets for small local models
DOSE_RE = re.compile(
    r"\b\d+(?:[.,]\d+)?\s*(?:mg|mcg|µg|ml|gm|g|iu|units?|tablets?|tabs?|capsules?|caps?|drops?|sachets?|goli|goliyan)\b"
    r"|\b(?:once|twice|thrice)\s+(?:a\s+|per\s+)?(?:day|daily)\b|\b\d+\s*times?\s+(?:a|per)\s+day\b"
    r"|\bdin\s*(?:mein|me)\s*(?:\d+|ek|do|teen)\s*baar\b|\b\d+\s*din\s*tak\b"
    r"|\b(?:ek|do|teen|char|paanch)\s+(?:goli|goliyan|tablet|capsule)\b"
    r"|(?:एक|दो|तीन|चार|पांच)\s*(?:गोली|गोलियां|गोलियाँ|टैबलेट|कैप्सूल)"
    r"|\d+\s*(?:मि\.?\s?ग्रा\.?|मिलीग्राम|मिली|गोली|गोलियां|गोलियाँ|टैबलेट|कैप्सूल|बूँद|बूंद|चम्मच)"
    r"|दिन\s*में\s*(?:\d+|एक|दो|तीन|चार)\s*बार|\d+\s*(?:दिन|दिनों)\s*तक",
    re.I)
DANGER_RE = re.compile(
    r"cough(?:ing)?\s+(?:up\s+)?blood|blood\s+in\s+(?:my\s+)?(?:cough|sputum|spit)|khoon|"
    r"(?:cannot|can't|can not|trouble|difficulty|hard)\s+(?:to\s+)?breath|saans\s+(?:nahi|lene)|"
    r"chest\s+pain|seene\s+(?:me|mein)\s+dard|faint|unconscious|behosh|suicid|kill\s+myself|end\s+my\s+life|"
    r"severe\s+bleeding|"
    r"खांसी\s*(?:में|मे)\s*खून|खून\s*(?:की\s*)?(?:उल्टी|आ)|(?:सांस|साँस)\s*(?:नहीं|लेने\s*में)|"
    r"सीने\s*(?:में|मे)\s*(?:तेज़\s*|तेज\s*)?दर्द|बेहोश|आत्महत्या|मरना\s*चाहता", re.I)
DANGER_NOTE = ("⚠️ These can be danger signs. Please see a doctor or go to an emergency service **now** "
               "(in India call **112**). Do not wait for a chatbot answer.\n\n"
               "⚠️ ये खतरे के संकेत हो सकते हैं। कृपया अभी डॉक्टर को दिखाएँ या आपातकालीन सेवा पर जाएँ "
               "(भारत में **112** पर कॉल करें)। चैटबॉट के जवाब का इंतज़ार न करें।")
DEVANAGARI = re.compile(r"[\u0900-\u097F]")

LANGUAGE_NOTES = {
    "English": "\n\nLANGUAGE OVERRIDE: Reply only in simple English, whatever language the user writes in.",
    "Hindi": ("\n\nLANGUAGE OVERRIDE: Reply only in simple Hindi written in Devanagari script (हिन्दी), "
              "whatever language the user writes in. Use short, easy sentences. You may keep medical terms in "
              "English inside brackets when that helps."),
    "Hinglish": ("\n\nLANGUAGE OVERRIDE: Reply only in Hindi written in Roman (English) letters, the way people "
                 "text each other (Hinglish), whatever language the user writes in. Use short, easy sentences."),
}


def language_note(language):
    for key, note in LANGUAGE_NOTES.items():
        if str(language or "").startswith(key):
            return note
    return ""


def strip_doses(text):
    """Remove sentences that look like a dose. Small models sometimes ignore the no-dose rule."""
    kept, removed = [], False
    for line in text.split("\n"):
        parts = re.split(r"(?<=[.!?।])\s+", line)
        good = [p for p in parts if not DOSE_RE.search(p)]
        if len(good) != len(parts):
            removed = True
        kept.append(" ".join(good))
    out = "\n".join(kept).strip()
    if removed:
        if DEVANAGARI.search(out):
            out += ("\n\n_खुराक की जानकारी जानबूझकर हटाई गई है। सही खुराक उम्र, वज़न और सेहत पर निर्भर करती है, "
                    "इसलिए कृपया अपने डॉक्टर या फार्मासिस्ट की सलाह मानें।_")
        else:
            out += ("\n\n_Dose details were removed on purpose. The right dose depends on age, weight and health, "
                    "so please follow your doctor's or pharmacist's instructions._")
    return out


# ---------------------------------------------------------------- Ollama calls
def _base(url):
    return (url or OLLAMA_DEFAULT_URL).strip().rstrip("/")


def list_models(url=""):
    """Names of installed models, or None if Ollama is not reachable."""
    try:
        r = requests.get(_base(url) + "/api/tags", timeout=5)
        r.raise_for_status()
        return [m["name"] for m in r.json().get("models", [])]
    except Exception:
        return None


def _chat(url, model, messages, fmt=None, temperature=0.4):
    """Returns (text, error)."""
    body = {"model": model, "messages": messages, "stream": False, "options": {"temperature": temperature}}
    if fmt:
        body["format"] = fmt
    try:
        r = requests.post(_base(url) + "/api/chat", json=body, timeout=300)
    except requests.exceptions.ConnectionError:
        return None, "Ollama is not running. Open the Ollama app (or run `ollama serve`) and try again."
    except requests.RequestException as e:
        return None, f"Could not talk to Ollama: {e}"
    if r.status_code == 404:
        return None, f"The model '{model}' is not installed. Run this in a terminal: ollama pull {model}"
    if r.status_code != 200:
        return None, f"Ollama error {r.status_code}: {r.text[:200]}"
    text = (r.json().get("message") or {}).get("content", "")
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    return (text, "") if text else (None, "The model gave an empty reply. Try again or pick another model.")


def extract_patient(history, model, url=""):
    lines = []
    for m in history[-6:]:
        who = "USER" if m["role"] == "user" else "ASSISTANT"
        lines.append(f"{who}: {m['content'][:600]}")
    messages = [{"role": "system", "content": EXTRACT_PROMPT},
                {"role": "user", "content": "Conversation:\n" + "\n".join(lines)}]
    text, _ = _chat(url, model, messages, fmt="json", temperature=0)
    if not text:
        return None
    try:
        text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
        data = json.loads(text)
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def ask_llm(history, model, context="", url="", language="Auto"):
    """Returns (reply, model) on success or (None, error message)."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT + language_note(language) + context}]
    for m in history:
        messages.append({"role": "user" if m["role"] == "user" else "assistant", "content": m["content"]})
    text, err = _chat(url, model, messages)
    if not text:
        return None, err
    return strip_doses(text), model
