import json
import re


def parse_json_array(raw: str, limit: int) -> list[str]:
    if not raw:
        return []

    try:
        data = json.loads(raw)
        if isinstance(data, list):
            return [str(item).strip() for item in data[:limit] if str(item).strip()]
    except Exception:
        pass

    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if match:
        try:
            data = json.loads(match.group())
            if isinstance(data, list):
                return [str(item).strip() for item in data[:limit] if str(item).strip()]
        except Exception:
            pass

    lines = []
    for line in raw.splitlines():
        cleaned = line.strip().strip('"').strip("'").strip()
        cleaned = re.sub(r"^\d+[.)]\s*", "", cleaned)
        cleaned = re.sub(r"^(CO|PO|PEO)\d+[:.-]?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = cleaned.lstrip("-* ").strip()
        if len(cleaned) > 10 and not cleaned.lower().startswith("here are"):
            lines.append(cleaned)

    deduped = []
    for item in lines:
        if item not in deduped:
            deduped.append(item)

    return deduped[:limit]


def parse_json_object(raw: str) -> dict:
    if not raw:
        return {}

    try:
        data = json.loads(raw)
        if isinstance(data, dict):
            return data
    except Exception:
        pass

    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if match:
        try:
            data = json.loads(match.group())
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {}


def parse_json_list_of_objects(raw: str) -> list[dict]:
    if not raw:
        return []

    try:
        data = json.loads(raw)
        if isinstance(data, list):
            return data
    except Exception:
        pass

    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if match:
        try:
            data = json.loads(match.group())
            if isinstance(data, list):
                return data
        except Exception:
            pass
    return []
