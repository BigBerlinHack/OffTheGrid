# laptop-case (Off the Grid, workstream A)

Entry: C (task only, no data; 3 seed rows in train)   ·   Backend: CLI 0.43.0
Task type: question-answering, output_is_json   ·   Teacher: zai.glm-5.3-low-thinking   ·   Test-row teacher: same (hackathon: the only teacher this weekend)   ·   Students: Qwen3.5-4B (config.yaml), Qwen3.5-2B (config-2b.yaml)
Metric: **llm-as-a-judge** (reference-based; NOT the reference-free default)   ·   Judge: zai.glm-5.3-low-thinking, rubric in job_description.json
Budget: **$200 weekend total** ($50 to spend now, per team), **$30 reserved for a final Sunday training** → $170 for everything else   ·   Balance at start: $200.00   ·   **Spent: $11.28**
Review thresholds: team reads 15–20 test rows together (hackathon) · Run sizes: smoke 128 rows, test set ~130, first train set 1,500, top-ups 300–700, 3,000 max
Scope: ../../use-case.md (task_description in job_description.json, used as written)

Phase status: 0 done · 1 done (use-case.md + job_description.json as given) · 2 done (hackathon fixed settings) · 3 done (frozen: round 2) · 4 iteration 1 (train smoke) · 4 - · 5 -
Root Dataset: **899b7de1-caac-4d39-870e-b592398c880d (root-frozen, job description v2)** · earlier: D0 7670d434 (v1), R1 8af99b4c, R2 28c96806
Test set: **root-frozen test split (132 rows: D2s + 2 team corrections + 38 round-2 rule corrections + 1 rule-D fix)**, frozen · Target: teacher score (hackathon rule) · **Target = teacher round 2: 0.908, 0.911 (mean 0.909) llm-as-a-judge; crit recall 30/32** · Teacher r1 (old labels): 0.919, 0.919 · Noise: evaluation ±0.00 on the judge (exact-field 0.913 vs 0.916) · Base student: -
Best model: - · Best Dataset: -

## Spending (running total)

| # | Job | Dry-run price $ | Running total $ | Left of $170 working budget $ |
|---|---|---|---|---|
| 1 | Test-set smoke, 128 rows (synthetic-data-generation-test/smoke-1) | 0.33 | 0.33 | 169.67 |
| 2 | Test-set smoke-2, 128 rows (synthetic-data-generation-test/smoke-2) | 0.33 | 0.66 | 169.34 |
| 3 | Teacher round 1, run 1 (teacher-evaluation/r1-run1) | 1.01 | 1.67 | 168.33 |
| 4 | Teacher round 1, run 2 (teacher-evaluation/r1-run2) | 1.01 | 2.68 | 167.32 |
| 5 | Teacher round 2, run 1 (teacher-evaluation/r2-run1) | 1.18 | 3.86 | 166.14 |
| 6 | Teacher round 2, run 2 (teacher-evaluation/r2-run2) | 1.18 | 5.04 | 164.96 |
| 7 | Train smoke, 128 rows (synthetic-data-generation-train/smoke-1) | 0.33 | 5.37 | 164.63 |
| 8 | Train smoke-2, 128 rows (synthetic-data-generation-train/smoke-2) | 0.33 | 5.70 | 164.30 |
| 9 | Train smoke-3, 128 rows (synthetic-data-generation-train/smoke-3) | 0.33 | 6.03 | 163.97 |
| 10 | Train smoke-4, 128 rows on gen-root (synthetic-data-generation-train/smoke-4) | 0.40 | 6.43 | 163.57 |
| 11 | Train full-1, 1,500 rows on gen-root (synthetic-data-generation-train/full-1) | 4.61 | 11.04 | 158.96 |
| 12 | Training it1 Qwen3.5-4B on TV1 (model-training/it1-4b) | 0.12 | 11.16 | 158.84 |
| 13 | Training it1 Qwen3.5-2B on TV1 (model-training/it1-2b) | 0.12 | 11.28 | 158.72 |

## Rules

