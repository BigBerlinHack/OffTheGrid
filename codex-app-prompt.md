# Prompt for Codex: build the Off the Grid app

Paste everything below the line into Codex. Run it from the hackathon repo root (the folder holding `hackathon.md` and `off-the-grid/`).

---

You're building the app for our hackathon project, **Off the Grid**. Read `off-the-grid/use-case.md`, `off-the-grid/GUIDE.md` (step 7, "app skeleton") and the "Demo" section of `hackathon.md` before you write any code. Don't change anything under `off-the-grid/datasets/`, `off-the-grid/runs/` or `off-the-grid/tools/`. Put the app in `off-the-grid/app/`.

## The situation

A large-scale incident has hit a German city: a multi-day blackout, a flood, a storm or a heatwave. Phones and internet are down, and so is the city's IT. Residents walk up to an **emergency info point** (*Katastrophenschutz-Leuchtturm*), a community hall with a generator and one laptop. Volunteers staff it, and most of them have no dispatch training. People arrive scared, speak German or English, mumble, leave things out, or talk about a neighbour they can't reach.

Right now the volunteer writes on paper and someone sorts the paper later. The cost of a mistake is a woman whose oxygen concentrator battery runs out while her note sits under a request for candles.

Our fine-tuned small model runs **fully offline on that laptop**. It turns one message into one structured case. The app is what the volunteer actually touches. It has to be calm, fast, impossible to misuse under stress, and honest about what the model can't be trusted with.

**Who uses it:** a tired volunteer, maybe 70 years old, maybe a teenager, typing with one hand while someone talks at them. **Who watches it:** hackathon judges, for 5 minutes, with Wi-Fi off.

## The model contract (don't deviate)

- **Server:** llama.cpp `llama-server`, OpenAI-compatible, at `http://127.0.0.1:8080/v1/chat/completions`. Send `temperature: 0` and `max_tokens` of about 400. Send a `system` message, then one `user` message holding the raw text the volunteer typed. See `ask_server()` in `off-the-grid/tools/score_triage.py` for the exact request shape.
- **System prompt:** the `task_description` string from a `job_description.json`, loaded **at runtime from a configurable path**, never pasted into the code. The model was trained on that exact string, so even a one-character change hurts quality. Use the **frozen** prompt at `off-the-grid/runs/laptop-case/dataset-uploads/root-frozen/job_description.json`. Don't use `off-the-grid/datasets/laptop-case/job_description.json`: that file holds the older v1 prompt, which the model wasn't trained on. Keep the path as one config value anyway.
- **Output:** one JSON object with exactly these 10 keys, in this order:
  - `category`: one of `medical_emergency`, `power_dependent_device`, `vulnerable_person`, `evacuation_help`, `shelter`, `supplies`, `hazard`, `missing_person`, `information`, `other`
  - `urgency`: one of `critical`, `high`, `medium`, `low`
  - `address`: a string or null
  - `people_count`: an integer or null
  - `vulnerable_groups`: a list drawn from `elderly`, `child`, `disabled`, `pregnant`, `medical_device`
  - `needs`: 1 to 3 short English phrases
  - `contact`: a string or null
  - `next_action`: one of `dispatch_now`, `ask_followup`, `refer_to_resource`, `info_only`
  - `follow_up_question`: a string in the message's language, or null
  - `language`: `de` or `en`
