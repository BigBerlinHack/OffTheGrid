import json
import re

KEYS = "category urgency address people_count vulnerable_groups needs contact next_action follow_up_question language".split()
ENUMS = {
    "category": "medical_emergency power_dependent_device vulnerable_person evacuation_help shelter supplies hazard missing_person information other".split(),
    "urgency": "critical high medium low".split(),
    "next_action": "dispatch_now ask_followup refer_to_resource info_only".split(),
    "language": ["de", "en"],
}
GROUPS = "elderly child disabled pregnant medical_device".split()


def clean(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    return re.sub(r"^```(?:json)?\s*|\s*```$", "", text).strip()


def validate(case):
    if not isinstance(case, dict) or set(case) != set(KEYS):
        raise ValueError("fields")
    for key, choices in ENUMS.items():
        if case[key] not in choices:
            raise ValueError(key)
    for key in ("address", "contact", "follow_up_question"):
        if case[key] is not None and not isinstance(case[key], str):
            raise ValueError(key)
    if case["people_count"] is not None and type(case["people_count"]) is not int:
        raise ValueError("people_count")
    groups = case["vulnerable_groups"]
    if not isinstance(groups, list) or any(v not in GROUPS for v in groups):
        raise ValueError("vulnerable_groups")
    needs = case["needs"]
    if not isinstance(needs, list) or not 1 <= len(needs) <= 3 or not all(isinstance(v, str) and v.strip() for v in needs):
        raise ValueError("needs")
    return {k: case[k] for k in KEYS}


def span(message, value):
    chars = [(c.lower(), i) for i, c in enumerate(message) if c.isalnum()]
    needle = "".join(c.lower() for c in value if c.isalnum())
    start = "".join(c for c, _ in chars).find(needle)
    if needle and start >= 0:
        return [chars[start][1], chars[start + len(needle) - 1][1] + 1]


def exact(address):
    street = re.split(r"[,;\n]", address or "")[0].strip()
    return bool(re.search(r"[^\W\d_]", street) and re.search(r"(?:^\d{1,4}[a-z]?\s+(?=[^\W\d_])|\s\d{1,4}[a-z]?(?:[-/]\d+[a-z]?)?$)", street, re.I))


def guard(case, message):
    case = validate(case)
    held = case["next_action"] == "dispatch_now" and not exact(case["address"])
    if held:
        case["next_action"] = "ask_followup"
        if not case["follow_up_question"]:
            case["follow_up_question"] = "Wie lautet die genaue Adresse?" if case["language"] == "de" else "What is the exact address?"
    spans = {k: span(message, case[k]) for k in ("address", "contact") if case[k] is not None}
    return case, {"held": held, "spans": spans, "unverified": [k for k,v in spans.items() if v is None]}