- 2026-11-28: distil-cli § Rules apply (price every job with --dry-run, one change per iteration, training data only grows, log every id).
- 2026-11-28 (user): use job_description.json, config.yaml and train.jsonl as written; don't rewrite the task description.
- 2026-11-28 (user): price every job with --dry-run, say the price, keep a running total here. Keep $30 in reserve for a final Sunday training.
- 2026-11-28 (hackathon): one teacher (zai.glm-5.3-low-thinking) for test rows and train rows. This overrides distil-cli's "different test-row teacher" advice; known limitation: test rows and train rows share a generator.
- 2026-11-28 (hackathon) **Skipped for speed:** the blind review of smokes (make-rows Step 3). I read smoke rows myself and show the team a few. Bring back if a full run's rows turn out wrong or the student repeats a mistake the rows taught it.
- 2026-11-28 (hackathon) **Skipped for speed:** the memory smoke before training (train-model Step 3). Batch 4 x 4 fit in prep. Bring back after an OOM or for row lengths prep did not cover.
- Known limitation: the test set is fully generated (Entry C); every score is reported as "on a generated test set".

## Lineage

| # | Entity | Id | Parent | What it is | Cost $ | Status |
|---|---|---|---|---|---|---|
| D0 | Dataset (upload) | 7670d434-cd1e-4a0c-857e-a68721eb52d8 | none | root: datasets/laptop-case/ as written (config.yaml, job_description.json, 3 seed train rows, empty test) | 0 | done |
| D1s | Dataset (generate test, smoke) | ba0825cd-af69-480d-a936-8f6dd4187c13 | D0 | test smoke, 128 rows, test-weighted scenarios → 152 test rows (validator 152/177) | 0.33 | done |
| D2s | Dataset (generate test, smoke-2) | 0635cda6-6322-4143-98ac-0e39bfbf202e | D0 | test smoke-2: rebalanced scenarios + varied streets/phones sentence → 132 rows (validator 132/172) | 0.33 | done |
| R1 | Dataset (upload) | 8af99b4c-f221-4359-abac-8bbb715dd769 | none | root-r1: root-v1 files unchanged + test.jsonl = D2s's 132 test rows, system msg stripped, rows 21 and 110 corrected (make_test.py) | 0 | done |
| TE1 | TeacherEvaluation | ed8c2ef2-6c9c-42e9-b2a9-0f5c6da3c48a | R1 | round 1 run 1, job description v1 | 1.01 | llm-as-a-judge 0.919 (ref-free 0.970); crit recall 31/32 |
| TE2 | TeacherEvaluation | b3ef0284-346a-4b7f-bc57-9939dc774bd4 | R1 | round 1 run 2, job description v1 | 1.01 | llm-as-a-judge 0.919 (ref-free 0.969); crit recall 31/32 |
| R2 | Dataset (upload) | 28c96806-d7bc-48bb-adbd-b6d65d93a574 | none | root-r2: job description v2 (7 rules), config + seeds unchanged, test.jsonl = R1 test with 38 labels corrected to the rules (make_test_r2.py, corrections.txt) | 0 | done |
| TE3 | TeacherEvaluation | 05ff8e5a-b747-4469-9fb9-6b8067b906e1 | R2 | round 2 run 1, job description v2 | 1.18 | llm-as-a-judge 0.908 (ref-free 0.971); crit recall 30/32 |
| TE4 | TeacherEvaluation | ec52eee0-81a3-4c36-95c0-57445fc7a0e7 | R2 | round 2 run 2, job description v2 | 1.18 | llm-as-a-judge 0.911 (ref-free 0.973); crit recall 30/32 |
| RF | Dataset (upload) | 899b7de1-caac-4d39-870e-b592398c880d | none | **root-frozen**: job description v2 (task_description + judge frozen) + street/phone sentence in generation instructions; config + 3 seeds unchanged; test = R2 test with row 45 'I'm 62' elderly removed (rule D) | 0 | done |
| T1s | Dataset (generate train, smoke) | 878b6a46-318c-44e1-8519-70f5f113577c | RF | train smoke, 128 rows, config.yaml mutators as written → 158 rows | 0.33 | done |
| T2s | Dataset (generate train, smoke-2) | 7a7145e9-1ddf-4c10-a199-d2214009eaa6 | RF | train smoke-2: test-set scenario mix, language [1.6,1] → 141 rows | 0.33 | done |
| T3s | Dataset (generate train, smoke-3) | 6e9ed949-1293-44b9-bf44-4ab734d45a4e | RF | train smoke-3: smoke-2 + 0 exemplars → 145 rows, still no calm cases | 0.33 | done |
| GR | Dataset (upload) | 1e10e7dd-4b3c-49d4-9743-973fe4d0f152 | none | gen-root: root-frozen config + job description + test, NO train.jsonl (generation parent, zero-shot) | 0 | done |
| T4s | Dataset (generate train, smoke-4) | f8f14601-b90a-4405-91c9-d968ff3e889b | GR | train smoke-4: smoke-3 settings on empty train split → 147 rows, mix close to test | 0.40 | done |
| T1 | Dataset (generate train, full) | a3a61aca-6826-409d-81b2-6af06b2ce8c8 | GR | train full-1, 1,500 rows (smoke-4 settings + validator (9) + weight tweaks) → 1,516 rows | 4.61 | done |
| TV1 | Dataset (upload) | e75b2d73-146d-4542-a3f6-d1f797ac425d | none | train-v1: T1's 1,515 valid rows (system msg stripped, 1 malformed dropped) + 3 seeds = 1,518 train; frozen test 132; root-frozen config + job description (dataset-uploads/train-v1/build.py) | 0 | done |
| S1 | SLM Qwen3.5-4B | 670160b1-a01a-4302-958c-e5089c9c0d23 | TV1 | it1, 4B, config.yaml | 0.12 | running |
| S2 | SLM Qwen3.5-2B | a341c61c-66e4-4616-8245-435ee2210eb6 | TV1 | it1, 2B, config-2b.yaml | 0.12 | running |