- **Clean the raw output before parsing:** strip any `<think>…</think>` block and any ```json fences, the same way `clean()` in `score_triage.py` does.
- **Stub mode:** the trained model may not exist yet while you build. Add a stub backend, switchable by a flag or env var, that returns realistic cases. Use the 3 seed rows in `off-the-grid/datasets/laptop-case/train.jsonl` and add a few of your own. Include one bad output on purpose (`dispatch_now` with a null address) so the guardrails get exercised. The app must be fully usable and demoable in stub mode.
- **Optional second model:** a Qwen3-0.6B urgency classifier from `off-the-grid/datasets/phone-urgency/` may be served on port 8081. It reads short field notes from door-to-door helpers and returns only one word: `critical`, `high`, `medium` or `low`. Its system prompt comes from that folder's `job_description.json`. Support it as a second intake mode called "Field note" if 8081 answers, and hide that mode cleanly if it doesn't.

## Guardrails (non-negotiable: the model is never trusted blindly)

These run in the app's own code, after the model answers, and are **visible** in the UI. They're part of our pitch, so show them, don't hide them.

1. **Schema check:** exactly the 10 keys, every enum valid, correct types. If parsing or validation fails, show a clear "Couldn't read this one, please triage by hand" state with the raw text kept. Never crash, and never show a half-empty case as if it were fine.
2. **No dispatch without an address:** if `next_action` is `dispatch_now` and `address` is null or has no house number, downgrade it to `ask_followup`. Show a visible badge saying *"Held: no exact address"*. If the model gave no `follow_up_question`, supply a fallback in the message's language ("Wie lautet die genaue Adresse?" / "What is the exact address?").
3. **Nothing invented:** check that `address` and `contact` actually appear in the original message. Use a loose match that ignores case, whitespace and punctuation, like `norm()` in `score_triage.py`. Highlight where they appear in the original message. If one doesn't appear, flag it as *"Not found in message: please confirm"* and require the volunteer to confirm or edit it before the case can be marked dispatched.
4. **Critical always wins:** critical cases jump to the top of the queue with an unmissable visual treatment and a short audible chime that can be muted. Critical-case recall is the metric we care about most.
5. **The human has the last word:** every field can be edited inline. Log each human correction on the case (what the model said, what the human changed it to), because that's our audit trail and future training data.

## What the volunteer sees (be creative here, within these rules)

Design for **stress, low light and a generator-powered laptop**. Here are the core flows. Make them feel good.

- **Intake:** one big text box that's focused on load. Below it sit a "Triage" button (Ctrl+Enter) and a few sample-message chips for the demo, in German and English. The chips should include the oxygen-concentrator case, the family with a baby and no heating, and the neighbour who hasn't opened the door since yesterday. While the model thinks, show a calm progress state, and afterwards show the latency ("triaged in 0.8 s, on this laptop").
- **Case card:** the result reads like a filled-in index card, not like JSON. Make urgency and the next action the loudest things on it. Show the address and contact highlighted inside the original message. If the case needs a follow-up, show the **follow-up question huge**, so the volunteer can read it straight to the person in front of them. Turn the enums into human labels with icons ("Power-dependent device" rather than `power_dependent_device`). Keep a "Show raw JSON" toggle for the judges.
- **Queue / board:** every case of this shift, sorted by urgency and then by time, with status chips: *new → follow-up asked → dispatched / referred → closed*. Make it filterable by status and category, and readable at a glance from two metres away.
- **Hand-off:** export the shift as CSV and JSON, and give each case a printable "dispatch slip" (one A6/A5 card with the address, need and contact in large type) for a runner to carry. Paper is the fallback when everything else fails.
- **Bilingual UI:** add a DE/EN toggle for the interface itself. The model handles both languages on its own.
- **Offline badge:** a small, permanent indicator showing *Offline · local model · 0 bytes sent*, plus model health (stub / connected / unreachable, with retry). This is a demo moment, so make it proud.
- **Demo / "About this model" panel:** a toggleable panel with our results table (student score vs teacher score, model size, median latency, critical-case recall, regex baseline). Read the numbers from a small editable `results.json`, since we'll fill them in on Sunday. Use placeholders until then.

Ideas you're welcome to take further, if the core is solid first: keyboard-only operation; a "next follow-up" mode that walks the volunteer through open questions; merging a follow-up answer into an existing case (re-triage the original message plus the answer); duplicate detection for the same address; a big-type "night mode".

Out of scope: user accounts, cloud anything, maps that need tiles from the internet, and analytics.

## Technical constraints

- **Zero network at runtime.** No CDNs, no web fonts, no remote icons, no telemetry. Everything ships in the folder, and it must work with Wi-Fi off. Grep your output for `http` URLs other than `127.0.0.1` and `localhost` before you call it done.
- **Small and boring to run:**
  - Prefer a Python standard-library backend (`http.server`) that serves static files, proxies to llama-server, and runs the validation and guardrails server-side. Pair it with vanilla HTML, CSS and JS: no build step, and no `npm install` at the venue.
  - If you strongly prefer a framework, the built output must be committed and run without a network.
  - Start it with one command, for example `python3 off-the-grid/app/server.py --stub` or `--model-url http://127.0.0.1:8080`.
- **Persistence:** keep the shift's cases in a local JSON file (or SQLite from the standard library) so a browser refresh or a crash loses nothing.
- **Performance:** it must work on a modest laptop alongside a 2B–4B model. Keep the UI light and avoid heavy animation.
- **Accessibility:** high contrast, a large base font, full keyboard use, sensible focus order, and state never shown by colour alone (urgency has text and an icon too).

## Tests and done-definition

- Unit tests (`unittest`, standard library) for the validator and the guardrails: a valid case, a missing key, a bad enum, `dispatch_now` with a null address, `dispatch_now` with a street but no house number, an invented address, an invented contact, output wrapped in `<think>` and in ```json fences, and garbage text.
- One end-to-end check in stub mode: the server starts, POST a message, and get back a validated case with its guardrail flags.
- A short `off-the-grid/app/README.md` with:
  - the one-line start command for stub mode and for the real model
  - the llama-server command from `hackathon.md` (with `--jinja` and `--chat-template-kwargs '{"enable_thinking": false}'`)
  - where the system-prompt path is set
  - a 5-minute demo script: the oxygen case gets dispatched → the no-address case shows the guardrail holding a dispatch and asks the follow-up → the queue → print a slip → the offline badge → the results panel

When you finish, tell me what you built, how to run it, which guardrail cases the tests cover, and anything you chose not to do.
