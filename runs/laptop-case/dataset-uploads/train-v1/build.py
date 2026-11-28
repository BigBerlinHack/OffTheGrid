"""Build the iteration-1 training Dataset (local fix, logged in log.md).

train.jsonl = full-1's generated rows (system message stripped, the platform adds the frozen
              task_description itself) minus malformed rows and test-input duplicates
              + the 3 seed rows from root-frozen
test.jsonl  = root-frozen test.jsonl, unchanged (frozen)
config.yaml, job_description.json = root-frozen, unchanged

Run from runs/laptop-case: python3 -I dataset-uploads/train-v1/build.py
"""
import json, shutil
from pathlib import Path

KEYS = ["category", "urgency", "address", "people_count", "vulnerable_groups", "needs",
        "contact", "next_action", "follow_up_question", "language"]
OUT = Path("dataset-uploads/train-v1")
FROZEN = Path("dataset-uploads/root-frozen")
GEN = Path("synthetic-data-generation-train/full-1/output/new/train.jsonl")

def user_text(row):
    return next(m["content"] for m in row["messages"] if m["role"] == "user")

test_inputs = {user_text(json.loads(l)).strip() for l in open(FROZEN / "test.jsonl")}
kept, dropped = [], {"malformed": 0, "test duplicate": 0, "input duplicate": 0}
seen = set()
for line in open(GEN):
    row = json.loads(line)
    msgs = [m for m in row["messages"] if m["role"] != "system"]
    try:
        ans = json.loads(msgs[-1]["content"])
        ok = [m["role"] for m in msgs] == ["user", "assistant"] and list(ans) == KEYS
    except Exception:
        ok = False
    if not ok:
        dropped["malformed"] += 1; continue
    u = msgs[0]["content"].strip()
    if u in test_inputs:
        dropped["test duplicate"] += 1; continue
    if u in seen:
        dropped["input duplicate"] += 1; continue
    seen.add(u)
    kept.append({"messages": [{"role": m["role"], "content": m["content"]} for m in msgs]})

seeds = [json.loads(l) for l in open(FROZEN / "train.jsonl")]
with open(OUT / "train.jsonl", "w") as f:
    for r in kept + seeds:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
for name in ("test.jsonl", "config.yaml", "job_description.json"):
    shutil.copy(FROZEN / name, OUT / name)
total = sum(1 for _ in open(GEN))
print(f"generated {total}, kept {len(kept)}, dropped {dropped}, + {len(seeds)} seeds = {len(kept) + len(seeds)} train rows")
