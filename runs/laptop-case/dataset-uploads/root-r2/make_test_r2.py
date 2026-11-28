"""root-r2 test.jsonl = root-r1 test.jsonl with labels corrected to the round-2 rules (team-approved 2026-11-28).
Rule letters: A address words/language/two numbers · B missing vs vulnerable · C people_count null · D elderly/disabled · F refer_to_resource needs no address · G missing person address = last seen."""
import json, sys
src, dst = sys.argv[1], sys.argv[2]
VP = {"category": "vulnerable_person"}
def vg(add=(), rm=()):
    return lambda a: {"vulnerable_groups": [g for g in a["vulnerable_groups"] if g not in rm] + [g for g in add if g not in a["vulnerable_groups"]]}
REFER = {"next_action": "refer_to_resource", "follow_up_question": None}
FIX = {
  # B: adult at a known home who can't be reached -> vulnerable_person
  9: [VP], 14: [VP], 22: [VP], 81: [VP], 115: [VP], 117: [VP],
  # G: missing person address = last seen, null if unknown
  8: [{"address": None, "next_action": "ask_followup", "follow_up_question": "Wo wurde Ihr Sohn zuletzt gesehen?"}],
  84: [{"address": "Ecke Eschenring"}, vg(rm=["elderly"])],
  116: [{"address": None, "follow_up_question": "Wo hat der Schulbus Ihren Sohn zuletzt abgesetzt?"}],
  118: [{"address": None, "next_action": "ask_followup", "follow_up_question": "Wie lautet die Adresse der Freundin, zu der Ihre Tochter gelaufen ist?"}],
  # C: people_count null for information questions and hazards where no one needs help
  **{i: [{"people_count": None}] for i in (40, 41, 42, 43, 69, 70, 71, 112, 120, 121)},
  # D: elderly needs an age 65+ or an 'old' word; disabled = cannot walk/leave without help, wheelchair/walker, bedridden, dementia
  12: [vg(rm=["elderly"])], 16: [vg(rm=["elderly"])], 46: [vg(rm=["elderly"])], 107: [vg(rm=["elderly"])],
  39: [vg(add=["disabled"])], 53: [vg(add=["disabled"])], 72: [vg(add=["disabled"])], 98: [vg(add=["disabled"])],
  125: [vg(add=["disabled"])], 127: [vg(add=["disabled"])],
  83: [vg(rm=["disabled"])],   # 'etwas verwirrt' is not dementia; stays missing_person (not at home, whereabouts unknown)
  # A: message's own words; keep both house numbers
  17: [{"address": "Lindenhofallee 27, 4th floor"}],
  18: [{"address": "Ahornweg 9 or 11, second floor"}],
  130: [{"address": "Kastanienallee 3 oder 5"}],
  # F: refer_to_resource needs no address
  34: [REFER], 61: [REFER], 105: [REFER],
  67: [{"people_count": None}, REFER],   # complaint/information: C and F
}
out, n = [], 0
for i, line in enumerate(open(src)):
    m = json.loads(line)["messages"]; a = json.loads(m[1]["content"])
    if i in FIX:
        before = dict(a)
        for f in FIX[i]: a.update(f(a) if callable(f) else f)
        diff = {k: (before[k], a[k]) for k in a if before[k] != a[k]}
        assert diff, f"row {i}: no change"; n += 1
        print(f"row {i}: " + "; ".join(f"{k}: {b!r} -> {v!r}" for k, (b, v) in diff.items()))
    m[1]["content"] = json.dumps(a, ensure_ascii=False)
    out.append({"messages": m})
with open(dst, "w") as f:
    for r in out: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{len(out)} rows written, {n} corrected")
