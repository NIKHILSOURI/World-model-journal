# C4 Evaluation: cost and benefit: Cost-benefit evaluation of interactive world models

Feeds RQ4 (costs), RQ5 (benefits). Scope: Costs (latency, FPS, GPU memory, compute, model size, training data) against benefits (quality, realism, controllability, persistence, generalisation), and how they are measured (FID, FVD, SSIM, LPIPS, action accuracy, human or playability studies).

## Synthesis notes

These notes are a first draft for the cost-benefit evaluation (RQ4 and RQ5). Numbers come from the screening summaries and notes; check each against the PDF before quoting. Only 11 studies have C4 as their main category, but 93 of the 155 carry it as main or also. The evidence for this section is therefore spread across the whole set, and the tables below collect the figures the screeners recorded.

### What is measured as cost

Cost is reported in five ways, and they are not interchangeable.

- **Training wall-clock time**, nearly always for one benchmark run on named hardware.
- **Model size** in parameters.
- **Training throughput**: frames collected or imagined per second while training.
- **Interactive frame rate and latency**: what a player would experience.
- **Decision time per move**, for planning agents.

The screening notes warn several times against mixing these. TWM's 653 frames per second is policy execution in Atari without the transformer \cite{robine2023transformer}. DIAMOND's training cost and its CS:GO model's 10 Hz come from different model sizes \cite{alonso2024diffusion}. STORM's training FPS is not a rendering speed \cite{zhang2023storm}.

| Study | Cost figure as reported | Hardware |
|---|---|---|
| SpeedyZero \cite{mei2023speedyzero} | human-level Atari 100k in 35 min; 14.5× faster than EfficientZero | distributed |
| SGF \cite{robine2025simple} | 1.5 h per Atari 100k run (estimated 3 h vs 12 h for DreamerV3 on V100) | one A100 |
| STORM \cite{zhang2023storm} | 4.3 h per run | one RTX 3090 |
| UniZero \cite{pu2025unizero} | about 4 h per Atari 100k run | one A100 80GB |
| TWM \cite{robine2023transformer} | 23.3 h per run | P100 |
| DIAMOND \cite{alonso2024diffusion} | about 2.9 days per run; 13M parameters (CS:GO model 381M at 10 Hz) | RTX 4090 |
| IRIS \cite{micheli2023transformers} | about 7 days with two games sharing one GPU, so about 3.5 GPU-days per game and seed; 5 seeds per game | 8 A100 40GB |
| MARIE \cite{zhang2024decentralized} | 1 to 4 days, 22 GB GPU memory | RTX 3090 |
| REM \cite{cohen2024improving} | imagination 15.4× faster than IRIS; under 12 h training | RTX 4090 |
| DRAMA \cite{wang2025drama} | 7M trainable parameters | |
| Smaller world models \cite{robine2023smaller} | 10.3M parameters vs 74M for SimPLe | |
| Mamba World Model \cite{cao2025mamba} | 19.7M parameters | |
| Director \cite{hafner2022deep} | about 20% more training time than DreamerV2 | |
| Sharpness-aware training \cite{ramasubramanian2025improving} | about 1.7× training time at equal batch size | |
| GameNGen \cite{valevski2025diffusion} | 20 FPS interactive (50 FPS distilled); trained on 128 TPU-v5e | one TPU-v5 |
| Genie \cite{bruce2024genie} | 11B parameters; about 1 FPS | |
| The Matrix \cite{feng2025matrix} | 2.7B parameters; 16 FPS | eight A100 |
| Generated Reality \cite{xie2026generated} | 11 FPS; 1.4 s latency | remote H100 |
| AnimeGamer \cite{jcheng2025animegamer} | 24 s per turn | |
| EMERALD \cite{burchi2025accurate} | 27 FPS data collection | RTX 3090 |
| Delta-IRIS \cite{micheli2024efficient} | 20 vs 2 FPS data collection (IRIS, 64 tokens) | |
| Spatial world model planner \cite{kayalbay2022tracking} | navigation at 15 Hz | |
| Dual Process Dreamer \cite{lmo2026dual} | 0.243 s vs 0.344 s per decision, same success | |
| Neuromorphic dreaming \cite{blakowski2025neuromorphic} | step time 18.4 → 36.8 ms with the world model | neuromorphic chip |

Only GameNGen, The Matrix and Generated Reality report a frame rate a player could use, and all three need data-centre accelerators. Energy is almost never measured. S-ORACLE is the only study that reports compute cost and CO2 footprint as outcomes \cite{andersen2024safe}. The neuromorphic study runs on low-power hardware, but its screening note says that no end-to-end energy saving is measured \cite{blakowski2025neuromorphic}.

### Scale

Three studies measure how scale changes quality. Pre-training on Bleeding Edge gameplay follows power laws in model size, data and compute, but the coefficients depend on the tokenizer, task and architecture \cite{pearce2025scaling}. On Atari, single-game transformer models fall into different scaling regimes, while one model trained on all 26 games improves monotonically with size \cite{kim2026probing}. Larger DreamerV3 models gave both higher scores and better data efficiency \cite{hafner2025mastering}. Going the other way, small models (7M to 20M parameters) stayed competitive on Atari 100k \cite{wang2025drama,robine2023smaller,cao2025mamba}.

### What is measured as benefit

Agent-facing studies measure benefit almost only through the agent's return or human-normalized score. Player-facing studies measure the world itself, with frame metrics (FID, FVD, LPIPS, PSNR, SSIM), controllability, rule-following and human judgement. Typical controllability and rule-following measures are Genie's ΔPSNR \cite{bruce2024genie}, action-to-motion accuracy \cite{wmenapace2022playable} and a rule-following score that rose from 0.112 to 0.612 for 2048 boards \cite{wang2025empowering}. Text-game models report next-state accuracy, for example 65.53% overall but 40.33% on actions that change the state \cite{wu2025rlvr}.

Human judgement appears in only 6 of the 155 studies:

- GameNGen viewers told real from generated three-second clips about half the time \cite{valevski2025diffusion}.
- UNBOUNDED and AnimeGamer were rated against other LLM game engines and generators \cite{li2025unbounded,jcheng2025animegamer}.
- 20 participants ranked revisit consistency \cite{wu2025video}.
- Experts rated generated text games \cite{wang2023bytesized32}.
- An 11-person VR study measured task accuracy \cite{xie2026generated}.

No study measured whether players enjoy a generated game or play it longer, so playability in the usual game-design sense is not yet tested.

