import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "cox_baseline.joblib")

OLLAMA_DEFAULT_URL = "http://127.0.0.1:11434"
OLLAMA_DEFAULT_MODEL = "gemma3:4b"

LANGUAGES = ["Auto (same as my message)", "English", "Hindi (हिन्दी)", "Hinglish (Roman Hindi)"]