## Ledger, test set root-frozen (132 rows, generated)
Target 0.909 (teacher r2, llm-as-a-judge) · Noise: evaluation ±0.004 (teacher r2 gap), training not measured · Base: (from it1 metrics)

| Iteration | Hypothesis | Change | Trained on | SLM | Score | By group | closed | vs best | Cost $ | Kept |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | initial train set | 1,515 generated (zero-shot, test-set mix) + 3 seeds | TV1 e75b2d73 (1,518 rows; sample review ok) | 4B 670160b1 | | | | | 0.12 | |
| 1 | same data, smaller student | — | TV1 | 2B a341c61c | | | | | 0.12 | |

## Log

- 2026-11-28: CLI 0.43.0, signed in, balance $200.00. llama-server b11669 present at ../../../llama-bin.
- 2026-11-28: uploaded root Dataset D0 from dataset-uploads/root-v1 (copy of datasets/laptop-case, unchanged; platform metadata diffed equal to the upload). Rows: 3 train, 0 test, 0 traces.
- 2026-11-28: test smoke config = root config + `test_generation_target: 128`, scenario weights changed to [4, 3, 2, 1.5, 1.5, 1.5, 2, 1.5, 1, 1, 3] (device, medical, hazard and missing-address up, per use-case.md). Job description unchanged. Generation into an empty test split runs zero-shot (seed rows are in train, held out). Dry run: $0.33 (16,128 tokens).
- 2026-11-28 15:53Z: submitted test smoke D1s ba0825cd-af69-480d-a936-8f6dd4187c13 on D0.
- 2026-11-28 15:57Z: D1s done, 152 rows. Blind review skipped (hackathon); my check (check_rows.py) and a read of 32 rows:
  - Mix far too urgent: critical 43%, high 51%, medium 3%, low 3%. shelter 2, hazard 6, information 5, other 0. refer_to_resource 6, info_only 6.
  - Format: rows 68–70 lack the follow_up_question key (validator missed it) → drop locally in the full run.
  - Repetition: 45 distinct streets in 113 addresses (Ahornweg 11, Lindenstraße 10+5, Kastanienallee 10); 3 rows reuse the seed phone 2345678.
  - Possible teacher misreadings (for teacher round 1, not fixed here): not-seen neighbour labelled missing_person instead of vulnerable_person (row 27); hazard outside with no one in danger → ask_followup instead of info_only (row 147); information question → medium instead of low (row 145); insulin cooling → dispatch_now (row 68); address floors normalised ('dritten stock' → '3. Stock') and uncertain house numbers handled inconsistently (rows 16, 21, 55).
  - 20-row team sample: synthetic-data-generation-test/smoke-1/review/team-sample.md
