"""Keyword/regex baseline for the results table ("Why not regex?").

Deliberately simple and honest: German + English keyword lists, a street regex, a phone regex.
predict_label(text) -> urgency label; predict_case(text) -> the 10-key JSON case.
"""
import re

KW = {
    "critical": [
        r"bewusstlos", r"atmet nicht", r"keine luft", r"brustschmerz", r"herzinfarkt", r"blutet stark",
        r"starke blutung", r"feuer", r"brand", r"brennt", r"gas(geruch)?\b", r"riecht nach gas",
        r"sauerstoff", r"beatmung", r"dialyse", r"akku", r"wasser steigt", r"eingeschlossen",
        r"unconscious", r"not breathing", r"can'?t breathe", r"chest pain", r"heart attack",
        r"bleeding", r"\bfire\b", r"smoke", r"smell(s)? (of )?gas", r"\bgas\b", r"oxygen", r"ventilator",
        r"dialysis", r"battery", r"water rising", r"trapped",
    ],
    "high": [
        r"macht nicht (mehr )?auf", r"nicht erreichbar", r"nicht gesehen", r"seit gestern", r"allein",
        r"rollstuhl", r"bettlägerig", r"kommt nicht (die treppe )?runter", r"insulin", r"kühl",
        r"baby", r"säugling", r"vermisst", r"kind weg",
        r"not answering", r"unreachable", r"haven'?t seen", r"not seen", r"alone", r"wheelchair",
        r"bedridden", r"can'?t (get|come) down", r"can'?t leave", r"insulin", r"fridge", r"baby",
        r"infant", r"missing", r"lost (my|our) (child|kid|son|daughter)",
    ],
    "medium": [
        r"wasser\b", r"essen", r"lebensmittel", r"notunterkunft", r"wärmestube", r"heizung", r"kalt",
        r"aufladen", r"laden", r"kerzen", r"transport", r"baum", r"umgestürzt", r"stromleitung",
        r"water", r"food", r"shelter", r"heating", r"cold", r"charge", r"charging", r"candles",
        r"transport", r"tree", r"power line",
    ],
}
CATEGORY_KW = [
    ("power_dependent_device", r"sauerstoff|beatmung|dialyse|oxygen|ventilator|dialysis"),
    ("medical_emergency", r"bewusstlos|atmet nicht|brustschmerz|blutet|unconscious|not breathing|chest pain|bleeding|gestürzt|fell"),
    ("evacuation_help", r"rollstuhl|bettlägerig|treppe|kommt nicht raus|wheelchair|bedridden|stairs|can'?t leave"),
    ("hazard", r"gas|feuer|brand|wasser (kommt|im keller|steigt)|baum|stromleitung|fire|smoke|flood|tree|power line"),
    ("missing_person", r"vermisst|kind weg|missing|lost (my|our)"),
    ("vulnerable_person", r"macht nicht auf|nicht erreichbar|nicht gesehen|allein|not answering|unreachable|not seen|alone"),
    ("shelter", r"notunterkunft|wärmestube|heizung|schlafen|shelter|heating|somewhere to (go|stay)|where can we go"),
    ("supplies", r"wasser|essen|lebensmittel|kerzen|laden|insulin|water|food|candles|charg|formula|insulin"),
    ("information", r"\bwann\b|\bwo\b|\bwie\b|when|where|how|\?"),
]
GROUPS = [
    ("elderly", r"\b(8\d|9\d|7\d)\b|alte[rn]?\b|oma|opa|senior|elderly|old (man|woman|lady)|grandm|grandf"),
    ("child", r"kind|baby|säugling|monate alt|child|kid|baby|infant|month old"),
    ("disabled", r"rollstuhl|behindert|wheelchair|disabled|blind"),
    ("pregnant", r"schwanger|pregnant"),
    ("medical_device", r"sauerstoff|beatmung|dialyse|oxygen|ventilator|dialysis"),
]
STREET = re.compile(
    r"\b([A-ZÄÖÜa-zäöüß][\wäöüß.-]*(?:stra(?:ß|ss)e|str\.|damm|allee|weg|platz|ring|gasse|ufer|chaussee)"
    r"(?:\s+\d+\s?[a-zA-Z]?)?(?:,\s*\d+\.\s*OG|,\s*EG)?)", re.I)
PHONE = re.compile(r"(?:\+49\s?|0)1\d{2}[\s/-]?\d{3,4}[\s-]?\d{3,5}|\b0\d{2,4}[\s/-]\d{4,8}\b")
DE_WORDS = re.compile(r"\b(und|der|die|das|ist|nicht|bitte|meine?|wir|seit|kein|noch|hilfe)\b", re.I)


def predict_label(text):
    t = text.lower()
    for level in ("critical", "high", "medium"):
        if any(re.search(p, t) for p in KW[level]):
            return level
    return "low"


def predict_case(text):
    t = text.lower()
    urgency = predict_label(text)
    category = next((c for c, p in CATEGORY_KW if re.search(p, t)), "other")
    m = STREET.search(text)
    address = m.group(1).strip() if m else None
    p = PHONE.search(text)
    contact = p.group(0).strip() if p else None
    has_number = bool(address and re.search(r"\d", address))
    if urgency in ("critical", "high") and category not in ("shelter", "supplies"):
        next_action = "dispatch_now" if has_number else "ask_followup"
    elif category in ("shelter", "supplies"):
        next_action = "refer_to_resource"
    else:
        next_action = "info_only"
    language = "de" if len(DE_WORDS.findall(text)) >= 2 or re.search(r"[äöüß]", text) else "en"
    follow = None
    if next_action == "ask_followup":
        follow = "Wie lautet die genaue Adresse?" if language == "de" else "What is the exact address?"
    return {
        "category": category, "urgency": urgency, "address": address, "people_count": None,
        "vulnerable_groups": [g for g, pat in GROUPS if re.search(pat, t)], "needs": [],
        "contact": contact, "next_action": next_action, "follow_up_question": follow,
        "language": language,
    }