### Atari 100k as the shared benchmark

Atari 100k is the closest thing to a common yardstick (26 games, 100k agent actions, 400k frames). The values below are as reported. They are not directly comparable: seeds, aggregation and game subsets differ, and some baselines are borrowed.

| Study | Mean HNS | Other aggregate | Note |
|---|---|---|---|
| TWM \cite{robine2023transformer} | 0.956 | median 0.505 | 5 runs |
| IRIS \cite{micheli2023transformers} | 1.046 | median 0.289, IQM 0.501 | 5 seeds |
| STORM \cite{zhang2023storm} | 1.223 (1.267 with one Freeway demo) | median 0.584 | 5 seeds |
| Hieros \cite{mattes2024hieros} | 1.20 | median 0.56, IQM 0.53 | 25 games, 3 seeds |
| DRAMA \cite{wang2025drama} | 1.05 | median 0.27 | 7M parameters |
| SGF \cite{robine2025simple} | 0.884 | | no pixel decoder |
| Generalist model \cite{kim2026deriving} | 1.15 | | per-game actor-critics |
| DyMoDreamer \cite{zhang2025dymodreamer} | 1.566 | | |
| TWISTER \cite{burchi2025transformer} | 1.62 | median 0.77 | 1.12 without the contrastive loss |
| EDELINE \cite{lee2025edeline} | 1.87 | | superhuman on 13 games |
| DreamerV3 with anomaly filter \cite{ikram2026world} | 1.21 (from 1.12) | | STORM 0.95 → 0.96 |

FICC reported a mean HNS of 1.184 after pretraining on 1M replay transitions plus 50k game steps, which is a different protocol \cite{ye2023become}. Sharpness-aware training raised TWISTER's mean by 27.6% on 20 games \cite{ramasubramanian2025improving}. A dynamic update-to-data ratio gave about four times DreamerV2's IQM \cite{dorka2023dynamic}.

### Benchmarks and measurement studies

C4 also contains studies whose contribution is a measurement. KnotGym shows that DreamerV3 untied 89.3% of four-crossing knots but tied only 4.1% \cite{chen2025knot}. The World Stability test measures scene drift under reversed camera actions \cite{kwon2026stable}. A Gumbel MuZero study shows that the benefit of fewer training simulations disappears in deterministic variants of a board game \cite{kuo2024empirical}. BYTESIZED32 proposes automatic metrics for generated games that agree with expert ratings \cite{wang2023bytesized32}.

### Problems with the evidence

Five problems recur:

- Cost and benefit are rarely reported together for the same model.
- Hardware differs across studies, and wall-clock figures are not normalized.
- Some aggregates hide large per-game spread. For example, UniZero's median rose while its mean fell \cite{pu2025unizero}.
- Interactive latency is measured only for player-facing models.
- Human studies are small (11 or 20 participants) and test short clips or single tasks.

### Tables and figures to prepare

- Cost table (start from the one above): cost type, value, hardware, what is being timed.
- Benefit metric taxonomy: game score, frame quality, controllability, consistency, human judgement, with counts.
- Atari 100k table with protocol columns, or a scatter of parameters against mean HNS for the studies that report both.

<!-- BEGIN GENERATED: rebuilt by build_notes.py, edit above this line -->

## Taxonomy table: main studies (11)

Model family, prediction space and domain are hand-assigned in `study_tags.csv`; check them before quoting counts.

| Cite key | Year | Model family | Predicts | Environments | Also useful for |
|---|---|---|---|---|---|
| `mei2023speedyzero` | 2023 | Value-equivalent model with search (MuZero family) | Latent state | Atari 100k | C2, C5 |
| `robine2023smaller` | 2023 | CNN, VAE or GAN predictor | Latent state | Atari (36 games) | C1, C2, C3, C5 |
| `cohen2024improving` | 2024 | Transformer (token or latent) | Pixels or video | Atari 100k | C1 |
| `kuo2024empirical` | 2024 | Value-equivalent model with search (MuZero family) | Latent state | Einstein Wurfelt Nicht | C1, C2, C5 |
| `blakowski2025neuromorphic` | 2025 | Other (NeRF, spiking, causal, hybrid) | Structured state (vector, grid, graph, text) | simplified Pong on neuromorphic chip | C1, C2, C5 |
| `chen2025knot` | 2025 | Recurrent latent (RSSM, Dreamer family) | Latent state | KnotGym rope simulator | C2, C5 |
| `pearce2025scaling` | 2025 | Transformer (token or latent) | Pixels or video | Bleeding Edge gameplay | C1, C5 |
| `robine2025simple` | 2025 | Other latent dynamics | Latent state | Atari 100k | C1 |
| `wang2025drama` | 2025 | State-space sequence model (S4, S5, Mamba) | Latent state | Atari 100k | C1, C3 |
| `kim2026probing` | 2026 | Transformer (token or latent) | Pixels or video | Atari 100k offline | C1, C2, C5 |
| `kwon2026stable` | 2026 | Diffusion | Pixels or video | CS:GO, DeepMind Lab | C3 |

**Main studies by model family:** Transformer (token or latent) 3; Value-equivalent model with search (MuZero family) 2; CNN, VAE or GAN predictor 1; Other (NeRF, spiking, causal, hybrid) 1; Recurrent latent (RSSM, Dreamer family) 1; Other latent dynamics 1; State-space sequence model (S4, S5, Mamba) 1; Diffusion 1.

**Main studies by primary domain:** Atari 7; Commercial 3D games 2; Board, puzzle and grid games 1; Simulated control (DMC, MuJoCo, Gym) 1.

## Study notes: main studies (11)

Summary and screening note as recorded at full-text screening. Numbers come from the papers via the screener; check the PDF before quoting.

### SPEEDYZERO: MASTERING ATARI WITH LIMITED DATA AND TIME

`mei2023speedyzero` · Mei et al. (2023) · 11th International Conference on Learning Representations, ICLR 2023 · corpus S124 · screened by Nikhil · also useful for C2, C5

**Summary.** SpeedyZero: distributed system built on EfficientZero (MuZero-style learned latent dynamics with MCTS) with Priority Refresh and Clipped LARS to keep large-batch training stable. On Atari 100k it matches EfficientZero's sample efficiency with a 14.5x wall-clock speedup, reaching human-level scores in 35 minutes with 300k samples.