- 2026-11-28 (team decision): a neighbour nobody has seen for 3 days → `missing_person` is correct (row 27 label stands; not a teacher error). Noted that the task_description also lists "not been seen" under vulnerable_person; the tie-break order (missing_person before vulnerable_person) decides it.
- 2026-11-28: user mentioned the test-set prompt (GUIDE step 2) running "in another shell". Platform check: only D0 and D1s exist, no job from another session yet. Balance still reads $200.00 (the $0.33 smoke charge not shown yet). Asked the user which session owns the test set, to avoid duplicate generation and two run logs.
- 2026-11-28 (user): this session owns the test set (other shell stops); approved adding to synthetic_data_generation_instructions: "Use a different, less common fictional street name and a different phone number in every message; never reuse the streets or numbers from the examples." task_description unchanged.
- 2026-11-28: smoke-2 = scenario mutator rebalanced to 14 values (split hazard into inside/outside, added healthy-adult shelter and 'other', info examples), weights [2.5, 2, 1.5, 1.5, 1, 1.5, 1.5, 1.5, 1.5, 2.5, 1, 2.5, 1, 2], plus the sentence above. Dry run $0.33. Submitted D2s 0635cda6-6322-4143-98ac-0e39bfbf202e on D0.
- 2026-11-28: D2s done, 132 rows, 0 malformed. Urgency critical 24% · high 40% · medium 23% · low 12%; all 10 categories (other 5, medical 7, vulnerable 7 lowest); next_action dispatch 39% · ask 27% · info 20% · refer 15%; de 55% / en 45%; 30 null addresses; 62 streets in 102 addresses (Lindenweg 15); seed phone reused 0; only 5 messages under 12 words.
  - Questionable labels in the 20-row sample: #12 row 110 insulin → ask_followup (supplies normally refer_to_resource; same pattern as smoke-1 row 68); #14 row 21 missing child → home address + dispatch_now although the child is not there.
  - 20-row team sample: synthetic-data-generation-test/smoke-2/review/team-sample.md
  - Proposal: use D2s's 132 rows as the test set (same settings a full run would use, size already ~130), saving a $0.33 full run; then upload root-v1 + this test.jsonl as the teacher round-1 root.
- 2026-11-28 (user): option 2 accepted — D2s's 132 rows are the test set (no separate full run). Team agrees with #12 and #14 being wrong labels.
- 2026-11-28: local fix (dataset-uploads/root-r1/make_test.py): stripped the system message (platform replaces it anyway) and corrected 2 rows. Row 110 (insulin, no address): next_action ask_followup → refer_to_resource, follow_up → null. Row 21 (missing child, family home address): address → null, next_action dispatch_now → ask_followup, follow_up → "Wo haben Sie Ihren Sohn zuletzt gesehen oder welchen Schulweg nimmt er?". 132 rows in, 132 out.
- 2026-11-28: uploaded R1 8af99b4c-f221-4359-abac-8bbb715dd769 (round-1 root). Teacher eval dry run $1.01 each; submitted TE1 ed8c2ef2-6c9c-42e9-b2a9-0f5c6da3c48a and TE2 b3ef0284-346a-4b7f-bc57-9939dc774bd4 together.
- 2026-11-28: TE1/TE2 done. llm-as-a-judge 0.919 and 0.919 (mean 0.919, gap 0.000); reference-free 0.970/0.969; binary 0.02 (meaningless for JSON). score_triage.py (predictions converted: platform `prediction` is a message object → took `.content`, matched by input): urgency acc 0.947/0.924, CRITICAL-CASE RECALL 31/32 both (miss: bedridden man, hot room, confused → high), over-triage 1/100 and 3/100, dispatch_now w/o address 0, invented contact 2 ("…(phone almost dead)" note, one digit typo), "invented address" 31/29 (mostly translated/annotated copies, see below; 17 reference addresses also fail the strict check because floors are joined from elsewhere in the message).
- Round-1 wrong answers, sorted (teacher-evaluation/r1-wrong-answers.txt, 88 rows lost ≥0.1 in a run, most only on `needs` wording):
  - missing convention: (A) address translated into German for English messages, notes added ("(unsicher)", "(phone almost dead)"), landmarks added — ~20 rows; one English message labelled language de alongside a translated address. (B) missing_person vs vulnerable_person for an adult at home who can't be reached — 8 rows, references inconsistent too. (C) people_count for outside hazards / information questions: 0 vs 1 vs null — ~15 rows. (D) vulnerable_groups: 'disabled' added for "can barely walk / bedridden / kaum mobil / dement", 'elderly' added with no age — ~12 rows. (E) lost pets → missing_person (ref other) — 2 rows. (F) refer_to_resource cases without address answered ask_followup (shelter ×3, insulin ×2). (G) missing person: address = family home instead of where last seen — 2 rows.
  - hard case: oxygen + flooded basement + trapped (power_dependent_device vs medical_emergency vs hazard); bedridden man confused in heat (critical vs high); seizure, awake, on floor.
  - test label debatable: complaint about the cold from an elderly person (ref information/medium, teacher shelter/high); water 10 cm in hallway, can walk out (ref medium info_only, teacher high dispatch_now).
  - style: `needs` wording — leave.
