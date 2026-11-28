"""Count and sanity-check laptop-case rows: python3 -I check_rows.py <file.jsonl> [--show N]"""
import json, sys, re, collections

KEYS = ["category", "urgency", "address", "people_count", "vulnerable_groups", "needs",
        "contact", "next_action", "follow_up_question", "language"]
path = sys.argv[1]
show = int(sys.argv[sys.argv.index("--show") + 1]) if "--show" in sys.argv else 0

rows, bad = [], []
for i, line in enumerate(open(path)):
    r = json.loads(line)
    msgs = r.get("messages") or []
    user = next((m["content"] for m in msgs if m["role"] == "user"), r.get("question", ""))
    ans = next((m["content"] for m in msgs if m["role"] == "assistant"), r.get("answer", ""))
    try:
        a = json.loads(ans)
    except Exception:
        bad.append((i, "json does not parse")); continue
    probs = []
    if list(a) != KEYS: probs.append(f"keys {list(a)}")
    if a.get("next_action") == "dispatch_now" and not a.get("address"): probs.append("dispatch_now w/o address")
    if a.get("next_action") == "dispatch_now" and a.get("address") and not re.search(r"\d", a["address"]):
        probs.append("dispatch_now, address has no number")
    if (a.get("next_action") == "ask_followup") != (a.get("follow_up_question") is not None): probs.append("follow_up mismatch")
    norm = lambda s: re.sub(r"[\W_]+", "", (s or "").lower())
    for k in ("address", "contact"):
        if a.get(k) and norm(a[k]) not in norm(user): probs.append(f"{k} not copied verbatim: {a[k]!r}")
    if re.search(r"\b(critical|kritisch|urgency|dringlichkeit)\b", user, re.I): probs.append("message may name urgency")
    if probs: bad.append((i, "; ".join(probs)))
    rows.append((i, user, a))

n = len(rows)
print(f"{path}: {n} parsed rows, {len(bad)} flagged")
for k in ("category", "urgency", "next_action", "language"):
    c = collections.Counter(a.get(k) for _, _, a in rows)
    print(f"  {k}: " + ", ".join(f"{v} {c[v]} ({100*c[v]/max(n,1):.0f}%)" for v in sorted(c, key=lambda x: -c[x])))
print(f"  address null: {sum(a.get('address') is None for _,_,a in rows)} · contact null: {sum(a.get('contact') is None for _,_,a in rows)}")
lens = sorted(len(u) for _, u, _ in rows)
if lens: print(f"  message chars: min {lens[0]}, median {lens[n//2]}, max {lens[-1]}")
for i, why in bad: print(f"  FLAG row {i}: {why}")
for i, u, a in rows[:show]:
    print(f"\n--- row {i}\n{u}\n{json.dumps(a, ensure_ascii=False)}")