**Screening note.** ICLR 2023, 16 pp. Atari 100k. Cost (wall-clock) is the lead contribution.

### Smaller World Models for Reinforcement Learning

`robine2023smaller` · Robine et al. (2023) · Neural Processing Letters · corpus S464 · screened by Sameen · also useful for C1, C2, C3, C5

**Summary.** A compact model learns how Atari games respond to actions and uses those predictions to train a player. Across 36 games, it performs comparably to the selected SimPLe baseline while using 10.3 million parameters versus 74 million.

**Screening note.** Comparison uses a selected SimPLe variant, not its strongest result across all variants; baseline scores and runtime are taken from prior work. Imagined episodes terminate after 50 steps rather than learned termination. Rollouts show disappearing or duplicated objects and incorrect counters; results vary across seeds.

### Improving Token-Based World Models with Parallel Observation Prediction

`cohen2024improving` · Cohen et al. (2024) · Proceedings of Machine Learning Research · corpus S291 · screened by Tarun · also useful for C1

**Summary.** REM represents the next Atari image as a set of codes. It uses the action and recent images to predict all the codes for the next image together. The simulated sequences used to train the agent ran 15.4 times as fast as with IRIS, which predicts one code at a time. The trained agent beat the human reference on 12 of 26 Atari 100k games.

**Screening note.** The Retentive Environment Model predicts all tokens of the next Atari observation in parallel from observation history and an action. This removes serial token generation within each imagined step. The runtime comparison on an RTX 4090 reports a 15.4× rollout speedup and training in under 12 hours. REM exceeds the human reference on 12 of 26 Atari 100k games. The speed measurement is for training-time imagination.

### An Empirical Analysis of Gumbel MuZero on Stochastic and Deterministic Einstein Würfelt Nicht!

`kuo2024empirical` · Kuo et al. (2024) · Communications in Computer and Information Science · corpus S391 · screened by Sameen · also useful for C1, C2, C5

**Summary.** The study varies how much search a MuZero player performs during training for Einstein Würfelt Nicht. In the stochastic game, the player trained with six simulations wins 55% against one trained with 50, when both use 50 simulations at test time. The advantage disappears in deterministic variants.

**Screening note.** Full collected conference chapter; published 2024 for TAAI 2023. Uses an existing combined Gumbel/Stochastic MuZero learned dynamics model, which qualifies under the scope ruling. Simulation counts concern training: original EWN compares m6n6 with m6n50, with both evaluated at n=50. No-dice variants compare 18 with 50 training simulations and also change the branching factor. Random-board evaluations use 1,440 games; fixed-board evaluations use 100 with softmax action sampling. Independent training repetitions and confidence intervals are not specified. Table 2 shows deterministic-variant underperformance, not zero wins in all four. Do not infer a deployment speedup, memory horizon, cross-game generalization or sole causal mechanism from these results.

### Neuromorphic dreaming as a pathway to efficient learning in artificial agents

`blakowski2025neuromorphic` · Blakowski et al. (2025) · Neuromorphic Computing and Engineering · corpus S341 · screened by Sameen · also useful for C1, C2, C5

**Summary.** A spiking neural network predicts the results of actions so an agent can practice simplified Pong on a neuromorphic chip. Across ten runs per condition, the average final return rises from −0.2380 to 0.3580, and step time increases from 18.4 to 36.8 milliseconds.

**Screening note.** Twelve-page collected file includes a publisher cover; subtract one for article page numbers. In-scope Pong game evaluated using neuromorphic compute hardware, not a physical robot. Four state variables and 100-frame episodes simplify the task; this is not pixel-based full-game Atari evaluation. Ten runs per condition; reported final returns average the last 50 games. Figure 3 dashed curves are means; solid curves are 80th percentiles. Only readouts learn on the host computer; both policies use 510 hidden neurons and dreaming adds a separate 510-neuron model. Policy learning rates differ: 0.004 baseline versus 0.002 dreaming. Step times are 18.4/36.8 ms; no end-to-end energy saving is measured. Separate supplementary fidelity plots were not included in the collected file. The 100/50-frame schedule is not a memory horizon.

### Knot So Simple: A Minimalistic Environment for Spatial Reasoning

`chen2025knot` · Chen and Artzi (2025) · Advances in Neural Information Processing Systems · corpus S196 · screened by Tarun · also useful for C2, C5

**Summary.** KnotGym is a rope simulator. Agents use images and apply forces to points on the rope to untie a knot, tie one from a loop, or match a different knot shown in an image. After one million steps, DreamerV3 untied 89.3% of knots with four crossings in the training set. It succeeded on only 4.1% of the tying tasks and 5.4% of the tasks that required changing one knot into another.

**Screening note.** Team ruling, 14 December 2026: include confirmed. Evaluates standard learned world models (DreamerV3, TD-MPC2) on an interactive benchmark (ruling 3). KnotGym is a physics benchmark in which agents apply forces to deform ropes. DreamerV3 and TD-MPC2 are trained and evaluated as action-responsive, learned-model agents within it. At 1M steps on four-crossing training knots, DreamerV3 reached 89.3% for untying, 4.1% for tying and 5.4% for conversion. The gap indicates how much the task definition affects apparent competence.

### Scaling Laws for Pre-training Agents and World Models

`pearce2025scaling` · Pearce et al. (2025) · Proceedings of Machine Learning Research · corpus S308 · screened by Nikhil · also useful for C1, C5

**Summary.** Scaling-law study of pre-training for world modelling (VQGAN-tokenised transformer predicting next-frame tokens from past frames and discretised actions) and behaviour cloning, mainly on human gameplay of the 4v4 game Bleeding Edge, with a robotics (RT-1) check. Finds LLM-like power laws between loss, model size, data and compute, but the coefficients depend strongly on the tokenizer, task and architecture, which changes the optimal model and data sizes.

**Screening note.** ICML 2025 (PMLR 267), 21 pp. Bleeding Edge game data (main) + RT-1 robot data (appendix). Domain passes on the game.

### SIMPLE, GOOD, FAST: SELF-SUPERVISED WORLD MODELS FREE OF BAGGAGE

`robine2025simple` · Robine et al. (2025) · 13th International Conference on Learning Representations, ICLR 2025 · corpus S349 · screened by Tarun · also useful for C1

**Summary.** SGF uses recent Atari images and actions to predict the next game state in a compact form. The agent trains on those predictions without the model having to draw the screen. On Atari 100k, its average score was 88.4 on a scale where 100 is the human reference. Training took 1.5 hours on one NVIDIA A100 GPU.

