# Extra coding for the narration

This folder codes the 155 included studies on the fields the narration needs: audience, model use, timing, costs reported, costs compared, benefit metric, baselines, memory tests and human studies. It was built on 14 December 2026. 128 studies are coded from full text; 27 still need a PDF (list below).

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

## Counts so far (128 studies with full text)

| | Agent (108) | Player (17) | Both (3) | All (128) |
|---|---|---|---|---|
| Training time reported | 25 | 2 | 2 | 29 |
| Hardware reported | 46 | 10 | 1 | 57 |
| Parameters reported | 16 | 4 | 1 | 21 |
| Frame rate or latency reported | 7 | 8 | 1 | 16 |
| A cost compared against a baseline | 28 | 8 | 1 | 37 |

- 57 of the 128 studies report none of the seven costs.
- 27 report both training time and hardware, which a reader needs in order to estimate the cost.
- Only S176 measures energy (kWh and CO2).
- 8 studies run a human study, 6 of them with raters rather than players. The largest has 20 people. In I230 (11 players) people use the generated world, and in S392 people play inside it.
- 12 studies test memory or persistence.

These counts are lower bounds, because the extraction works on sentences: a cost given only in a table or figure can be missed. Treat any count used in the paper as provisional until the 27 missing studies are coded and the team has spot-checked the Y and N calls.

## Still without full text (27)

Neither the published PDF nor an open copy could be found. All other fields are filled for these studies; the cost, metric, baseline and human-study fields are blank.

| ID | Screened by | Year | Title | DOI |
|---|---|---|---|---|
| I083 | Tarun | 2020 | Forward Model Learning for Motion Control Tasks | 10.1109/IS48319.2020.9199978 |
| S488 | Tarun | 2019 | Bootstrap estimated uncertainty of the environment model for model-based reinforcement learning | 10.1609/aaai.v33i01.33013870 |
| S366 | Tarun | 2022 | Planning in Stochastic Environments with a Learned Model | |
| S213 | Tarun | 2025 | Applying opponent and environment modelling in decentralised multi-agent reinforcement learning | 10.1016/j.cogsys.2024.101306 |
| S095 | Tarun | 2026 | Action-Conditioned Transformers for Decentralized Multi-Agent World Models | |
| S425 | Tarun | 2025 | Prefrontal meta-control incorporating mental simulation enhances the adaptivity | 10.3389/fncom.2025.1559915 |
| S023 | Tarun | 2024 | MVP-MCTS: Language Modelling a Flexible Multi-Agent Planning Framework | 10.1109/AIIM64537.2024.10934217 |
| S360 | Tarun | 2025 | Regularizing Model Predictive Control for pixel-based long-horizon tasks | 10.1016/j.asoc.2025.113377 |
| S311 | Tarun | 2025 | Improving Model-Based Reinforcement Learning by Converging to Flatter Minima | |
| S454 | Tarun | 2025 | Empowering Multimodal Large Language Model as A Small Rule-Abiding World Simulator | 10.1109/ISI65680.2025.11201203 |
| S162 | Tarun | 2025 | Leveraging World Model Disentanglement in Value-Based Multi-Agent Reinforcement Learning | 10.1109/IJCNN64981.2025.11228644 |
| S245 | Sameen | 2020 | Towards safe reinforcement-learning in industrial grid-warehousing | 10.1016/j.ins.2020.06.010 |
| S052 | Sameen | 2021 | ORACLE: End-to-End Model Based Reinforcement Learning | 10.1007/978-3-030-91100-3_4 |
| S389 | Sameen | 2025 | Improving Transformer World Models for Data-Efficient RL | |
| S133 | Sameen | 2022 | Robust Ensemble Adversarial Model-Based Reinforcement Learning | |
| I011 | Sameen | 2022 | MaxEnt Dreamer: Maximum Entropy Reinforcement Learning with World Model | 10.1109/IJCNN55064.2022.9892381 |
| S252 | Sameen | 2026 | World Model Anomaly Detection with a Latent Linear Prior | |
| S066 | Sameen | 2026 | Deriving a Data-Efficient, Generalist Agent Through World Models | 10.1109/ACCESS.2026.3726084 |
| S391 | Sameen | 2024 | An Empirical Analysis of Gumbel MuZero on Stochastic and Deterministic Einstein Würfelt Nicht | 10.1007/978-981-97-1711-8_25 |
| S225 | Sameen | 2024 | Sample Efficient Deep Reinforcement Learning With Online State Abstraction and Causal Transformer Model Prediction | 10.1109/TNNLS.2023.3296642 |
| S421 | Sameen | 2026 | Dual Process Dreamer: Fast and Slow Decision-Making with World Models | 10.5220/0014243200004052 |
| S145 | Sameen | 2025 | Modelling Competitive Behaviors in Autonomous Driving Under Generative World Model | 10.1007/978-3-031-72761-0_2 |
| S179 | Sameen | 2025 | Decentralized but Not Compromised: Modular Architecture with Refined Observation | 10.1109/IROS60139.2025.11245885 |
| S405 | Sameen | 2026 | Beyond Single-Speed Reasoning: Coordinating Fast and Slow Dynamics for Efficient Decision-Making | 10.1609/aaai.v40i31.39825 |
| S141 | Sameen | 2025 | Enhanced Imagination and Feature Balancing for Cooperative Multi-agent Reinforcement Learning | 10.1007/978-981-96-6954-7_11 |
| S455 | Sameen | 2023 | Become a Proficient Player with Limited Data through Watching Pure Videos | |
| S449 | Sameen | 2026 | NovaWM: An Action-Conditioned World Model for State Simulation in StarCraft II | 10.1145/3832928.3832995 |

To code one of these, extract its text into the text folder, re-run `extract_evidence.py`, read the new rows' cost sentences in `evidence_cost.json`, add any corrections to `coding_overrides.csv`, and rebuild.

## Notes on sources

- 57 studies are coded from the published PDF that was screened, and 71 from an open copy, usually the arXiv version. An arXiv version can differ from the published one. In particular, the S431 open copy is titled "WALL-E 2.0" while the screened record is titled "WALL-E".
- `model_use` and `audience` for S027 and S489 were set from the screening summaries.
