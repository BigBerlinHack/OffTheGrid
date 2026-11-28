# Off the Grid

Small language models that triage requests for help at an emergency info point during a
large-scale incident (blackout, flood, storm, evacuation, heatwave), and keep working when the
network and the cloud are gone. Everything runs offline, on a laptop and a phone.

Built at the distil labs hackathon (Berlin, 28–29 Nov 2026): a large teacher model writes the
training data on the [distil labs](https://www.distillabs.ai) platform, and a small student
learns the task well enough to match the teacher.

## Two models, one urgency scale

| | A: laptop case extractor | B: phone urgency classifier |
|---|---|---|
| Who uses it | volunteers at the info point desk | door-to-door helpers in the field |
| Input | one request, German or English, often short, panicked, misspelled or incomplete | one short field note, usually under 20 words |
| Output | one JSON case with 10 keys: `category`, `urgency`, `address`, `people_count`, `vulnerable_groups`, `needs`, `contact`, `next_action`, `follow_up_question`, `language` | one label: `critical`, `high`, `medium` or `low` |
| Student | Qwen3.5-4B and Qwen3.5-2B (trained in parallel) | Qwen3-0.6B (or Qwen3.5-0.8B), Q8_0 on the phone |
| Score | `llm-as-a-judge` (reference-based, field by field) | `binary` |
| Dataset | [`datasets/laptop-case/`](datasets/laptop-case/) | [`datasets/phone-urgency/`](datasets/phone-urgency/) |

Example (A):

> Meine Mutter, 82, Teltower Damm 14, 3. OG, hängt am Sauerstoffgerät, Akku hält noch ca. 2 Stunden. Bitte schnell! Ich bin unter 0171 2345678 erreichbar.

```json
{"category": "power_dependent_device", "urgency": "critical", "address": "Teltower Damm 14, 3. OG",
 "people_count": 1, "vulnerable_groups": ["elderly", "medical_device"],
 "needs": ["power for oxygen concentrator"], "contact": "0171 2345678",
 "next_action": "dispatch_now", "follow_up_question": null, "language": "de"}
```

The mistakes that matter most: missing a critical case, inventing an address or phone number,
and sending someone (`dispatch_now`) without an address. The app never trusts the model
blindly: it validates every key and refuses `dispatch_now` when the address is null.

## Repository layout

```
use-case.md          the task, examples, costly mistakes (what both models must do)
GUIDE.md             step-by-step run guide for the weekend, with the prompts we used
datasets/            root Datasets as written: job_description.json, config.yaml, 3 seed rows
runs/laptop-case/    everything workstream A did on the platform
  log.md             the run log: every job id, price, score and decision
  dataset-uploads/   each Dataset uploaded, incl. root-frozen (the frozen prompt and test set)
  synthetic-data-generation-*/, teacher-evaluation/   one folder per job: input/, output/, run.md
app/                 the volunteer desk web app (offline, Python standard library); see app/README.md
tools/               score_triage.py (local scoring, costly-mistake counts), regex_baseline.py
codex-app-prompt.md  the prompt the app was built from
```

## Run the app

Python 3.10 or later, from the repo root. Open http://127.0.0.1:8000.

```sh
python3 app/server.py --stub                 # no model: the five sample messages work exactly
```

With the trained model, served locally by llama.cpp:

```sh
llama-server -m my-model.gguf --jinja --port 8080 --chat-template-kwargs '{"enable_thinking": false}'
python3 app/server.py --model-url http://127.0.0.1:8080
```

The app sends the exact frozen system prompt from
`runs/laptop-case/dataset-uploads/root-frozen/job_description.json`. Tests:
`python3 -m unittest discover -s app`. Demo script and details: [`app/README.md`](app/README.md).

## Score a model locally

```sh
python3 tools/score_triage.py <dataset-dir> --mode case --show-misses          # model A on :8080
python3 tools/score_triage.py <dataset-dir> --mode label --port 8081           # model B on :8081
python3 tools/score_triage.py <dataset-dir> --mode case --backend regex        # regex baseline
```

It reports critical-case recall, over-triage, invented addresses or contacts, and
`dispatch_now` without an address.

## How the models are built

1. **Task description first.** `task_description` in `job_description.json` is the system
   prompt for training, evaluation and the laptop. It was fixed in up to 3 teacher rounds,
   then frozen.
2. **Generated test set.** We had no real data, so the teacher
   (`zai.glm-5.3-low-thinking`) generated about 130 test rows, weighted toward critical and
   missing-address cases. The team read samples and corrected labels.
3. **Target = the teacher's score** on that test set, run twice for the noise.
4. **Train data:** 128-row smoke, then 1,500 generated rows checked by an LLM validator, then
   300–700-row top-ups aimed at the biggest failure mode. One change per iteration.
5. **Run on the laptop:** download the student, merge the adapter, convert to GGUF, quantize
   (Q4_K_M; Q8_0 under 1B), serve with `llama-server`.

**Limitation:** the test set is generated by the same teacher that writes the training data,
so scores show how well the student learns the teacher's reading of the task, not performance
on real incident traffic.

## Status

Live numbers (scores, money spent, what each iteration changed) are in
[`runs/laptop-case/log.md`](runs/laptop-case/log.md). As of Saturday afternoon:

- A: test set frozen (132 rows); teacher target **0.909** `llm-as-a-judge`, critical-case recall
  30/32; first training set in progress.
- B: starts once A's first training is running.

Weekend credit budget: $200, with $30 kept for a final Sunday training.