**Screening note.** SGF stacks recent images and actions to predict the next latent state for Atari without a pixel reconstruction objective. The lightweight design uses short context and assumes image observations. The Atari 100k mean human-normalized score was 88.4%. Training took 1.5 hours on an A100. Hardware-adjusted estimates on a V100 were 3 hours for SGF and 12 for DreamerV3.

### DRAMA: MAMBA-ENABLED MODEL-BASED REINFORCEMENT LEARNING IS SAMPLE AND PARAMETER EFFICIENT

`wang2025drama` · Wang et al. (2025) · 13th International Conference on Learning Representations, ICLR 2025 · corpus S215 · screened by Tarun · also useful for C1, C3

**Summary.** DRAMA turns Atari images into a compact game state. It uses a sequence model called Mamba-2 to predict how that state changes after each action. The agent trains on those predicted situations. The world model has 7 million trainable parameters. On Atari 100k, it scored 105 on average on a scale where 100 is the human reference. Sampling training experiences uniformly gave a score of 80.

**Screening note.** Mamba-2 is the sequence backbone of a latent world model that predicts future observations from Atari actions. Imagined rollouts train the policy. Grid World tests probe retention as the sequence length changes. The world model has 7M trainable parameters. The Atari 100k mean and median human-normalized scores are 105% and 27%. Uniform sampling gives an 80% mean with a similar median, so the score also reflects the sampling method.

### Probing the Impact of Scale on Data-Efficient, Generalist Transformer World Models for Atari

`kim2026probing` · Kim (2026) · Transactions on Machine Learning Research · corpus S443 · screened by Nikhil · also useful for C1, C2, C5

**Summary.** Scaling study of a minimalist transformer world model on Atari 100k trained on fixed offline expert datasets. Single-game models fall into distinct scaling regimes (some get better when overparameterised, others lose fidelity), while one model trained jointly on all 26 games scales monotonically everywhere; policies trained purely inside the model reach a median expert-random-normalised score of 0.770.

**Screening note.** TMLR 2026 (journal), 33 pp. Atari. Main contribution is measurement of model scale vs fidelity.

### Toward stable world models: Measuring and addressing world instability in generative environments

`kwon2026stable` · Kwon et al. (2026) · Pattern Recognition · corpus S276 · screened by Tarun · also useful for C3

**Summary.** The World Stability test moves a camera in a generated game scene, then reverses the controls to return to the starting viewpoint. The two views are compared to see if the model kept the scene consistent. On Counter-Strike, the best tested setup lowered the visual difference from 0.879 to 0.732 on the LPIPS scale.

**Screening note.** The World Stability test applies a sequence of camera actions and then their inverses to action-conditioned video models. It measures the difference between the generated start and return views as evidence of scene drift. Tests cover CS:GO and DeepMind Lab. On CS:GO, the strongest configuration reduced closed-loop LPIPS from 0.879 to 0.732. The protocol depends on an action with a meaningful inverse, limiting use for irreversible world changes.

## Also relevant to this category (82)

Studies with another main category that the screener also marked as useful here.

