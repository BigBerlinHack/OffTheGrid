# Use case: Off the Grid (distil-cli Phase 1 answers)

Two models, one urgency scale. Workstream A comes first; B starts once A's iteration 1 is training.

## A: laptop case extractor (Dataset: `datasets/laptop-case/`)

- **Task:** turn one request for help at an emergency info point during a large-scale incident into one JSON case.
- **In:** a typed or transcribed message in German or English, often short, panicked, misspelled or missing details.
- **Out:** JSON, 10 keys: category, urgency, address, people_count, vulnerable_groups, needs, contact, next_action, follow_up_question, language. Full rules are in `task_description`.
- **Kind of output:** JSON extraction → `question-answering`, `output_is_json: true`, graded judge rubric. Read the **`llm-as-a-judge`** (reference-based) score, not the reference-free default.
- **Students:** Qwen3.5-4B and Qwen3.5-2B in parallel, same data.
- **Examples:** the 3 rows in `datasets/laptop-case/train.jsonl` (seeds only, never in the test set).
  1. Oxygen concentrator on battery, full address and phone → critical, dispatch_now.
     *(DE: "Meine Mutter, 82, Teltower Damm 14, 3. OG, hängt am Sauerstoffgerät, Akku hält noch ca. 2 Stunden…" / EN: "My mother, 82, … is on an oxygen machine, the battery lasts about 2 more hours…")*
  2. Family with baby, no heating, street only → high, shelter, refer_to_resource (English).
  3. Elderly neighbour not opening since yesterday, no address → high, ask_followup.
     *(DE follow-up: "Wie lautet die genaue Adresse Ihres Nachbarn?" / EN: "What is your neighbour's exact address?")*
- **Data:** none. Test set (100–150 rows) generated from the task description and seeds; weight up critical and missing-address cases.
- **Costly mistakes:** (1) under-triage of a critical case, reported as critical-case recall; (2) an invented address or phone number; (3) dispatch_now without an address.

## B: phone urgency classifier (Dataset: `datasets/phone-urgency/`)

- **Task:** turn one short field note from a door-to-door helper into one urgency label.
- **In:** a note in German or English, usually under 20 words.
- **Out:** exactly one of critical, high, medium, low → `question-answering`, read the **`binary`** score.
- **Student:** Qwen3-0.6B (second option Qwen3.5-0.8B), converted with Q8_0 for the phone.
- **Examples:** the 3 rows in `datasets/phone-urgency/train.jsonl`.
  *(DE "Frau K., 3. OG, kommt nicht die Treppe runter, Wasser im Keller steigt, sagt sie ist schwindelig" / EN "Mrs K., 3rd floor, can't get down the stairs, water rising in the basement, says she's dizzy" → critical; DE "Ehepaar im EG, alles ok, brauchen nur Wasser" / EN "Couple on the ground floor, all fine, they just need water" → medium; "old man 2nd floor not answering…" → high.)*
- **Costly mistake:** a critical note labelled lower.

## Laptop and budget

- Laptop chip / RAM: _fill in_ (decides 2B vs 4B for the demo)
- Phone model / RAM and offline app: _fill in_
- Weekend credit budget: _fill in_ (log it in the run log)
