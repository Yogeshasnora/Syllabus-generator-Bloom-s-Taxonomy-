import re
import sys

import requests

from syllabus_generator.config import MODEL, OLLAMA_TAGS_URL, OLLAMA_URL, NUM_PREDICT, REQUEST_TIMEOUT


def query_ollama(prompt: str, system: str = "") -> str:
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "system": system,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": NUM_PREDICT,
        },
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        result = response.json()
        text = result.get("response", "")
        return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    except requests.exceptions.ConnectionError:
        print("\nERROR: Cannot connect to Ollama.")
        print("Make sure Ollama is running with: ollama serve")
        print(f"Make sure the model is pulled with: ollama pull {MODEL}")
        sys.exit(1)
    except Exception as exc:
        print(f"\nERROR querying Ollama: {exc}")
        return ""


def check_ollama_connection() -> bool:
    try:
        response = requests.get(OLLAMA_TAGS_URL, timeout=5)
        response.raise_for_status()
        models = [model["name"] for model in response.json().get("models", [])]
        return any(name.startswith(MODEL.split(":")[0]) for name in models)
    except Exception:
        return False