| Cite key | Year | Main | Summary |
|---|---|---|---|
| `serban2020bottleneck` | 2020 | C1 Generation | The Bottleneck Simulator groups similar game states, learns how actions move between groups, and uses those predictions for practice. In Home World, the best setting completes an average of 63.3% of games versus 57.5% for state abstraction and 30.1% for the starting Q-learning player. |
| `andersen2021increasing` | 2021 | C1 Generation | DVAE-SWAGAN: Dreaming Variational Autoencoder extended with GAN training and stochastic weight averaging that predicts the next game state from the current state and action, so RL agents (DQN, TRPO, PPO) can train on generated experience. Tested in the authors' new Deep Maze game and Deep Line Wars; agents trained only on artificial data reach 89-96% of optimal path performance on 21x21 mazes (versus 64-78% with the plain DVAE). |
| `andersen2021oracle` | 2021 | C1 Generation | ORACLE learns how actions change observations, rewards, and costs, then trains several policies inside the model and combines their choices by voting. Its best reported settings converge at 390,000 steps in CartPole, 600,000 in DeepRTS Deathmatch, and 725,000 in HalfCheetah. |
| `scholz2021improving` | 2021 | C1 Generation | The method adds two training objectives to MuZero so its learned state better reflects what the agent observes and how that changes. Together, they raise mean return from 281.42 to 410.59 on CartPole and from −34.86 to 100.46 on LunarLander. |
| `jain2022robust` | 2022 | C1 Generation | The models learn which parts of an environment’s internal representation to update after an action and carry the rest forward. In BringBackShapes without distractors, the share of visited objects left unscored falls from 14.67% with DreamerV2 to 1.38% with VSG. |
| `schiewer2022modular` | 2022 | C1 Generation | The method learns separate models of how actions change each task. Across three gridworld and two ViZDoom tasks, it reduces confusion between tasks and beats a same-size shared model on two gridworld tasks and both ViZDoom tasks. |
| `wmenapace2022playable` | 2022 | C1 Generation | Playable Environments learns how objects move in response to user actions and renders the result from a controllable camera. In its tennis benchmark, it reaches 95.7% accuracy in matching actions to motion versus 73.5% for the best corresponding CADDY result. It also tests Minecraft viewpoints. |
| `deac2023equivariant` | 2023 | C1 Generation | Equivariant MuZero learns game dynamics that account for rotations, letting the planner apply what it learned to rotated layouts. In MiniPacman and Chaser, it earns higher returns than standard MuZero on rotated and unfamiliar mazes. |
| `micheli2023transformers` | 2023 | C1 Generation | IRIS compresses Atari images into tokens and predicts new frames, rewards, and when the game ends in response to actions. Across 26 games with 100,000 real actions each, it reaches an average human-normalized score of 1.046 and exceeds the human reference on ten games. |
| `robine2023transformer` | 2023 | C1 Generation | A Transformer learns to predict future Atari states, rewards, and when episodes end. An agent trains on those simulated outcomes. Across 26 games at 100,000 interactions each, it reaches a mean human-normalized score of 0.956 and a median of 0.505. |
| `wang2023bytesized32` | 2023 | C1 Generation | BYTESIZED32: corpus of 32 reasoning-focused text games (20k lines of Python) used as in-context templates for GPT-4 to generate new task-specific text games, i.e. explicit, interactive world models expressed as code. GPT-4 produces runnable games on unseen topics 28% of the time, rising to 57% with self-reflection on errors; new automated metrics for technical validity, specification compliance, winnability and physical/commonsense fidelity agree well with expert human ratings. |
| `ye2023become` | 2023 | C1 Generation | FICC learns how actions change a game by watching videos without action labels, then adapts those predictions for planning. Across 26 Atari games, mean human-normalized score is 1.184 versus 0.638 for EfficientZero trained from scratch, after replay pretraining and 50,000 downstream steps per game. |
| `zhang2023storm` | 2023 | C1 Generation | STORM uses a Transformer to predict what happens after Atari actions and train a player on those predictions. Across 26 games, mean human-normalized score is 126.7% with one Freeway demonstration and 122.3% without it. Training takes 4.3 hours on one RTX 3090. |
| `alonso2024diffusion` | 2024 | C1 Generation | DIAMOND generates Atari frames in response to actions using a diffusion model, giving an agent a place to practice. Across 26 games, it raises the mean human-normalized score over STORM, with a much smaller improvement in the middle half of scores. |
| `bruce2024genie` | 2024 | C1 Generation | Genie: 11B-parameter generative interactive environment trained unsupervised on 30k hours of Internet 2D-platformer videos, made of a spatiotemporal video tokenizer, an autoregressive dynamics model and a latent action model with 8 discrete actions learned without action labels. From a text-generated image, sketch or photo it produces a playable, frame-by-frame controllable world (about 1 FPS); evaluated with FVD and a controllability metric (delta-PSNR), with scaling ablations, and latent actions transfer to behaviour cloning in unseen CoinRun levels. |
| `lan2024sample` | 2024 | C1 Generation | AMPL groups similar states and uses a Transformer to predict what happens after an action and what reward follows. Agents learn from those predictions. The method records the highest mean score on 14 of 26 Atari games and improves learning on the tested simulated control tasks. |
| `micheli2024efficient` | 2024 | C1 Generation | Delta-IRIS predicts what changes between game frames after the player acts. It represents those changes with codes and uses them to draw the next frame. In Crafter, a game about gathering resources and making tools, it scored 16.1 after 10 million frames, versus 15.1 for DreamerV3 XL. It also collected game frames during training ten times as fast as the IRIS baseline that used 64 codes per frame. |
| `qiao2024mind` | 2024 | C1 Generation | The study finds that world models can become biased toward early training experience and tests periodically resetting their weights. Resets help most when early overfitting is pronounced. On DeepMind Control tasks, the aggregate score improves slightly, with overlapping 95% confidence intervals. |
| `zhang2024decentralized` | 2024 | C1 Generation | MARIE shares information across agents to predict the consequences of their actions and generate practice for their policies. In one StarCraft II scenario, it reaches a 78.4% win rate at 200,000 steps versus 13.4% for MAMBA. It also tests simulated multi-agent control. |
| `zhang2024language` | 2024 | C1 Generation | EMMA-LWM uses a text manual to connect game objects and actions to their likely outcomes. On the hardest MESSENGER-WM split, precision for predicting nonzero rewards rises from 0.50 to 0.70, and average return rises from 0.30 to 0.62 under the reported imitation setup. |
| `burchi2025accurate` | 2025 | C1 Generation | EMERALD: Dreamer-style world model with a spatial latent state and a MaskGIT transformer predictor that generates accurate latent trajectories conditioned on actions, so the agent trains in latent space without decoding pixels. On Crafter (10M steps) it scores 58.1% versus 50.5% for human experts and 42.5% for Delta-IRIS, unlocks all 22 achievements, and collects 27 FPS on an RTX 3090 (faster than Delta-IRIS). |
| `burchi2025transformer` | 2025 | C1 Generation | TWISTER teaches a Transformer to distinguish likely future states from alternatives and lets the agent practice inside the model. In 26 Atari games at 100,000 interactions each, the mean human-normalized score rises from 112% to 162% compared with the same model without that prediction objective. |
| `cheng2025scaling` | 2025 | C1 Generation | JOWA trains one Transformer to predict the effects of actions and estimate how valuable those actions are, then searches possible moves. On 15 Atari games using prerecorded data, its middle-half average human-normalized score is 78.9% versus 50.2% for EDT. |
| `dedieu2025improving` | 2025 | C1 Generation | The study improves how a Transformer represents images and predicts their changes after actions, then uses those predictions for practice. After one million Craftax-classic steps, the agent reaches 69.66% normalized reward and a 31.77% achievement score. It beats the cited human reward while trailing human achievement scores. |
| `hafner2025mastering` | 2025 | C1 Generation | DreamerV3: a single-configuration world-model agent (RSSM with robustness tricks such as symlog, free bits, return normalisation) that learns by imagining futures. Across 150+ tasks (Atari, ProcGen, DMLab, DMC, Crafter, BSuite, Minecraft) it beats specialised methods, is the first to collect diamonds in Minecraft from scratch without human data, and larger models give both higher scores and better data efficiency. |
| `li2025unbounded` | 2025 | C1 Generation | UNBOUNDED: a 'generative infinite game' of character life simulation where a distilled LLM generates game mechanics, narrative and state (hunger, energy, fun) from the player's natural-language input, and a diffusion model with a dynamic regional IP-Adapter draws the character consistently across new environments, refreshing about once per second. Evaluated with automatic consistency metrics and human evaluation against GPT-4o and other LLM game engines; comparable or better quality and better character and environment consistency. |
| `pu2025unizero` | 2025 | C1 Generation | UniZero keeps the current observation separate from its history of earlier actions and observations, giving its planner a clearer basis for predicting what happens next. Across Atari games, the median human-normalized score rises from 0.13 to 0.22 compared with reproduced MuZero, while the mean falls. |
| `shahane2025training` | 2025 | C1 Generation | VAE + GAN encoder-decoder with a GRU latent world model that predicts the next latent state from the current state and action, trained self-supervised. Reported on CARLA, DeepMind Control and a 2D maze: about 22% lower prediction MSE than a World Models baseline, SSIM 0.86 vs 0.79, 15% higher Inception Score and FID 24.1 vs 27.8. |
| `valevski2025diffusion` | 2025 | C1 Generation | GameNGen generates DOOM frames in response to player actions at 20 frames per second on one TPU. When shown pairs of three-second clips sampled after several minutes of generation, viewers identified the real game about half the time. |
| `wang2025dyn` | 2025 | C1 Generation | Dyn-O: object-centric world model that extracts slots from pixels and predicts next-step slots with a state-space model conditioned on the action, splitting each slot into static and dynamic parts. On Procgen games it beats DreamerV3 on rollout accuracy (PSNR, LPIPS, FVD) and allows fine-grained edits to imagined trajectories. |
| `wang2025empowering` | 2025 | C1 Generation | The model gets an image of a 2048 board and a written move, such as sliding the tiles left. It generates an image of the board after that move. Adding descriptions of what changed during training raised the rule-following score from 0.112 to 0.612. The generated images were also closer to the reference images. The image difference score, FID, fell from 516 to 92. |
| `wu2025rlvr` | 2025 | C1 Generation | In a text game, the model reads the current game state and a player action, then predicts what the game says changed. It gets training feedback when its answer matches the expected next state. The 7-billion-parameter model’s test accuracy rose from 51.76% to 65.53%. It got 40.33% right in the harder cases where the action actually changed the state. |
| `zhou2025wall` | 2025 | C1 Generation | WALL-E learns rules about objects and actions from previous interactions and uses them to improve a language model’s predictions for planning. It reports a 15.3% achievement score in Mars and solves 98% of the 134 household tasks tested in ALFWorld. |
| `goel2026finite` | 2026 | C1 Generation | Finite Automata Extraction (FAE): learns a neuro-symbolic game world model as readable programs in a new DSL (Retro Coder) from a single gameplay video, with rules saying how each sprite reacts to the player-controlled entity and to other sprites (e.g. ghosts follow Pac-Man, pellets vanish when touched). On Pac-Man and River Raid it predicts frames far better than GameGAN at this tiny data budget (FID 0.23-0.28 vs about 10) and gives more general code (about 2 vs 73 conditions) than Game Engine Learning. |
| `kim2026deriving` | 2026 | C1 Generation | One model predicts what happens after an action and helps train a separate player for each game. Across 26 Atari games, the average human-normalized score is 1.15. In a separate 3D task, the agent places an average of 1.86 out of two boxes. |
| `kli2026dynamic` | 2026 | C1 Generation | Lightweight pipeline that turns monocular video into an interactive world model: a depth- and mask-guided NeRF (with a new depth contrastive loss) reconstructs objects, controllable deformation fields let users move, rotate, scale and recolour any object in real time, and a physics engine adds physical interaction, giving editable environments for UAV and robot training. On Replica and Cube-Diorama it beats vMAP, RO-MAP and COLMAP on reconstruction accuracy and completeness, and builds worlds faster and lighter than game-engine pipelines (also shown on a new 10,000-image UAV-Recon aerial dataset). |
| `wang2026beyond` | 2026 | C1 Generation | The model pairs fast and slow predictions of what happens after an action. When those predictions disagree, the agent is encouraged to explore. It reports stronger returns across driving, simulated control, and Atari tests. In variable-weather CARLA, it scores 606 versus TWISTER’s 501. |
| `zhang2026novawm` | 2026 | C1 Generation | NovaWM predicts where units will be and how the StarCraft II state will change five seconds after an action. It improves enemy-position predictions over StarWM. In a small gameplay test, an agent using NovaWM wins five of 20 games versus two with a zero-shot model. |
| `pan2019policy` | 2019 | C2 Interaction | POME uses a learned next-state model to identify surprising outcomes and encourage a PPO agent to explore them. Its fixed exploration bonus beats published PPO scores in 33 of 49 Atari games. A bonus that decreases over time beats PPO in 32. |
| `andersen2020safe` | 2020 | C2 Interaction | The method predicts how actions change a warehouse or game and lets an agent practice in those simulations. Across warehouse, Atari, and strategy-game tests, it often reduces events marked by negative rewards. Longer predictions become less reliable, and two DeepLineWars settings fail to converge. |
| `hamrick2021role` | 2021 | C2 Interaction | MuZero tries possible moves in a learned model before deciding which one to make. The study varies how far ahead it searches and whether it uses search during training or only when playing. In Atari, Go, and simulated control tasks, search helped most during training. Searching just a few moves ahead often worked as well as searching deeper. Search alone gave little help on unfamiliar tasks. |
| `foffano2022robust` | 2022 | C2 Interaction | REAL trains a player against difficult simulated outcomes by letting an adversary choose which of three learned models predicts each move. Across Frozen Lake, CartPole, and Pendulum, it reports the clearest gain over averaging the models on CartPole. |
| `hafner2022deep` | 2022 | C2 Interaction | Director splits decisions between a manager that sets goals and a worker that acts in a learned world model. It learns some Ant maze and Pin Pad tasks where flat agents fail, with about 20% more training compute time than DreamerV2. |
| `hma2022maxent` | 2022 | C2 Interaction | MaxEnt Dreamer encourages an agent to explore while it practices in a model that predicts the consequences of its actions. Across ten visual control tasks at 500,000 steps, it averages 876 points versus 711 for the reproduced Dreamer baseline. |
| `kayalbay2022tracking` | 2022 | C2 Interaction | Real-time navigation by planning (A*) in a learned 3D spatial world model built with differentiable rendering from RGB-D, combined with a learned agent dynamics prior and a point-to-plane pose tracker for state estimation. In six ViZDoom levels built from human-designed floor plans it reaches up to 92% navigation success at 15 Hz under stochastic continuous dynamics. |
| `sasso2023posterior` | 2023 | C2 Interaction | PSDRL: scalable posterior sampling for deep RL that keeps uncertainty over a latent state-space world model (Bayesian last layer on the transition model) and plans continually with a value function on sampled models, giving deep exploration. On 55 Atari games (1M steps) it clearly beats earlier scalable posterior-sampling methods and is competitive with DreamerV2 in sample efficiency and wall-clock time. |
| `zhang2023dyna` | 2023 | C2 Interaction | Dyna-Validator predicts Atari frames and rewards, then filters out unreliable simulated experiences before an agent learns from them. In ten games, the paper reports the best scores over five runs. On MsPacman, it reaches 7,563.21 versus 896.30 for Dyna-DQN. |
| `barde2024model` | 2024 | C2 Interaction | MOMA-PPO learns from recorded interactions to predict what happens when several agents act together, then trains their individual policies in simulation. It matches or exceeds reported model-free averages on the tested cooperative tasks, including a normalized return of 1.42 versus 1.33 in one simulated Ant task. |
| `capone2024biologically` | 2024 | C2 Interaction | A spiking neural network predicts what happens after each action and lets a player practice through imagined experience. The agent learns simplified Pong faster than when it practices only in the game. It also improves at Boxing when the model uses compressed images. |
| `mattes2024hieros` | 2024 | C2 Interaction | Hieros learns several levels of decision-making, with higher levels proposing goals and lower levels choosing actions inside learned dynamics. In the assessed version, it achieves a mean human-normalized score of 120% and a median of 56% across 25 Atari games at 100,000 actions each. |
| `menapace2024promptable` | 2024 | C2 Interaction | Promptable Game Models: a masked-diffusion animation model predicts future, past or interpolated game states from player poses, object positions and detailed text actions, and a NeRF-based synthesis model renders the scene from any viewpoint with controllable style. Tested on new annotated Minecraft and broadcast-tennis datasets; better rendering quality (FID, LPIPS, FVD) than earlier neural video game simulators, plus text-driven action reasoning such as 'make the opponent miss'. |
| `schmidt2024act` | 2024 | C2 Interaction | LAPO infers actions from gameplay recordings and learns to predict what those actions will do. In 16 Procgen games, it recovers expert-level performance on average within four million online interactions. With fewer than 256 labeled examples, its offline setup matches PPO trained from scratch for four million steps. |
| `abbood2025durable` | 2025 | C2 Interaction | DURABLE-RL learns several models of how actions change the environment and aims to use imagined practice when the predictions are reliable. The paper reports better results on Atari and MuJoCo, but conflicting tables and unclear cross-task averaging leave the size of the gains unresolved. |
| `ahmed2025synthesizing` | 2025 | C2 Interaction | TheoryCoder uses GPT-4o to write and revise Python models of how game actions change the world. It uses those models for planning in four game environments, completing each reported curriculum with seven or fewer model-writing calls versus 19 to 49 calls for direct planning. |
| `guzel2025imagined` | 2025 | C2 Interaction | IMAC (Imagined Autocurricula): trains agents entirely inside a diffusion world model (DIAMOND-style EDM) learned from offline data, using Unsupervised Environment Design to build an automatic curriculum over imagined worlds and rollout lengths. On procedurally generated Procgen games it transfers better to held-out environments than offline RL and world-model baselines despite a narrower training dataset; compute time per stage is reported. |
| `li2025regularizing` | 2025 | C2 Interaction | The planner starts from an image and uses a learned model to try different sequences of moves. It also estimates how good the predicted situation will be at the end of each sequence. In Cup Catch, the agent moves a cup to catch a ball. After 100,000 steps, the method scored 931 versus 635 for TD-MPC, the comparison planner. |
| `liu2025world` | 2025 | C2 Interaction | DLLM (Dreaming with LLMs): a DreamerV3-style multimodal world model whose imagined rollouts receive extra intrinsic reward when they match subgoal hints proposed by an LLM (e.g. GPT-4), steering exploration in sparse-reward, long-horizon tasks. Beats recent intrinsic-reward and LLM-guided methods on HomeGrid, Crafter and Minecraft by 41.8%, 21.1% and 9.9% respectively. |
| `qiao2025modelling` | 2025 | C2 Interaction | The method learns from Argoverse driving records, then trains agents to respond to one another in a simulated traffic model. Tests across four held-out scenarios generally show smaller gaps from the target measure of strategic balance, with examples of competitive merging. |
| `savov2025exploration` | 2025 | C2 Interaction | AutoExplore uses the world model’s uncertainty to guide what gameplay it collects. On Adventure Island II, a model trained with those examples predicts the next frame more accurately than one trained with randomly collected gameplay. |
| `wang2025decentralized` | 2025 | C2 Interaction | MARO trains StarCraft agents on a shared world model, then lets each act using only its local observations. On the SMAC Corridor map, it reports an 86.8% win rate at 400,000 steps versus 71.0% for MARIE. One timing test also finds faster decisions than centralized MARO. |
| `xu2025enhanced` | 2025 | C2 Interaction | EIFB combines predicted outcomes with the current game state to help agents learn to cooperate. Across Predator-Prey and six StarCraft scenarios, gains vary. With QPLEX, median win rates rise from 25% to 92% on one map and fall from 41% to 5% on another. |
| `kazantzidis2026safe` | 2026 | C2 Interaction | DROPJ: learns a World-Models-style VAE + MDN-RNN world model from reward-free trajectories; a human then plays the game inside this 'dream world' to produce trajectories, gives preferences and safety justifications over segment pairs, and the learned reward drives MPC in the model. Tested on Gym Car Racing; user-played dream trajectories cut the compute for generating queries and improve deployment return, and justifications give safer policies than preferences alone. |
| `lmo2026dual` | 2026 | C2 Interaction | Dual Process Dreamer uses a model of Sokoban to decide when to trust a fast policy and when to search more carefully. On 250 generated puzzles, it matches search-only success at 92% and reduces the reported trimmed average decision time from 0.344 to 0.243 seconds. |
| `xie2026generated` | 2026 | C2 Interaction | Generated Reality uses a video model to update a virtual scene in response to head and hand movements. In an 11-person VR study, participants complete tasks with 71.2% accuracy versus 3.0% for the baseline. The system generates 11 frames per second with 1.4 seconds of latency. |
| `samsami2024mastering` | 2024 | C3 State and persistence | In Memory Maze, an agent has to find objects it saw earlier while moving through a 3D maze. Recall to Imagine gives its world model a way to keep information for longer and use it when predicting the effects of later moves. After 400 million steps, it beat the reported human reference on the 9×9, 11×11 and 13×13 mazes. |
| `cao2025mamba` | 2025 | C3 State and persistence | Mamba World Model (MWM): replaces the RNN or Transformer in a Dreamer-style world model with Mamba, giving long histories at O(1) inference cost, plus a new entropy term for sample efficiency. Beats DreamerV3, STORM and DRAMA on large MiniGrid Memory tasks and matches them on Atari 100k with a 19.7M-parameter model and shorter training time than other PyTorch MBRL methods. |
| `feng2025matrix` | 2025 | C3 State and persistence | The Matrix generates video as a player steers through a scene. The authors showed runs lasting about an hour at 720p, with settings learned from games including Forza Horizon 5 and Cyberpunk 2077. The fastest version reached 16 frames per second on eight A100 GPUs. In the Forza Horizon 5 test, the speedup reduced the visual quality of the generated video. |
| `lee2025edeline` | 2025 | C3 State and persistence | EDELINE: diffusion world model that adds a Mamba state-space backbone to the diffusion predictor (replacing DIAMOND's fixed frame context), giving linear-time memory and unified reward and termination heads. Tested on Atari 100k (mean human-normalised score 1.87, superhuman on 13 games), memory-demanding Crafter and 3D ViZDoom; beats DIAMOND, DreamerV3 and other world-model baselines. |
| `po2025long` | 2025 | C3 State and persistence | Action-conditioned autoregressive video diffusion world model that uses block-wise state-space model scanning for long-term memory plus dense local attention for frame-to-frame coherence. On Memory Maze and Minecraft spatial retrieval and reasoning tasks it keeps memory over much longer horizons than attention and Diffusion Forcing baselines while keeping constant per-frame cost, fast enough for interactive use. |
| `xiao2025worldmem` | 2025 | C3 State and persistence | WORLDMEM: action-conditioned diffusion-transformer world model (Diffusion Forcing) with a memory bank of past frames plus their states (pose, timestamp) and state-aware memory attention, so it can reconstruct previously seen places after large viewpoint or time gaps and model changes over time such as placed objects. On Minecraft (MineDojo) and RealEstate10K it beats Diffusion Forcing and other baselines on long-range PSNR, LPIPS and consistency. |
| `chen2026recurrent` | 2026 | C3 State and persistence | RAD (Recurrent Autoregressive Diffusion): action-conditioned diffusion transformer that adds an LSTM block after attention in each DiT layer as a fixed-size global memory, with full attention on overlapping sliding windows and no train-inference gap. On Memory Maze and Minecraft long-video generation it keeps scenes more consistent beyond the attention window than sliding-window, TTT and Mamba variants (better PSNR, LPIPS and VBench), with FLOPs analysis of the cost. |
| `ikram2026world` | 2026 | C3 State and persistence | The method teaches DreamerV3 and STORM to spot unusual transitions in simulated practice and ignore them when updating value estimates. Across 26 Atari games, DreamerV3’s average human-normalized score rises from 112% to 121%. STORM shows a smaller gain, from 95% to 96%. |
| `xu2026ucm` | 2026 | C3 State and persistence | UCM: video-diffusion world model that unifies camera-trajectory control and long-term memory by warping time-aware positional encodings of retrieved memory frames, trained on 500K+ monocular videos with point-cloud rendering used to fake scene revisits. On RealEstate10K, Tanks and Temples and the Unreal-Engine Context-as-Memory set it gives better camera accuracy and long-term scene consistency than Context-as-Memory, VMem and VWM, and is faster per frame. |
| `andersen2019model` | 2019 | C5 Synthesis: domain and challenges | DVAE-2: component-based Dreaming VAE that encodes states, learns their time dynamics conditioned on actions and generates artificial experience for model-based RL, motivated by safety-critical logistics. Introduces the Deep Warehouse simulator and tests on Deep Warehouse, Deep RTS, Deep Line Wars and CartPole; better sample efficiency than DQN and PPO (preliminary results, 12 trials). |
| `dorka2023dynamic` | 2023 | C5 Synthesis: domain and challenges | DreamerV2 learns how actions change a game. This method tests its predictions on recent gameplay kept out of training. It uses those errors to decide how often to update the model. On Atari 100k, the average of the middle half of the normalized scores was about four times as high as with DreamerV2’s fixed update schedule. |
| `andersen2024safe` | 2024 | C5 Synthesis: domain and challenges | S-ORACLE: safety-aware model-based RL that learns a VAE + stochastic recurrent state-space world model of observations, rewards, actions and safety costs, and trains a risk-aware policy in it. Tested on real-time strategy games (Deep RTS, ELF MiniRTS, MicroRTS, StarCraft II) and Deep Warehouse; better safety, lower compute cost and CO2 footprint than state-of-the-art baselines at similar performance. |
| `cardenas2025object` | 2025 | C5 Synthesis: domain and challenges | DreamerV2-OB: adds an object-location channel and a dual reconstruction loss so DreamerV2's latent world model explicitly learns where key objects are, studied in Atari MsPacman. With 10M frames it scores about 50% above the DreamerV2 baseline (around 3,000 points, much better per-frame efficiency than the 200M-frame original), and the object type supplied shapes behaviour: collectibles give aggressive play, own position gives cautious play, unlabelled ghosts hurt. Training-time costs are reported. |
| `ramasubramanian2025improving` | 2025 | C5 Synthesis: domain and challenges | The study changes how the world model trains so small changes to the model have less effect on its errors. The agent still uses the same planner. Across 20 Atari games, it raised TWISTER’s average human-normalized score by 27.6%. At the same batch size, training took about 1.7 times as long. |
| `zollicoffer2025novelty` | 2025 | C5 Synthesis: domain and challenges | Novelty detection for world-model agents: uses the mismatch between the DreamerV2 world model's predicted (hallucinated) states and the observed states, with KL-based bounds, to detect sudden changes in visuals or transition dynamics without hand-set thresholds. On MiniGrid, Atari and DeepMind Control novelties it gives lower false-positive rates and detection delay, higher AUC than standard and RL-specific novelty detectors, and runs in real time. |
| `alyahya2026arrow` | 2026 | C5 Synthesis: domain and challenges | ARROW: model-based continual RL that extends DreamerV3 with a memory-efficient replay design (a short-term FIFO buffer plus a long-term distribution-matching buffer) so the world model keeps earlier tasks while learning new ones. On task sequences without shared structure (Atari) and with shared structure (Procgen CoinRun variants) it forgets much less than model-free and model-based baselines with same-size buffers while keeping forward transfer. |
| `rodionov2026executable` | 2026 | C5 Synthesis: domain and challenges | A coding agent builds Python models of how games respond to actions, checks their predictions against observed outcomes, and uses them to plan moves. On 25 public ARC-AGI-3 games, GPT-5.5 with high reasoning solves 15 games versus eight for GPT-5.4 with the same setting. |
| `terver2026what` | 2026 | C5 Synthesis: domain and challenges | The study compares learned models that predict what an agent will see after a move. A planner uses those predictions to reach a target. In PointMaze the agent moves a ball to a goal. In Wall it may have to find a doorway between two rooms. The chosen design performed better overall than DINO-WM and V-JEPA-2-AC across the navigation and robot-manipulation tests. |

<!-- END GENERATED -->