- 2026-11-28 (user): B → (a) missing_person = whereabouts unknown; adult at a known home who can't be reached = vulnerable_person (reverses the smoke-1 row 27 call). Rules A, C, D, E, F, G approved. Two possible house numbers → keep both.
- 2026-11-28: job description v2 = v1 + 7 rule sentences inserted at their fields (category: B, E; address: A, two numbers, G; people_count: C; vulnerable_groups: D; contact: A; refer_to_resource: F). 4,053 → 4,840 chars. Judge rubric and generation instructions unchanged. Seed rows already comply.
- 2026-11-28: test labels corrected to v2 rules as a local fix (hackathon: correct test rows that break a new rule): 38 of 132 rows, listed in dataset-uploads/root-r2/corrections.txt — B 6, G 4, C 11, D 12, A 3, F 4 (some rows two). Uploaded R2 28c96806-d7bc-48bb-adbd-b6d65d93a574. Round-1 scores were against R1 labels; round 2 is read against R2 labels.
- 2026-11-28: teacher round 2 dry run $1.18 each (longer prompt); submitted TE3 05ff8e5a-b747-4469-9fb9-6b8067b906e1 and TE4 ec52eee0-81a3-4c36-95c0-57445fc7a0e7 together.
- 2026-11-28: TE3/TE4 done (against R2 labels). llm-as-a-judge 0.908 / 0.911 (mean 0.909, gap 0.004); round 1 was 0.919 / 0.919 against R1 labels — not comparable: 38 labels changed in between. Apples-to-apples locally (8 exact fields, both rounds' predictions vs R2 labels): round 1 0.915 / 0.913, round 2 0.912 / 0.910 → within noise. Rows consistent across both runs: rule B fixed 5 category rows; broke 1 urgency (aunt, water in cellar and ground floor → high, so critical recall 31/32 → 30/32), plus single-row noise (a 'power_depended_device' typo, etc.). Rule A barely moved addresses (invented-address check 30 → 26). Found one more label that breaks rule D: home dialysis patient "I'm 62" labelled elderly (round 2 correctly drops it).
- Verdict per hackathon table: within the noise on the same labels → the rules did not matter much; no round 3. Asked the team which prompt to freeze (recommend v2 + R2).
- 2026-11-28 (user): freeze round 2. Frozen: task_description v2, judge rubric, test set. Local fix at freeze: test row 45 (home dialysis patient, "I'm 62") elderly removed per rule D (round-2 teacher already answered this way; the round-2 score was read before this fix). Generation instructions get the approved street/phone sentence (generation prompt is changeable any time). Uploaded RF 899b7de1-caac-4d39-870e-b592398c880d.
- 2026-11-28: train smoke on RF with config.yaml as written, train_generation_target 128. Dry run $0.33. Submitted T1s 878b6a46-318c-44e1-8519-70f5f113577c.
- 2026-11-28: T1s done, 158 new rows (validator 158/200). Mix off vs test set: critical 47% / high 46% / medium 7% / low 0% (test 24/40/23/12); information 0, other 0, shelter 4 (test 14/5/16); info_only 0%, refer 6% (test 20/19); de 63% (test 55%). 1 row with wrong key order (drop locally after the full run). Streets varied (68 in 104), seed phone reused 0, 2 messages under 12 words.
- 2026-11-28: train smoke-2 = config.yaml with the scenario mutator replaced by the test-set one (test smoke-2's 14 values and weights) and language weights [2,1] → [1.6,1]. One change: match the mix to the test set. Dry run $0.33. Submitted T2s 7a7145e9-1ddf-4c10-a199-d2214009eaa6.
- 2026-11-28: T2s done, 141 rows (validator 141/164). Language fixed (de 53%), shelter 23%, but still 0 information / other / low / info_only and only 6 hazard. Cause (job logs): the test set was generated zero-shot (0 train rows), while train generation shows 1 of the 3 seeds per call — all 3 seeds are urgent cases, so the example overrides calm mutator values.
- 2026-11-28: train smoke-3 = smoke-2 + num_positive_exemplars_per_generation: 0 (seeds stay in train for training, stop steering generation). Part of the same change (match the mix). Dry run $0.33. Submitted T3s 6e9ed949-1293-44b9-bf44-4ab734d45a4e.
- 2026-11-28: T3s done, 145 rows: still information 1, hazard 2, low 0, info_only 1. Job log says "Generating … from 3 examples" and lacks the test run's "SeedExamplesBlock … nothing will be rendered" line although the job config holds num_positive_exemplars_per_generation: 0 → the seeds appear to be rendered anyway (suspected platform issue; to report).
- 2026-11-28: uploaded GR 1e10e7dd-4b3c-49d4-9743-973fe4d0f152 = root-frozen without train.jsonl. Train smoke-4 on GR with smoke-3 settings (true zero-shot, as the test set was made). Dry run $0.40. Submitted T4s f8f14601-b90a-4405-91c9-d968ff3e889b. Plan if it passes: full run on GR, then upload a training Dataset = GR's generated rows + the 3 seeds + the frozen test set.
- 2026-11-28: T4s done (log: "from 0 examples", "nothing will be rendered" — true zero-shot). 147 rows: critical 32 / high 35 / medium 16 / low 16 %; information 14%, hazard 4%, other 2%; info_only 17%, refer 18%; de 53%; 0 malformed, 0 exact test duplicates. Cause confirmed: the seed rows steered generation. Issue: 7/32 power_dependent_device rows lack medical_device (test set: 0/16). 5 rows shown to the team: synthetic-data-generation-train/smoke-4/review-5-rows.md.
- 2026-11-28: prepared full-1 on GR (not submitted): smoke-4 settings + validator reason (9) "power_dependent_device without medical_device" + scenario weights device 2.5→1.5, inside hazard 1.5→2, outside hazard 1.5→2.5, other 1→1.5. Dry run 1,500 rows: $4.61. These two tweaks were not smoked; plan: review a sample of the full run's rows before training (make-rows Step 4, 'when time runs short').
- 2026-11-28: sent distil feedback (agent, negative): num_positive_exemplars_per_generation: 0 does not stop seed rows being rendered in train generation; workaround = empty-train parent.
- 2026-11-28 18:09Z (user: "go ahead, submit full-1"): re-priced $4.61, submitted T1 a3a61aca-6826-409d-81b2-6af06b2ce8c8 on GR. Balance still read $200.00 at the dry run (charges not yet reflected there?).
- 2026-11-28 18:31Z: T1 done, 1,516 rows (validator ~80% accepted). Mix vs frozen test: urgency 26/40/24/10 vs 24/40/23/12; next_action dispatch 40/ask 27/info 19/refer 15 vs 36/25/20/19; de 52 vs 55%; every category (other 3%). power_dependent_device without medical_device: 0/116 (validator (9) works). 1 row missing a key. Review (untested tweaks, make-rows Step 4): 6 dispatch_now rows without a house number all name an exact place (gym hall, school, bus stop, crossing) — allowed; random 10: 2 debatable (1236 missing child → family home address, rule G; 1189 formula without address → ask_followup, rule F), in line with the teacher's ~0.91. Kept.
- 2026-11-28: local build (dataset-uploads/train-v1/build.py): 1,516 → 1,515 (1 malformed) + 3 seeds = 1,518 train rows; test = root-frozen unchanged. Uploaded TV1 e75b2d73-146d-4542-a3f6-d1f797ac425d.
- 2026-11-28: training dry runs on TV1: 4B (config.yaml as written) $0.12, 2B (config-2b.yaml as written) $0.12; 460,710 SFT tokens each.
- 2026-11-28: submitted S1 4B 670160b1-a01a-4302-958c-e5089c9c0d23 and S2 2B a341c61c-66e4-4616-8245-435ee2210eb6 together on TV1.
