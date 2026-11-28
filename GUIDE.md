# Off the Grid: run guide for Claude Code

Unzip this folder into the hackathon repo root (next to `hackathon.md`). Each step has a
**prompt to paste into Claude Code** and a **gate** to check before moving on. Claude Code runs
the platform with the distil-cli skill and the hackathon skill; these files give it your spec so
it doesn't have to re-derive it.

## What changed from the playbook (decide in 2 minutes, before round 1)

Baked into `datasets/*/job_description.json` so teacher round 1 isn't spent finding them. Each
fixes a case where the playbook rules gave two valid answers, which the judge would score as a miss:

1. **Category tie-break order** (medical → device → evacuation → hazard → missing → vulnerable →
   shelter → supplies → information → other). `vulnerable_person` is narrowed to "needs a welfare
   check", so seed 2 (family with baby) stays `shelter`. Cold medicine is `supplies`.
2. **Missing child / missing elderly or disabled person → high** (A and B). The playbook gave no urgency for it.
3. **next_action gaps:** a street without a house number → `ask_followup`; medium hazard outside → `info_only`;
   `refer_to_resource` applies at any urgency (matches seed 2).
4. **Small conventions:** address keeps the floor ("3. OG"); the writer counts in people_count only if they need
   help; mixed language → majority; "when unsure, choose the higher level" now also in A.
5. **B:** "Judge the situation, not the tone" (your two hard-case mutators test exactly this).
6. **Config:** `learning_rate: 0.0002`. YAML reads `2e-4` as a *string*, not a number.
7. **Metric is not a config key.** The platform returns every metric. For teacher-written test sets its
   default headline is `llm-as-a-judge-reference-free`, which ignores your rubric's references.
   **Read `llm-as-a-judge` for A and `binary` for B.**

If round 1 scores worse than expected, the playbook's original wording is round "0" to compare against.

---

## Saturday

### 0. Setup (terminal, 10 min)
```bash
distil --version || curl -fsSL https://cli-assets.distillabs.ai/install.sh | sh
distil update && distil auth && distil skill install && distil billing balance
brew install llama.cpp
```
Post your account email in #general on the distil labs Slack for the $150.

### 1. Root Dataset for A
> Let's start. Our use case is in `off-the-grid/use-case.md`. The root Dataset for workstream A is
> `off-the-grid/datasets/laptop-case/` (job_description.json, config.yaml, train.jsonl with our 3 seed
> rows). Use these files as written; don't rewrite the task description. We have no data, so we'll
> generate the test set. Weekend budget: $___. Start the run log.

**Gate:** upload succeeded; the run log has the budget and the two "skipped for speed" notes.

### 2. Test set for A (smoke, then ~130 rows)
> Generate the A test set: smoke first, then about 130 rows into the test split. It must cover every
> category and both languages, with critical cases and missing-address cases weighted up. Then show me
> 20 rows: 8 critical, 5 with no address, the rest mixed. For each, show the message and the JSON on one screen.

**Gate (read together, fix in place):** sounds like a real person at an info point · urgency follows the
definitions (oxygen/ventilator/gas indoors/trapped = critical) · address copied verbatim, never "completed"
· no `dispatch_now` with null address · no message names its own urgency · roughly 1/3 English.

### 3. Teacher round 1 (both runs at once, ~5 min, <$2)
> Run teacher round 1: two teacher evaluations on the A test set in parallel. Report the mean and the gap of
> the **llm-as-a-judge** (reference-based) score. Download the teacher predictions and run
> `python3 off-the-grid/tools/score_triage.py <run-dir> --mode case --backend file --predictions <preds>`
> for critical-case recall and the costly-mistake counts. Then list every wrong answer, sorted into the
> four buckets from hackathon.md (missing convention / hard case / test label wrong / style).

**Gate:** add a rule only for "missing convention" items. Rounds 2–3 only if the mean moves by more than the
noise. **Keep the best round, not the last**, then freeze prompt, judge and test set.

### 4. Smoke 128 train rows, check the mix
> Smoke 128 train rows for A. Count incident, scenario and language against the test set, and show me 5
> rows: one oxygen, one gas, one with no address, one English, one information question.

**Gate:** mix within a few points of the test set; fix `target_distribution` if not. Answers obey the frozen rules.

### 5. Generate 1,500 and train two sizes
> Price 1,500 train rows with --dry-run and tell me the price. Then generate them. When done, train
> Qwen3.5-4B (`config.yaml`) and Qwen3.5-2B (`config-2b.yaml`) in parallel on that same Dataset. Also get
> the untrained base model's score for the results table.

Start this **before lunch**. 2B ≈ 30 min, 4B ≈ 50 min.

### 6. Workstream B (only once A is training)
> Now workstream B: root Dataset `off-the-grid/datasets/phone-urgency/`, same flow. Generate a 120-row test
> set (show me 15 notes, including the "alarming but harmless" and "calm but critical" cases), one teacher
> round with 2 runs (read the **binary** score), smoke 128 and check the case mix, generate 1,500, train
> Qwen3-0.6B and score the untrained 0.6B too.

### 7. Meanwhile: app skeleton (teammate)
Build against a stub that returns the seed JSON. Triage logic must validate the 10 keys and enums,
and must refuse `dispatch_now` when address is null. The model is never trusted blindly.

### 8. Evening: local serving dry run (A iteration 1)
> Download A's best iteration-1 model and run the local-serving steps from hackathon.md (merge, convert,
> Q4_K_M, llama-server on 8080). Then run
> `python3 off-the-grid/tools/score_triage.py <dataset-dir> --mode case --show-misses`
> and compare with the platform score.

For B: same, but `Q8_0` and serve on 8081 (`--mode label --port 8081`). Then load the Q8_0 GGUF into
PocketPal with **temperature 0**, the **exact B system prompt**, and **thinking off**. Qwen3's template
thinks by default and our model was trained without thinking. If the first output starts with
`<think>`, thinking is still on.

Regex baseline for the table: `python3 off-the-grid/tools/score_triage.py <dataset-dir> --mode case --backend regex` (and `--mode label`).

### 9. Before leaving
> Run error analysis on the best A student. Show me the biggest failure mode and whether the teacher gets
> those rows right. Propose one change, smoke it, and start the top-up (300–700 rows) and training overnight.

## Sunday

- **Iterate (one change each):** student wrong where the teacher is right → +300–700 rows on a new
  weighted mutator value. Bad habit → generation prompt + validator together. Teacher wrong too → stop, or one size up.
- **B:** one top-up only if critical-case recall is weak.
- **Stop** when the student matches the teacher within the noise, or two iterations don't improve.
- Final A model through merge, convert, serve (~10 min); final B onto the phone.
- Results table: platform `llm-as-a-judge` / `binary` as **Score**; `score_triage.py` for **critical-case
  recall** and speed (`median latency`). Pick demo messages from rows both models got right, plus 2 spares.
- Rehearse with Wi-Fi off; models served before going on stage.

## What `score_triage.py` reports

| Number | Meaning |
|---|---|
| CRITICAL-CASE RECALL | critical rows the model also called critical (costly mistake 1) |
| over-triage | non-critical rows called critical (the "flooding dispatch" question) |
| invented address / contact | predicted value not found in the message (costly mistake 2) |
| dispatch_now w/o addr | costly mistake 3 |
| exact-field score (8) | local check on the 8 fields needing no judge; not the headline score |
