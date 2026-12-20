"""System status checks (shown in the sidebar)."""
import requests
import auth
import llm
from knowledge import KB
from survival import SURV_OK, SURV_ERR


def run_checks(ollama_url, model):
    """Returns a list of (name, ok, detail). ok is True, False, or None (not applicable)."""
    out = [("Survival model", SURV_OK, "loaded" if SURV_OK else (SURV_ERR or "not loaded")[:90]),
           ("Knowledge base", len(KB) > 0, f"{len(KB)} entries")]

    models = llm.list_models(ollama_url)
    if models is None:
        out.append(("Ollama", False, "not reachable"))
    else:
        have = any(m == model or m.split(":")[0] == str(model).split(":")[0] for m in models)
        out.append(("Ollama", have, f"running, model '{model}' " + ("installed" if have else "NOT installed")))

    if not auth.real_auth_ready():
        out.append(("Supabase", None, "demo mode (not configured)"))
    else:
        try:
            r = requests.get(auth._base() + "/auth/v1/settings", headers={"apikey": auth._get("SUPABASE_KEY")}, timeout=6)
            out.append(("Supabase", r.status_code == 200, "reachable" if r.status_code == 200 else f"error {r.status_code}"))
        except requests.RequestException:
            out.append(("Supabase", False, "not reachable"))
    return out
