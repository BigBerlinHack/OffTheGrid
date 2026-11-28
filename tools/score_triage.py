"""Score Off the Grid models locally: critical-case recall and the costly mistakes.

Works on a Dataset dir with job_description.json and test.jsonl (messages format).

  # laptop model (A), served by llama-server on :8080
  python3 tools/score_triage.py datasets/laptop-case --mode case
  # phone model (B), same thing on another port
  python3 tools/score_triage.py datasets/phone-urgency --mode label --port 8081
  # regex/keyword baseline for the results table (no server needed)
  python3 tools/score_triage.py datasets/laptop-case --mode case --backend regex
  # predictions downloaded from the platform (teacher eval or trained student), no server
  python3 tools/score_triage.py <run-dir> --mode case --backend file --predictions preds.jsonl
    preds.jsonl: one line per test row, in test order. Each line is a JSON string, or an
    object with the model output under "prediction" (or "output", "generated", "answer").
    If objects carry the input under "input" or "question", rows are matched by input instead.

What it reports
  both modes : urgency accuracy, critical-case recall (the number we report), over-triage
               (non-critical called critical), confusion matrix, median latency
  case mode  : JSON parse failures, invented address, invented contact,
               dispatch_now without address, and an exact-field score over the 8 fields
               that need no judge (needs and follow_up_question are left to the platform judge)

The platform judge score stays the headline "Score"; this script adds the numbers the
platform does not compute. Standard library only.
"""
import argparse
import json
import re
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from regex_baseline import predict_case, predict_label  # noqa: E402

LEVELS = ["critical", "high", "medium", "low"]
EXACT_FIELDS = ["category", "urgency", "address", "people_count", "vulnerable_groups",
                "contact", "next_action", "language"]


def norm(s):
    return re.sub(r"[\W_]+", "", str(s).lower()) if s is not None else None


def clean(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text).strip()
    return text


