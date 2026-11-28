# Off the Grid

From the directory containing `off-the-grid/`, start the volunteer desk with Python 3.10 or later. Open **http://127.0.0.1:8000** on the same laptop.

**Stub demo**

```sh
python3 off-the-grid/app/server.py --stub
```

**Local model**

Start the trained GGUF in a separate terminal before the demo.

```sh
llama-server -m my-model.gguf --jinja --port 8080 --chat-template-kwargs '{"enable_thinking": false}'
python3 off-the-grid/app/server.py --model-url http://127.0.0.1:8080
```

The `PROMPT` default in `server.py` points to `off-the-grid/runs/laptop-case/dataset-uploads/root-frozen/job_description.json`. Override it with `--prompt PATH`. Each inference reads the exact `task_description`. Field note appears when the second server on port 8081 passes its health check. Use ↻ after starting a model.

Cases, original output, edits and confirmations live in `app/shift.sqlite3`. Use `--db PATH` to start a separate shift. Stub mode recognizes the five sample messages exactly. Other text exercises manual triage. A status update records a volunteer decision locally. A runner carries the printed slip.

## Five-minute demo

1. **0:00–1:00** Switch Wi-Fi off. Choose **Oxygen battery**, press Ctrl+Enter and read the critical card. Point out the highlighted address and contact. Select **Dispatched** and press **Set status**.
2. **1:00–2:00** Choose **Missing address** and triage. Read the follow-up aloud. Open **Show raw JSON** to compare the suggested dispatch with the address hold. With the stub this result is deterministic.
3. **2:00–3:00** Triage **Family without heat**. Show the urgency-ordered queue, filter by status, then clear the filter and select the oxygen case.
4. **3:00–4:00** Print its A5 slip for a runner. Point out the CSV and JSON shift downloads, then the permanent offline badge and model health.
5. **4:00–5:00** Open **About this model**. Compare student and teacher size and score, local latency, critical recall and regex baseline. Enter measured values in `static/results.json` before presenting. Describe one successful training iteration and one unsuccessful iteration from the team's run log.

From inside `off-the-grid/`, run `python3 -m unittest discover -s app`. The end-to-end test uses a temporary database and a temporary loopback port.
