# Overview: numbers for the methods and results

Built from the final full-text decisions (team check of 14 December 2026). Rebuild with `python writing_notes/build_notes.py`.

## PRISMA flow (full-text stage)

| Step | Count |
|---|---|
| Reports sought for retrieval | 181 |
| Reports not retrieved | 3 |
| Reports assessed for eligibility | 178 |
| Reports excluded | 23 |
|   E1: Non-English, short, survey or opinion | 3 |
|   E3: No learned world model | 5 |
|   E4: No meaningful environment interaction or modeling | 2 |
|   E5: No meaningful evaluation | 3 |
|   E6: Out-of-scope domain | 10 |
| Studies included | 155 |

Earlier stages (identification, deduplication, title and abstract screening) are in the repository README and `screening_bundle/`.

## Included studies by category

| Category | Feeds | Main | Also useful for | Any |
|---|---|---|---|---|
| C1 Generation | RQ1 (techniques), RQ2 (what is generated) | 62 | 74 | 136 |
| C2 Interaction | RQ3 (actions and control) | 58 | 74 | 132 |
| C3 State and persistence | RQ2 (state, persistence, consistency) | 13 | 47 | 60 |
| C4 Evaluation: cost and benefit | RQ4 (costs), RQ5 (benefits) | 11 | 82 | 93 |
| C5 Synthesis: domain and challenges | Domain analysis and open challenges (all RQs) | 11 | 82 | 93 |

## Co-occurrence of categories

Each cell counts included studies tagged (main or also) with both categories.

|  | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| C1 | 136 | 116 | 55 | 81 | 83 |
| C2 | 116 | 132 | 51 | 74 | 84 |
| C3 | 55 | 51 | 60 | 45 | 37 |
| C4 | 81 | 74 | 45 | 93 | 71 |
| C5 | 83 | 84 | 37 | 71 | 93 |

## Publication year by main category

| Year | C1 | C2 | C3 | C4 | C5 | All |
|---|---|---|---|---|---|---|
| 2018 | 0 | 1 | 0 | 0 | 0 | 1 |
| 2019 | 0 | 2 | 0 | 0 | 1 | 3 |
| 2020 | 5 | 4 | 0 | 0 | 1 | 10 |
| 2021 | 5 | 4 | 1 | 0 | 0 | 10 |
| 2022 | 6 | 6 | 0 | 0 | 0 | 12 |
| 2023 | 10 | 6 | 1 | 2 | 1 | 20 |
| 2024 | 8 | 8 | 1 | 2 | 2 | 21 |
| 2025 | 19 | 19 | 7 | 5 | 3 | 53 |
| 2026 | 9 | 8 | 3 | 2 | 3 | 25 |

## Model family by period

Hand-assigned primary family (`study_tags.csv`).

| Model family | 2018-2021 | 2022-2023 | 2024 | 2025 | 2026 | All |
|---|---|---|---|---|---|---|
| Recurrent latent (RSSM, Dreamer family) | 1 | 7 | 3 | 11 | 5 | 27 |
| Transformer (token or latent) | 1 | 4 | 7 | 7 | 3 | 22 |
| Diffusion | 0 | 0 | 2 | 8 | 5 | 15 |
| State-space sequence model (S4, S5, Mamba) | 0 | 0 | 2 | 4 | 1 | 7 |
| Value-equivalent model with search (MuZero family) | 4 | 5 | 1 | 1 | 0 | 11 |
| CNN, VAE or GAN predictor | 11 | 3 | 1 | 3 | 2 | 20 |
| Feed-forward or ensemble dynamics | 6 | 5 | 2 | 3 | 2 | 18 |
| Other latent dynamics | 1 | 2 | 0 | 7 | 2 | 12 |
| Language model as world model | 0 | 2 | 1 | 6 | 2 | 11 |
| LLM- or search-synthesised program | 0 | 1 | 0 | 2 | 2 | 5 |
| Other (NeRF, spiking, causal, hybrid) | 0 | 3 | 2 | 1 | 1 | 7 |

## Prediction space by main category

| Predicts | C1 | C2 | C3 | C4 | C5 | All |
|---|---|---|---|---|---|---|
| Pixels or video | 13 | 11 | 8 | 4 | 0 | 36 |
| Latent state | 30 | 26 | 4 | 6 | 8 | 74 |
| Structured state (vector, grid, graph, text) | 14 | 19 | 1 | 1 | 2 | 37 |
| Executable code | 3 | 1 | 0 | 0 | 1 | 5 |
| 3D scene | 2 | 1 | 0 | 0 | 0 | 3 |

## Primary domain by main category

| Domain | C1 | C2 | C3 | C4 | C5 | All |
|---|---|---|---|---|---|---|
| Atari | 18 | 9 | 2 | 7 | 4 | 40 |
| Open-world games (Crafter, Minecraft) | 6 | 6 | 1 | 0 | 0 | 13 |
| Simulated control (DMC, MuJoCo, Gym) | 8 | 10 | 0 | 1 | 3 | 22 |
| Multi-agent games (StarCraft, MPE) | 6 | 9 | 0 | 0 | 1 | 16 |
| Board, puzzle and grid games | 5 | 5 | 1 | 1 | 1 | 13 |
| Driving simulators | 3 | 8 | 0 | 0 | 1 | 12 |
| 3D navigation (ViZDoom, DMLab, Memory Maze, Habitat) | 3 | 2 | 6 | 0 | 0 | 11 |
| Text and symbolic games | 7 | 1 | 0 | 0 | 0 | 8 |
| Procgen and 2D platformers | 2 | 5 | 0 | 0 | 0 | 7 |
| Real video with game or synthetic data, VR | 2 | 2 | 2 | 0 | 0 | 6 |
| Commercial 3D games | 0 | 0 | 1 | 2 | 0 | 3 |
| Other simulators | 2 | 1 | 0 | 0 | 1 | 4 |

## Publication type

Included: 118 conference papers, 37 journal articles.