def ask_server(port, system, user, max_tokens):
    body = json.dumps({"model": "local", "temperature": 0, "max_tokens": max_tokens,
                       "messages": [{"role": "system", "content": system},
                                    {"role": "user", "content": user}]}).encode()
    req = urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions", body,
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def field_match(k, p, r):
    if k in ("address", "contact"):
        return norm(p) == norm(r)
    if k == "vulnerable_groups":
        return set(p or []) == set(r or [])
    return p == r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset_dir")
    ap.add_argument("--mode", choices=["case", "label"], required=True)
    ap.add_argument("--backend", choices=["server", "regex", "file"], default="server")
    ap.add_argument("--port", default="8080")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--max-tokens", type=int, default=400)
    ap.add_argument("--test-file", default="test.jsonl")
    ap.add_argument("--predictions", help="JSONL of model outputs for --backend file")
    ap.add_argument("--out", help="write every prediction to this JSONL file")
    ap.add_argument("--show-misses", action="store_true", help="print under-triaged critical rows")
    a = ap.parse_args()

    root = Path(a.dataset_dir)
    system = json.load(open(root / "job_description.json"))["task_description"]
    rows = [json.loads(l) for l in open(root / a.test_file) if l.strip()][:a.limit]

    file_preds, by_input = [], {}
    if a.backend == "file":
        for l in open(a.predictions):
            if not l.strip():
                continue
            o = json.loads(l)
            if isinstance(o, dict):
                out_ = next((o[k] for k in ("prediction", "output", "generated", "answer") if k in o), None)
                if out_ is None:
                    sys.exit(f"no prediction field in: {list(o)}")
                key = o.get("input") or o.get("question")
                if key:
                    by_input[key.strip()] = out_
                file_preds.append(out_)
            else:
                file_preds.append(o)
        if not by_input and len(file_preds) < len(rows):
            sys.exit(f"{len(file_preds)} predictions for {len(rows)} test rows")

    conf = Counter()            # (ref_urgency, pred_urgency)
    field_hits = Counter()
    parse_fail = invented_addr = invented_contact = dispatch_no_addr = 0
    times, misses, out = [], [], []

    for i, r in enumerate(rows):
        user = r["messages"][0]["content"]
        ref_raw = r["messages"][-1]["content"].strip()
        t = time.time()
        if a.backend == "file":
            raw = by_input.get(user.strip()) if by_input else file_preds[i]
            raw = raw if isinstance(raw, str) else json.dumps(raw)
            raw = raw or ""
        elif a.backend == "regex":
            raw = json.dumps(predict_case(user)) if a.mode == "case" else predict_label(user)
        else:
            raw = ask_server(a.port, system, user, a.max_tokens)
        times.append(time.time() - t)
        raw = clean(raw)

        if a.mode == "label":
            ref_u, pred_u = ref_raw.lower(), raw.lower().strip(" .")
            pred_u = pred_u if pred_u in LEVELS else "invalid"
        else:
            ref = json.loads(ref_raw)
            ref_u = ref["urgency"]
            try:
                pred = json.loads(raw)
                assert isinstance(pred, dict)
            except Exception:
                parse_fail += 1
                pred = {}
            pred_u = pred.get("urgency", "invalid")
            for k in EXACT_FIELDS:
                field_hits[k] += field_match(k, pred.get(k), ref.get(k))
            nu = norm(user)
            if pred.get("address") and norm(pred["address"]) not in nu:
                invented_addr += 1
            if pred.get("contact") and norm(pred["contact"]) not in nu:
                invented_contact += 1
            if pred.get("next_action") == "dispatch_now" and not pred.get("address"):
                dispatch_no_addr += 1

        conf[(ref_u, pred_u)] += 1
        if ref_u == "critical" and pred_u != "critical":
            misses.append((user, pred_u))
        out.append({"input": user, "reference": ref_raw, "prediction": raw})

    n = len(rows)
    n_crit = sum(v for (rr, _), v in conf.items() if rr == "critical")
    hit_crit = conf[("critical", "critical")]
    n_noncrit = n - n_crit
    over = sum(v for (rr, pp), v in conf.items() if rr != "critical" and pp == "critical")
    acc = sum(v for (rr, pp), v in conf.items() if rr == pp)

    print(f"\n{root.name} | mode={a.mode} backend={a.backend} | {n} rows")
    print(f"urgency accuracy        {acc}/{n} = {acc / n:.3f}")
    if n_crit:
        print(f"CRITICAL-CASE RECALL    {hit_crit}/{n_crit} = {hit_crit / n_crit:.3f}")
    if n_noncrit:
        print(f"over-triage (->crit)    {over}/{n_noncrit} = {over / n_noncrit:.3f}")
    if a.mode == "case":
        exact = sum(field_hits.values()) / (n * len(EXACT_FIELDS))
        print(f"exact-field score (8)   {exact:.3f}   "
              + " ".join(f"{k}={field_hits[k] / n:.2f}" for k in EXACT_FIELDS))
        print(f"JSON parse failures     {parse_fail}")
        print(f"invented address        {invented_addr}")
        print(f"invented contact        {invented_contact}")
        print(f"dispatch_now w/o addr   {dispatch_no_addr}")
    print(f"median latency          {sorted(times)[n // 2] * 1000:.0f} ms")

    preds = LEVELS + (["invalid"] if any(p == "invalid" for _, p in conf) else [])
    print("\nconfusion (rows = reference, cols = predicted)")
    print("            " + "".join(f"{p:>9}" for p in preds))
    for rr in LEVELS:
        print(f"{rr:>10}  " + "".join(f"{conf[(rr, p)]:>9}" for p in preds))

    if a.show_misses and misses:
        print("\nunder-triaged critical rows:")
        for u, p in misses:
            print(f"  [{p}] {u[:160]}")
    if a.out:
        Path(a.out).write_text("\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n")
        print(f"\npredictions written to {a.out}")


if __name__ == "__main__":
    main()
