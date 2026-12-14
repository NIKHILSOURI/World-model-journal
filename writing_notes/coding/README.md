# Extra coding for the narration

This folder codes the 155 included studies on the fields the narration needs: audience, model use, timing, costs reported, costs compared, benefit metric, baselines, memory tests and human studies. It was built on 14 December 2026. 154 studies are coded from full text; one, S141, still needs a PDF (below).

## Files

| File | What it holds | Edited by hand |
|---|---|---|
| `coding.csv` | The coding table, one row per included study (output) | No, rebuilt |
| `audience_use.csv` | Audience, model use and full-text source per study | Yes |
| `player_manual.csv` | Horizon, memory test and human study for the 20 player-facing studies | Yes |
| `coding_overrides.csv` | Every manual correction to the automatic codes, with a reason | Yes |
| `evidence_auto.json` | Automatic flags for metrics and baselines, plus snippets on memory and human studies | No |
| `evidence_cost.json` | Every sentence in each paper that mentions a cost | No |
| `extract_evidence.py` | Builds the two evidence files from full-text `.txt` files | |
| `build_coding.py` | Joins the evidence and the hand-edited files into `coding.csv` | |

Rebuild after editing a hand-edited file:

```powershell
python writing_notes/coding/build_coding.py writing_notes/coding writing_notes
```

The full texts are not in the repository. To re-extract, put one `<corpus_id>.txt` per paper in a folder (we used PyMuPDF) and run `python -I extract_evidence.py <text folder> writing_notes/coding`.

## Fields

| Field | Values | How it was coded |
|---|---|---|
| `audience` | agent, player, both | By hand from the screening notes. Player means a person acts in the generated world; agent means the model serves an AI agent. |
| `model_use` | IMG imagination training, SRCH planning or search, PRED prediction as the output, EXPL exploration signal, REP representation learning, AUG data augmentation, DET anomaly detection, GEN generating environments, CRED credit assignment, PLAY a person plays the model, EVAL a benchmark of world models | By hand |
| `timing` | training, decision, play, evaluation | From `model_use` |
| `cost_train_time`, `cost_hardware`, `cost_params`, `cost_speed`, `cost_memory`, `cost_compute`, `cost_energy` | Y or N | Y when a sentence states the cost for the authors' own model. Sentences without a first-person or "trained on" cue were read by hand. |
| `costs_reported` | 0 to 7 | Count of the seven cost fields above |
| `cost_compared` | Y or N | Y when the paper sets one of its costs against a baseline with a number or a measured ratio (for example "14.5x speed-up in wall-clock time") |
| `benefit_metrics` | agent score, frame quality, prediction accuracy, controllability, human judgement | Detected in the experiments sections |
| `primary_benefit` | as above | Agent score for every agent-facing use except prediction and detection. For the player-facing studies, the first of frame quality, controllability and human judgement that the study reports. |
| `baseline_types` | model-free RL, world model, video generator, language model, human reference | Method names detected in the experiments sections |
| `persistence_test` | Y or N | Y when the study tests whether the world stays the same on revisits or over long rollouts, or tests long-term memory with tasks such as Memory Maze or VisualMatch |
| `longest_horizon` | text | Player-facing studies, plus one agent-facing study with a long-memory task |
| `human_study`, `human_n`, `human_role` | Y or N, count, players or raters | By hand |
| `check` | manual and automatic, automatic, no full text | Shows whether a person looked at this row |

## Counts (154 studies with full text)

| | Agent (134) | Player (17) | Both (3) | All (154) |
|---|---|---|---|---|
| Training time reported | 30 | 2 | 2 | 34 |
| Hardware reported | 56 | 10 | 1 | 67 |
| Parameters reported | 18 | 4 | 1 | 23 |
| Frame rate or latency reported | 9 | 8 | 1 | 18 |
| A cost compared against a baseline | 34 | 8 | 1 | 43 |

- 71 of the 154 studies report none of the seven costs.
- 31 report both training time and hardware, which a reader needs in order to estimate the cost.
- Only S176 measures energy (kWh and CO2).
- 8 studies run a human study, 6 of them with raters rather than players. The largest has 20 people. In I230 (11 players) people use the generated world, and in S392 people play inside it.
- 12 studies test memory or persistence.

These counts are lower bounds, because the extraction works on sentences: a cost given only in a table or figure can be missed. Treat any count used in the paper as provisional until the team has spot-checked the Y and N calls.

A first spot-check of 10 random rows, on 14 December 2026, found 1 wrong value among their 80 cost fields: S004 reports collected frames per second, but its frame rate had been coded N. It is now corrected in `coding_overrides.csv`.

## Still without full text (1)

| ID | Screened by | Year | Title | DOI |
|---|---|---|---|---|
| S141 | Sameen | 2025 | Enhanced Imagination and Feature Balancing for Cooperative Multi-agent Reinforcement Learning (Xu and Kaneko, ICONIP 2024, CCIS) | 10.1007/978-981-96-6954-7_11 |

Its audience, model use and timing are filled; the cost, metric, baseline and human-study fields are blank. `Extra papers/2505.05262v1.pdf` is a different paper (Kontogiannis et al., "Enhancing Cooperative Multi-Agent Reinforcement Learning with State Modelling and Adversarial Exploration"), not S141.

To code a newly found paper: extract its text into the text folder, re-run `extract_evidence.py`, read its cost sentences in `evidence_cost.json`, add any corrections to `coding_overrides.csv`, and rebuild.

## Notes on sources

- 81 studies are coded from a published or venue PDF and 73 from an open copy, usually the arXiv version. 23 of the 81 were downloaded by Nikhil on 14 December 2026 into `Extra papers/`. Two of them, S052 and S391, are chapters taken from the proceedings volume PDFs (pages 56 to 69 and 349 to 362). For S095, S252, S311, S366 and S455 the file is the OpenReview PDF. An arXiv version can differ from the published one. In particular, the S431 open copy is titled "WALL-E 2.0" while the screened record is titled "WALL-E", and the S162 open copy is the arXiv version under its later title "VDFD".
- S054 is coded from the published ICML version (PMLR v235, lin24g), saved in Full Papers on 14 December 2026.
- `model_use` and `audience` for S027 and S489 were set from the screening summaries.
