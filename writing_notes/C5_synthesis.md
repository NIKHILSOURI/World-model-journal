# C5 Synthesis: domain and challenges: Domain analysis and open challenges

Feeds Domain analysis and open challenges (all RQs). Scope: Where interactive world models are used (game genres, driving, VR, simulated control), end-to-end pipelines, and what still goes wrong.

## Synthesis notes

These notes are a first draft for the domain analysis, general pipeline and open challenges, and much of the Discussion. Numbers come from the screening summaries and notes; check each against the PDF before quoting. Only 11 studies have C5 as their main category, but 93 of the 155 carry it as main or also. The domain counts below use every included study.

### Where interactive world models are tested

Atari is the primary domain for 40 of the 155 included studies (26%). It is followed by:

| Primary domain | Studies |
|---|---|
| Simulated control (DMC, MuJoCo, Gym) | 22 |
| Multi-agent games, mostly StarCraft | 16 |
| Open-world games (Crafter, Minecraft) | 13 |
| Board, puzzle and grid games | 13 |
| Driving simulators | 12 |
| 3D navigation | 11 |
| Text and symbolic games | 8 |
| Procgen and 2D platformers | 7 |
| Real video with game or synthetic data, or VR | 6 |
| Commercial 3D games (CS:GO, Forza Horizon 5, Cyberpunk 2077, Bleeding Edge) | 3 |
| Other simulators | 4 |

The full table is in `00_overview.md`. So the field is tested mainly on research benchmarks, and only a handful of studies model commercial games \cite{alonso2024diffusion,feng2025matrix,kwon2026stable,pearce2025scaling}. Genre coverage follows the benchmarks:

- Arcade (Atari).
- Survival crafting (Crafter, Minecraft).
- Real-time strategy (StarCraft, DeepRTS) \cite{andersen2024safe}.
- First-person shooters (DOOM, CS:GO).
- Racing (Car Racing, Forza Horizon 5).
- Life simulation \cite{li2025unbounded,jcheng2025animegamer}.
- Text adventures.

### Three pipelines

The included studies follow three end-to-end pipelines, and the paper's general pipeline figure could show all three.

1. **Agent-facing model-based RL.** The agent collects experience in the real game, fits an action-conditioned model, then trains or plans in imagined rollouts and acts again in the real game. Benefit is the agent's score. Dreamer, MuZero and the transformer world models follow this loop \cite{hafner2025mastering,schrittwieser2021online,micheli2023transformers}.
2. **Player-facing generative game engine.** The model is trained on recorded gameplay (with action labels, or with latent actions inferred from video). It is then rolled out in real time from the player's input, with some memory of past frames. Benefit is frame quality, controllability and human judgement \cite{valevski2025diffusion,bruce2024genie,feng2025matrix,xiao2025worldmem}.
3. **Language or program world model.** An LLM writes or revises rules or code from observed transitions, checks them against new observations, and plans with them. Benefit is task success and sample or query efficiency \cite{piriyakulkij2025poe,ahmed2025synthesizing,rodionov2026executable,goel2026finite}. For example, a coding agent solved 15 of 25 public ARC-AGI-3 games with GPT-5.5 against 8 with GPT-5.4 \cite{rodionov2026executable}.

### From generated content to generative game engines

The included studies trace the progression the review set out to describe. In 2020, GameGAN rendered Pac-Man and VizDoom from key presses \cite{swkim2020simulate}. In 2022, Playable Environments let users act on objects in a learned 3D scene \cite{wmenapace2022playable}. In 2024, Genie generated playable 2D platformers from a single image \cite{bruce2024genie} and DIAMOND released a playable CS:GO model \cite{alonso2024diffusion}. In 2025, GameNGen ran DOOM at 20 FPS \cite{valevski2025diffusion}, The Matrix produced hour-long controllable driving video \cite{feng2025matrix} and WORLDMEM added long-term memory \cite{xiao2025worldmem}. In 2026, UCM unified camera control and memory \cite{xu2026ucm}. In parallel, the agent-facing line moved from SimPLe (2020) to DreamerV3 (Nature, 2025) and transformer and diffusion world models \cite{kaiser2020model,hafner2025mastering,lee2025edeline}.

### Open challenges, with the evidence for each

**Persistence and memory.** Player-made changes are rarely shown to persist, and most horizons are seconds to minutes (see C3) \cite{valevski2025diffusion,xiao2025worldmem}.

**Compounding error and drift.** Errors grow with rollout length \cite{robine2023smaller,andersen2020safe,wu2023models}. Several methods filter or validate imagined data before use \cite{zhang2023dyna,liu2026perceiving,ikram2026world}.

**Stochasticity and rare events.** Random entities and chance outcomes are hard to learn \cite{bamford2020neural,antonoglou2022planning}. A semi-random ghost was the hardest part of a Minipacman model \cite{aovalle2020bootstrapped}.

**Training dynamics.** Training can go wrong in three ways:

- World models can overfit early data \cite{qiao2024mind}.
- They need a tuned update-to-data ratio \cite{dorka2023dynamic}.
- Flatter minima improve them at about 1.7× the training time \cite{ramasubramanian2025improving}.

Object-level structure helps in MsPacman, but the choice of which object to label changes behaviour \cite{cardenas2025object}.

**Changing worlds.** Agents need to notice when the game changes and to keep old skills. Novelty detection uses the gap between predicted and observed states \cite{zollicoffer2025novelty}. Continual-learning replay reduces forgetting across games \cite{alyahya2026arrow}. Modular models avoid interference between tasks \cite{schiewer2022modular}. Generalization to altered games is tested only in a few studies \cite{piriyakulkij2025poe,deac2023equivariant}.

**Cost and latency.** Real-time player-facing models need TPUs or several A100s (see C4).

**Data and action labels.** Action labels are costly to collect, which motivates learning from unlabelled video \cite{bruce2024genie,schmidt2024act,ye2023become,pan2025video}.

**Evaluation.** Metrics and budgets differ, baselines are often borrowed, and playability is not measured (see C4). In addition, joint-embedding models for physical planning depend heavily on design choices that papers rarely ablate \cite{terver2026what}.

**Safety in sustained use.** Safety constraints are studied in RTS games, warehouses and traffic, but measured mostly as counts of negative rewards \cite{andersen2024safe,andersen2019model,sheng2024traffic}.

### Comparison with existing surveys

Our screening data does not cover this, so it has to be written from the related-work reading. **[To do: list the surveys we compare against and what each covers.]**

### Tables and figures to prepare

- Domain-by-category table (in `00_overview.md`).
- General pipeline figure with the three pipelines above.
- Timeline figure from generated content to generative game engines.
- Table of open challenges: evidence, example studies and what remains untested.

<!-- BEGIN GENERATED: rebuilt by build_notes.py, edit above this line -->

## Taxonomy table: main studies (11)

Model family, prediction space and domain are hand-assigned in `study_tags.csv`; check them before quoting counts.

| Cite key | Year | Model family | Predicts | Environments | Also useful for |
|---|---|---|---|---|---|
| `andersen2019model` | 2019 | CNN, VAE or GAN predictor | Latent state | Deep Warehouse, DeepRTS, Deep Line Wars, CartPole | C1, C2, C4 |
| `adockhorn2020forward` | 2020 | Feed-forward or ensemble dynamics | Structured state (vector, grid, graph, text) | Gym control (CartPole, Lunar Lander) | C2, C1 |
| `dorka2023dynamic` | 2023 | Recurrent latent (RSSM, Dreamer family) | Latent state | Atari 100k, DMC | C4 |
| `andersen2024safe` | 2024 | Recurrent latent (RSSM, Dreamer family) | Latent state | DeepRTS, MiniRTS, MicroRTS, StarCraft II | C1, C2, C4 |
| `sheng2024traffic` | 2024 | Other (NeRF, spiking, causal, hybrid) | Structured state (vector, grid, graph, text) | SUMO/Flow mixed traffic | C1, C2 |
| `cardenas2025object` | 2025 | Recurrent latent (RSSM, Dreamer family) | Latent state | MsPacman | C1, C4 |
| `ramasubramanian2025improving` | 2025 | Transformer (token or latent) | Latent state | Atari (20 games), DMC | C1, C4 |
| `zollicoffer2025novelty` | 2025 | Recurrent latent (RSSM, Dreamer family) | Latent state | MiniGrid, Atari, DMC | C3, C4 |
| `alyahya2026arrow` | 2026 | Recurrent latent (RSSM, Dreamer family) | Latent state | Atari, Procgen CoinRun | C1, C4 |
| `rodionov2026executable` | 2026 | LLM- or search-synthesised program | Executable code | ARC-AGI-3 games | C1, C2, C3, C4 |
| `terver2026what` | 2026 | Other latent dynamics | Latent state | PointMaze, Wall | C2, C4 |

**Main studies by model family:** Recurrent latent (RSSM, Dreamer family) 5; CNN, VAE or GAN predictor 1; Feed-forward or ensemble dynamics 1; Other (NeRF, spiking, causal, hybrid) 1; Transformer (token or latent) 1; LLM- or search-synthesised program 1; Other latent dynamics 1.

**Main studies by primary domain:** Atari 4; Simulated control (DMC, MuJoCo, Gym) 3; Other simulators 1; Multi-agent games (StarCraft, MPE) 1; Driving simulators 1; Board, puzzle and grid games 1.

## Study notes: main studies (11)

Summary and screening note as recorded at full-text screening. Numbers come from the papers via the screener; check the PDF before quoting.

### Towards Model-Based Reinforcement Learning for Industry-Near Environments

`andersen2019model` · Andersen et al. (2019) · Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics) · corpus S216 · screened by Nikhil · also useful for C1, C2, C4

**Summary.** DVAE-2: component-based Dreaming VAE that encodes states, learns their time dynamics conditioned on actions and generates artificial experience for model-based RL, motivated by safety-critical logistics. Introduces the Deep Warehouse simulator and tests on Deep Warehouse, Deep RTS, Deep Line Wars and CartPole; better sample efficiency than DQN and PPO (preliminary results, 12 trials).

**Screening note.** SGAI AI-2019, LNAI 11927, 14 pp. Found inside the proceedings PDF 978-3-030-34885-4.pdf, pp. 48-61. Authors call the results 'preliminary' but they are measured (12-trial learning curves).

### Forward Model Learning for Motion Control Tasks

`adockhorn2020forward` · A. Dockhorn and R. Kruse (2020) · 2020 IEEE 10th International Conference on Intelligent Systems (IS) · corpus I083 · screened by Tarun · also useful for C2, C1

**Summary.** A planner predicts the outcomes of several moves using a learned model. It picks the first move, observes what happens, then plans again. After 100,000 steps, its average score on CartPole, where a cart moves to balance a pole, was 376 versus 325 for DQN. It scored below DQN on Lunar Lander, where the agent must guide a spacecraft to a landing.

**Screening note.** A decomposed forward model predicts the next numeric state and reward from candidate actions. A rolling-horizon planner searches those predictions in five OpenAI Gym tasks, including CartPole and Lunar Lander. After 100,000 steps, average CartPole performance was 376 versus 325 for DQN in the reported trials (Table II). Lunar Lander performance was weaker, indicating sensitivity to the control task and effective planning horizon.

### DYNAMIC UPDATE-TO-DATA RATIO: MINIMIZING WORLD MODEL OVERFITTING

`dorka2023dynamic` · Dorka et al. (2023) · 11th International Conference on Learning Representations, ICLR 2023 · corpus S294 · screened by Tarun · also useful for C4

**Summary.** DreamerV2 learns how actions change a game. This method tests its predictions on recent gameplay kept out of training. It uses those errors to decide how often to update the model. On Atari 100k, the average of the middle half of the normalized scores was about four times as high as with DreamerV2’s fixed update schedule.

**Screening note.** DreamerV2 predicts latent next states from actions and generates imagined transitions for policy training. The proposed scheduler adjusts updates using a rolling validation set of recently collected experience. The study addresses underfitting and overfitting while retaining the dynamics architecture. Atari 100k interquartile mean is roughly four times the fixed default. DeepMind Control experiments also compare dynamic scheduling against fixed update ratios. The hyperparameter sweep establishes a tuning comparison. The Atari score alone does not quantify wall-clock savings.

### Towards safe and sustainable reinforcement learning for real-time strategy games

`andersen2024safe` · Andersen et al. (2024) · Information Sciences · corpus S176 · screened by Nikhil · also useful for C1, C2, C4

**Summary.** S-ORACLE: safety-aware model-based RL that learns a VAE + stochastic recurrent state-space world model of observations, rewards, actions and safety costs, and trains a risk-aware policy in it. Tested on real-time strategy games (Deep RTS, ELF MiniRTS, MicroRTS, StarCraft II) and Deep Warehouse; better safety, lower compute cost and CO2 footprint than state-of-the-art baselines at similar performance.

**Screening note.** Information Sciences 2024, 25 pp. RTS games. Domain-focused (RTS + safety/sustainability).

### Traffic expertise meets residual RL: Knowledge-informed model-based residual reinforcement learning for CAV trajectory control

`sheng2024traffic` · Sheng et al. (2024) · Communications in Transportation Research · corpus S046 · screened by Nikhil · also useful for C1, C2

**Summary.** Knowledge-informed model-based residual RL for connected automated vehicles: the virtual environment model combines the intelligent driver model (IDM) for basic car-following dynamics with a neural network that learns the residual dynamics, and the policy learns a residual on top of a classical controller. In SUMO/Flow mixed-traffic scenarios it dissipates stop-and-go waves better and learns faster than model-free RL, pure model-based RL and classical controllers.

**Screening note.** Communications in Transportation Research 2024, 19 pp. SUMO traffic simulator. Hybrid physics + learned residual transition model.

### Learning Object-Based World Models in MsPacman with DreamerV2

`cardenas2025object` · Cardenas et al. (2025) · Proceedings - International Conference of the Chilean Computer Science Society, SCCC · corpus S061 · screened by Nikhil · also useful for C1, C4

**Summary.** DreamerV2-OB: adds an object-location channel and a dual reconstruction loss so DreamerV2's latent world model explicitly learns where key objects are, studied in Atari MsPacman. With 10M frames it scores about 50% above the DreamerV2 baseline (around 3,000 points, much better per-frame efficiency than the 200M-frame original), and the object type supplied shapes behaviour: collectibles give aggressive play, own position gives cautious play, unlabelled ghosts hurt. Training-time costs are reported.

**Screening note.** SCCC 2025 (IEEE conference), 7 pp. Single game (MsPacman).

### Improving Model-Based Reinforcement Learning by Converging to Flatter Minima

`ramasubramanian2025improving` · Ramasubramanian et al. (2025) · Advances in Neural Information Processing Systems · corpus S311 · screened by Tarun · also useful for C1, C4

**Summary.** The study changes how the world model trains so small changes to the model have less effect on its errors. The agent still uses the same planner. Across 20 Atari games, it raised TWISTER’s average human-normalized score by 27.6%. At the same batch size, training took about 1.7 times as long.

**Screening note.** Sharpness-aware training changes the objective of an action-conditioned world model while retaining the planner and policy. The experiments assess prediction error and control in Atari and DeepMind Control, with separate robotic control benchmarks. On 20 Atari games, TWISTER’s mean human-normalized score improved by 27.6%. The training time multiplier was about 1.7× at the same batch size. The reported cost and benefit concern the training objective.

### Novelty Detection in Reinforcement Learning with World Models

`zollicoffer2025novelty` · Zollicoffer et al. (2025) · Proceedings of Machine Learning Research · corpus S020 · screened by Nikhil · also useful for C3, C4

**Summary.** Novelty detection for world-model agents: uses the mismatch between the DreamerV2 world model's predicted (hallucinated) states and the observed states, with KL-based bounds, to detect sudden changes in visuals or transition dynamics without hand-set thresholds. On MiniGrid, Atari and DeepMind Control novelties it gives lower false-positive rates and detection delay, higher AUC than standard and RL-specific novelty detectors, and runs in real time.

**Screening note.** ICML 2025 (PMLR 267), 19 pp. Studies a failure mode (world changes the model did not learn).

### ARROW: Augmented Replay for RObust World models

`alyahya2026arrow` · Alyahya et al. (2026) · Transactions on Machine Learning Research · corpus S105 · screened by Nikhil · also useful for C1, C4

**Summary.** ARROW: model-based continual RL that extends DreamerV3 with a memory-efficient replay design (a short-term FIFO buffer plus a long-term distribution-matching buffer) so the world model keeps earlier tasks while learning new ones. On task sequences without shared structure (Atari) and with shared structure (Procgen CoinRun variants) it forgets much less than model-free and model-based baselines with same-size buffers while keeping forward transfer.

**Screening note.** TMLR 2026 (journal), 36 pp. Atari + Procgen. Addresses an open problem (catastrophic forgetting in world models).

### Executable World Models for ARC-AGI-3 in the Era of Coding Agents

`rodionov2026executable` · Rodionov (2026) · Lecture Notes in Computer Science · corpus S319 · screened by Sameen · also useful for C1, C2, C3, C4

**Summary.** A coding agent builds Python models of how games respond to actions, checks their predictions against observed outcomes, and uses them to plan moves. On 25 public ARC-AGI-3 games, GPT-5.5 with high reasoning solves 15 games versus eight for GPT-5.4 with the same setting.

**Screening note.** Complete collected thirteen-page conference chapter. World models are LLM-inferred Python transition programs updated from observations, not supplied game engines or neural weight-fitted simulators. Single playthrough per game/configuration across 25 public games; RHAE measures action efficiency, not solved-game percentage. Tables retain interrupted runs (audit: 10 for GPT-5.4, seven for GPT-5.5). Most development used public ls20; private validation and clean component ablations remain untested. Revised-harness leakage controls are author-reported, and direct game-client access can bypass the plan executor. Refactoring is MDL-like prompting, not formal MDL optimization. Difficult games can take roughly 48 hours; scored action efficiency is not wall-clock or total-compute efficiency. Persistence is within a playthrough, with clean workspaces between evaluations.

### What Drives Success in Physical Planning with Joint-Embedding Predictive World Models?

`terver2026what` · Terver et al. (2026) · Transactions on Machine Learning Research · corpus S206 · screened by Tarun · also useful for C2, C4

**Summary.** The study compares learned models that predict what an agent will see after a move. A planner uses those predictions to reach a target. In PointMaze the agent moves a ball to a goal. In Wall it may have to find a doorway between two rooms. The chosen design performed better overall than DINO-WM and V-JEPA-2-AC across the navigation and robot-manipulation tests.

**Screening note.** Team ruling, 14 December 2026: include confirmed. The PointMaze and Wall tests stand on their own. Joint-embedding models predict the next visual representation for a proposed action. A planner uses those predictions to choose actions that reach a target. Wall and PointMaze give independent simulated navigation evidence, alongside separate robot-manipulation tests. The design comparison reports improved aggregate planning performance against DINO-WM and V-JEPA-2-AC. Navigation results are the in-scope evidence.

## Also relevant to this category (82)

Studies with another main category that the screener also marked as useful here.

| Cite key | Year | Main | Summary |
|---|---|---|---|
| `bamford2020neural` | 2020 | C1 Generation | The Neural Game Engine uses the current screen and the player’s move to predict the next image and reward. It was tested in Sokoban, where the player pushes boxes onto target squares. It got every tile and reward correct in the reported 500-step Sokoban tests and also worked across different level sizes. Random objects and changes that affect the whole screen were harder to model. |
| `kaiser2020model` | 2020 | C1 Generation | SimPLe: stochastic video-prediction world model (with a new discrete-latent architecture) conditioned on the agent's action, used to train a PPO policy entirely inside the learned simulator. Tested on 26 Atari games at 100k interactions (about 2 hours of play); beats Rainbow and PPO at that budget on most games, by over 10x on some. |
| `serban2020bottleneck` | 2020 | C1 Generation | The Bottleneck Simulator groups similar game states, learns how actions move between groups, and uses those predictions for practice. In Home World, the best setting completes an average of 63.3% of games versus 57.5% for state abstraction and 30.1% for the starting Q-learning player. |
| `ammanabrolu2021knowledge` | 2021 | C1 Generation | Worldformer: transformer world model for text-based games that, given the current knowledge graph and the player's text action, predicts the change to the world as a knowledge graph and generates the set of valid next actions. Tested zero-shot on unseen Jericho games (JerichoWorld); clearly better graph and action prediction (EM and F1) than earlier textual world models. |
| `andersen2021increasing` | 2021 | C1 Generation | DVAE-SWAGAN: Dreaming Variational Autoencoder extended with GAN training and stochastic weight averaging that predicts the next game state from the current state and action, so RL agents (DQN, TRPO, PPO) can train on generated experience. Tested in the authors' new Deep Maze game and Deep Line Wars; agents trained only on artificial data reach 89-96% of optimal path performance on 21x21 mazes (versus 64-78% with the plain DVAE). |
| `andersen2021oracle` | 2021 | C1 Generation | ORACLE learns how actions change observations, rewards, and costs, then trains several policies inside the model and combines their choices by voting. Its best reported settings converge at 390,000 steps in CartPole, 600,000 in DeepRTS Deathmatch, and 725,000 in HalfCheetah. |
| `scholz2021improving` | 2021 | C1 Generation | The method adds two training objectives to MuZero so its learned state better reflects what the agent observes and how that changes. Together, they raise mean return from 281.42 to 410.59 on CartPole and from −34.86 to 100.46 on LunarLander. |
| `jain2022robust` | 2022 | C1 Generation | The models learn which parts of an environment’s internal representation to update after an action and carry the rest forward. In BringBackShapes without distractors, the share of visited objects left unscored falls from 14.67% with DreamerV2 to 1.38% with VSG. |
| `kim2022plm` | 2022 | C1 Generation | Uses pre-trained language models (T5-style) as the whole world model for text-based games, reformulating generation as constrained decoding that splits actions into verb templates and objects, to predict both the next valid actions and the knowledge-graph change caused by an action. On JerichoWorld (2.0) it beats Worldformer on valid-action and graph-change prediction and better reflects commonsense than a plain PLM. |
| `schiewer2022modular` | 2022 | C1 Generation | The method learns separate models of how actions change each task. Across three gridworld and two ViZDoom tasks, it reduces confusion between tasks and beats a same-size shared model on two gridworld tasks and both ViZDoom tasks. |
| `wang2022causal` | 2022 | C1 Generation | The agent changes the color of one object in a simulator. The model learns which other objects are affected and predicts how their colors change. On the version with the most connected objects, it scored 99.1% for identifying which causal links were present, versus 97.7% for the comparison model. |
| `wmenapace2022playable` | 2022 | C1 Generation | Playable Environments learns how objects move in response to user actions and renders the result from a controllable camera. In its tennis benchmark, it reaches 95.7% accuracy in matching actions to motion versus 73.5% for the best corresponding CADDY result. It also tests Minecraft viewpoints. |
| `deac2023equivariant` | 2023 | C1 Generation | Equivariant MuZero learns game dynamics that account for rotations, letting the planner apply what it learned to rotated layouts. In MiniPacman and Chaser, it earns higher returns than standard MuZero on rotated and unfamiliar mazes. |
| `lei2023variational` | 2023 | C1 Generation | The simulation has four particles that exert forces on each other. The agent applies force directly to particle 4 only. The model uses images and the applied force to predict how the four particles move. The study measured how closely the model’s internal variables matched the particles’ actual positions. It scored 0.908 versus 0.715 for the recurrent model used for comparison. It also needed less new data to adapt when particle 1 could only move vertically. |
| `micheli2023transformers` | 2023 | C1 Generation | IRIS compresses Atari images into tokens and predicts new frames, rewards, and when the game ends in response to actions. Across 26 games with 100,000 real actions each, it reaches an average human-normalized score of 1.046 and exceeds the human reference on ten games. |
| `robine2023transformer` | 2023 | C1 Generation | A Transformer learns to predict future Atari states, rewards, and when episodes end. An agent trains on those simulated outcomes. Across 26 games at 100,000 interactions each, it reaches a mean human-normalized score of 0.956 and a median of 0.505. |
| `wang2023bytesized32` | 2023 | C1 Generation | BYTESIZED32: corpus of 32 reasoning-focused text games (20k lines of Python) used as in-context templates for GPT-4 to generate new task-specific text games, i.e. explicit, interactive world models expressed as code. GPT-4 produces runnable games on unseen topics 28% of the time, rising to 57% with self-reflection on errors; new automated metrics for technical validity, specification compliance, winnability and physical/commonsense fidelity agree well with expert human ratings. |
| `ye2023become` | 2023 | C1 Generation | FICC learns how actions change a game by watching videos without action labels, then adapts those predictions for planning. Across 26 Atari games, mean human-normalized score is 1.184 versus 0.638 for EfficientZero trained from scratch, after replay pretraining and 50,000 downstream steps per game. |
| `zhang2023storm` | 2023 | C1 Generation | STORM uses a Transformer to predict what happens after Atari actions and train a player on those predictions. Across 26 games, mean human-normalized score is 126.7% with one Freeway demonstration and 122.3% without it. Training takes 4.3 hours on one RTX 3090. |
| `alonso2024diffusion` | 2024 | C1 Generation | DIAMOND generates Atari frames in response to actions using a diffusion model, giving an agent a place to practice. Across 26 games, it raises the mean human-normalized score over STORM, with a much smaller improvement in the middle half of scores. |
| `bruce2024genie` | 2024 | C1 Generation | Genie: 11B-parameter generative interactive environment trained unsupervised on 30k hours of Internet 2D-platformer videos, made of a spatiotemporal video tokenizer, an autoregressive dynamics model and a latent action model with 8 discrete actions learned without action labels. From a text-generated image, sketch or photo it produces a playable, frame-by-frame controllable world (about 1 FPS); evaluated with FVD and a controllability metric (delta-PSNR), with scaling ablations, and latent actions transfer to behaviour cloning in unseen CoinRun levels. |
| `lan2024sample` | 2024 | C1 Generation | AMPL groups similar states and uses a Transformer to predict what happens after an action and what reward follows. Agents learn from those predictions. The method records the highest mean score on 14 of 26 Atari games and improves learning on the tested simulated control tasks. |
| `lee2024dreamsmooth` | 2024 | C1 Generation | DreamSmooth: shows that reward prediction is often the bottleneck of model-based RL with sparse rewards (e.g. DreamerV3 predicts almost no reward in Crafter), and has the world model predict a temporally smoothed reward instead of the exact per-step reward. Plugged into DreamerV3, TD-MPC and MBPO it reaches state-of-the-art sample efficiency and final performance on long-horizon sparse-reward tasks (RoboDesk, Shadow Hand, Earthmoving, Crafter) without hurting DMC or Atari. |
| `qiao2024mind` | 2024 | C1 Generation | The study finds that world models can become biased toward early training experience and tests periodically resetting their weights. Resets help most when early overfitting is pronounced. On DeepMind Control tasks, the aggregate score improves slightly, with overlapping 95% confidence intervals. |
| `zhang2024decentralized` | 2024 | C1 Generation | MARIE shares information across agents to predict the consequences of their actions and generate practice for their policies. In one StarCraft II scenario, it reaches a 78.4% win rate at 200,000 steps versus 13.4% for MAMBA. It also tests simulated multi-agent control. |
| `zhang2024language` | 2024 | C1 Generation | EMMA-LWM uses a text manual to connect game objects and actions to their likely outcomes. On the hardest MESSENGER-WM split, precision for predicting nonzero rewards rises from 0.50 to 0.70, and average return rises from 0.30 to 0.62 under the reported imitation setup. |
| `burchi2025transformer` | 2025 | C1 Generation | TWISTER teaches a Transformer to distinguish likely future states from alternatives and lets the agent practice inside the model. In 26 Atari games at 100,000 interactions each, the mean human-normalized score rises from 112% to 162% compared with the same model without that prediction objective. |
| `cheng2025scaling` | 2025 | C1 Generation | JOWA trains one Transformer to predict the effects of actions and estimate how valuable those actions are, then searches possible moves. On 15 Atari games using prerecorded data, its middle-half average human-normalized score is 78.9% versus 50.2% for EDT. |
| `dedieu2025improving` | 2025 | C1 Generation | The study improves how a Transformer represents images and predicts their changes after actions, then uses those predictions for practice. After one million Craftax-classic steps, the agent reaches 69.66% normalized reward and a 31.77% achievement score. It beats the cited human reward while trailing human achievement scores. |
| `hafner2025mastering` | 2025 | C1 Generation | DreamerV3: a single-configuration world-model agent (RSSM with robustness tricks such as symlog, free bits, return normalisation) that learns by imagining futures. Across 150+ tasks (Atari, ProcGen, DMLab, DMC, Crafter, BSuite, Minecraft) it beats specialised methods, is the first to collect diamonds in Minecraft from scratch without human data, and larger models give both higher scores and better data efficiency. |
| `li2025unbounded` | 2025 | C1 Generation | UNBOUNDED: a 'generative infinite game' of character life simulation where a distilled LLM generates game mechanics, narrative and state (hunger, energy, fun) from the player's natural-language input, and a diffusion model with a dynamic regional IP-Adapter draws the character consistently across new environments, refreshing about once per second. Evaluated with automatic consistency metrics and human evaluation against GPT-4o and other LLM game engines; comparable or better quality and better character and environment consistency. |
| `pu2025unizero` | 2025 | C1 Generation | UniZero keeps the current observation separate from its history of earlier actions and observations, giving its planner a clearer basis for predicting what happens next. Across Atari games, the median human-normalized score rises from 0.13 to 0.22 compared with reproduced MuZero, while the mean falls. |
| `valevski2025diffusion` | 2025 | C1 Generation | GameNGen generates DOOM frames in response to player actions at 20 frames per second on one TPU. When shown pairs of three-second clips sampled after several minutes of generation, viewers identified the real game about half the time. |
| `zhou2025wall` | 2025 | C1 Generation | WALL-E learns rules about objects and actions from previous interactions and uses them to improve a language model’s predictions for planning. It reports a 15.3% achievement score in Mars and solves 98% of the 134 household tasks tested in ALFWorld. |
| `goel2026finite` | 2026 | C1 Generation | Finite Automata Extraction (FAE): learns a neuro-symbolic game world model as readable programs in a new DSL (Retro Coder) from a single gameplay video, with rules saying how each sprite reacts to the player-controlled entity and to other sprites (e.g. ghosts follow Pac-Man, pellets vanish when touched). On Pac-Man and River Raid it predicts frames far better than GameGAN at this tiny data budget (FID 0.23-0.28 vs about 10) and gives more general code (about 2 vs 73 conditions) than Game Engine Learning. |
| `kim2026deriving` | 2026 | C1 Generation | One model predicts what happens after an action and helps train a separate player for each game. Across 26 Atari games, the average human-normalized score is 1.15. In a separate 3D task, the agent places an average of 1.86 out of two boxes. |
| `kli2026dynamic` | 2026 | C1 Generation | Lightweight pipeline that turns monocular video into an interactive world model: a depth- and mask-guided NeRF (with a new depth contrastive loss) reconstructs objects, controllable deformation fields let users move, rotate, scale and recolour any object in real time, and a physics engine adds physical interaction, giving editable environments for UAV and robot training. On Replica and Cube-Diorama it beats vMAP, RO-MAP and COLMAP on reconstruction accuracy and completeness, and builds worlds faster and lighter than game-engine pipelines (also shown on a new 10,000-image UAV-Recon aerial dataset). |
| `li2026vehicle` | 2026 | C1 Generation | VDD (Vehicle Dynamics embedded Dreamer): a Dreamer world model that separates ego-vehicle dynamics from environment transition dynamics, plus two policy-robustness tricks (adjustment at deployment, augmentation in training). Tested in MetaDrive (with nuPlan scenarios) and CARLA; better driving performance and robustness to changed vehicle parameters than Dreamer-based baselines. |
| `wang2026beyond` | 2026 | C1 Generation | The model pairs fast and slow predictions of what happens after an action. When those predictions disagree, the agent is encouraged to explore. It reports stronger returns across driving, simulated control, and Atari tests. In variable-weather CARLA, it scores 606 versus TWISTER’s 501. |
| `zhang2026novawm` | 2026 | C1 Generation | NovaWM predicts where units will be and how the StarCraft II state will change five seconds after an action. It improves enemy-position predictions over StarWM. In a small gameplay test, an agent using NovaWM wins five of 20 games versus two with a zero-shot model. |
| `pan2019policy` | 2019 | C2 Interaction | POME uses a learned next-state model to identify surprising outcomes and encourage a PPO agent to explore them. Its fixed exploration bonus beats published PPO scores in 33 of 49 Atari games. A bonus that decreases over time beats PPO in 32. |
| `andersen2020safe` | 2020 | C2 Interaction | The method predicts how actions change a warehouse or game and lets an agent practice in those simulations. Across warehouse, Atari, and strategy-game tests, it often reduces events marked by negative rewards. Longer predictions become less reliable, and two DeepLineWars settings fail to converge. |
| `chuang2021deductive` | 2021 | C2 Interaction | DeRL: a deduction reasoner learns an environment model that predicts future transitions from a semantic image encoding and the agent's action, then scores the imagined trajectory to guide a DDPG-style driving policy. Tested on the CARLA urban navigation benchmark; higher success rate and fewer traffic infractions than model-free RL baselines. |
| `hamrick2021role` | 2021 | C2 Interaction | MuZero tries possible moves in a learned model before deciding which one to make. The study varies how far ahead it searches and whether it uses search during training or only when playing. In Atari, Go, and simulated control tasks, search helped most during training. Searching just a few moves ahead often worked as well as searching deeper. Search alone gave little help on unfamiliar tasks. |
| `foffano2022robust` | 2022 | C2 Interaction | REAL trains a player against difficult simulated outcomes by letting an adversary choose which of three learned models predicts each move. Across Frozen Lake, CartPole, and Pendulum, it reports the clearest gain over averaging the models on CartPole. |
| `hafner2022deep` | 2022 | C2 Interaction | Director splits decisions between a manager that sets goals and a worker that acts in a learned world model. It learns some Ant maze and Pin Pad tasks where flat agents fail, with about 20% more training compute time than DreamerV2. |
| `hma2022maxent` | 2022 | C2 Interaction | MaxEnt Dreamer encourages an agent to explore while it practices in a model that predicts the consequences of its actions. Across ten visual control tasks at 500,000 steps, it averages 876 points versus 711 for the reproduced Dreamer baseline. |
| `villaflor2022addressing` | 2022 | C2 Interaction | One model proposes actions for a simulated car. A second predicts several possible outcomes, such as the car ahead braking suddenly. The planner chooses a sequence of actions based on those outcomes. In the simplified braking test, it succeeded in 100% of trials versus 91.7% for the comparison search method. IQL, a different learning algorithm, performed better on the CARLA town-driving test. |
| `jwu2023uncertainty` | 2023 | C2 Interaction | UA-MBRL: an action-conditioned ensemble environment model with uncertainty estimates supplies virtual interactions to a SAC agent, and an adaptive truncation cuts imagined rollouts when model uncertainty gets too high. In CARLA (Town10) end-to-end lateral driving scenarios it learns faster than model-free SAC and both faster and better than earlier model-based RL. |
| `kauvar2023curious` | 2023 | C2 Interaction | Curious Replay gives Dreamer more practice with experiences where its world model predicted the wrong effect of an action. In Crafter, where the agent collects resources and makes tools, this raised DreamerV3’s achievement score from 14.5 to 19.4. The score combines how often the agent reached each goal. On the DeepMind Control tests, the scores were similar to training with uniformly sampled experiences. |
| `zhang2023dyna` | 2023 | C2 Interaction | Dyna-Validator predicts Atari frames and rewards, then filters out unreliable simulated experiences before an agent learns from them. In ten games, the paper reports the best scores over five runs. On MsPacman, it reaches 7,563.21 versus 896.30 for Dyna-DQN. |
| `barde2024model` | 2024 | C2 Interaction | MOMA-PPO learns from recorded interactions to predict what happens when several agents act together, then trains their individual policies in simulation. It matches or exceeds reported model-free averages on the tested cooperative tasks, including a normalized return of 1.42 versus 1.33 in one simulated Ant task. |
| `capone2024biologically` | 2024 | C2 Interaction | A spiking neural network predicts what happens after each action and lets a player practice through imagined experience. The agent learns simplified Pong faster than when it practices only in the game. It also improves at Boxing when the model uses compressed images. |
| `liu2024grounded` | 2024 | C2 Interaction | LBI: language-guided world model (VQ-VAE image tokenizer + causal transformer dynamics, bidirectional transformer reward learned from expert demos) used as a simulator to train a MAPPO joint policy, whose rollout in the model is returned as an image-sequence 'answer' to a multi-agent task. On StarCraft II (SMAC) maps it beats imitation learning and offline RL baselines on win rate and return, and generalises to unseen tasks. |
| `mattes2024hieros` | 2024 | C2 Interaction | Hieros learns several levels of decision-making, with higher levels proposing goals and lower levels choosing actions inside learned dynamics. In the assessed version, it achieves a mean human-normalized score of 120% and a median of 56% across 25 Atari games at 100,000 actions each. |
| `menapace2024promptable` | 2024 | C2 Interaction | Promptable Game Models: a masked-diffusion animation model predicts future, past or interpolated game states from player poses, object positions and detailed text actions, and a NeRF-based synthesis model renders the scene from any viewpoint with controllable style. Tested on new annotated Minecraft and broadcast-tennis datasets; better rendering quality (FID, LPIPS, FVD) than earlier neural video game simulators, plus text-driven action reasoning such as 'make the opponent miss'. |
| `schmidt2024act` | 2024 | C2 Interaction | LAPO infers actions from gameplay recordings and learns to predict what those actions will do. In 16 Procgen games, it recovers expert-level performance on average within four million online interactions. With fewer than 256 labeled examples, its offline setup matches PPO trained from scratch for four million steps. |
| `abbood2025durable` | 2025 | C2 Interaction | DURABLE-RL learns several models of how actions change the environment and aims to use imagined practice when the predictions are reliable. The paper reports better results on Atari and MuJoCo, but conflicting tables and unclear cross-task averaging leave the size of the gains unresolved. |
| `ahmed2025synthesizing` | 2025 | C2 Interaction | TheoryCoder uses GPT-4o to write and revise Python models of how game actions change the world. It uses those models for planning in four game environments, completing each reported curriculum with seven or fewer model-writing calls versus 19 to 49 calls for direct planning. |
| `as2025actsafe` | 2025 | C2 Interaction | ACTSAFE predicts what a move will do and whether it might break a safety rule. The predictions help the agent explore tasks such as reaching a target or pressing a button in a simulator. In Safety Gym, it broke the rules less often than the comparison methods and earned slightly less reward than LAMBDA. It also improved performance on a task where the agent has to swing a pole upright and gets little feedback while exploring. |
| `cheng2025enhancing` | 2025 | C2 Interaction | World-model-assisted CEM-MARL: an RSSM world model that also infers opponents' mental states predicts and scores future trajectories, so an evolutionary population of single-agent policies is updated in imagination and exchanges guidance with the MARL policy. In 4v4 F-16 air-combat scenarios in Gym-JSBSim it learns about 40x faster than model-free MARL (MAPPO, MADDPG, HAPPO) and about 10x faster than the variant without evolution. |
| `ferrao2025world` | 2025 | C2 Interaction | DreamerV3 predicts the effect of each action and uses those predictions to train its policy. The authors add a reward for exploring changes in what the agent sees. In Crafter, where the agent gathers resources and makes tools, that extra reward raised game scores slightly. In MiniGrid’s navigation puzzles, scores were lower and varied more between runs. The comparison used five runs per setup. |
| `guzel2025imagined` | 2025 | C2 Interaction | IMAC (Imagined Autocurricula): trains agents entirely inside a diffusion world model (DIAMOND-style EDM) learned from offline data, using Unsupervised Environment Design to build an automatic curriculum over imagined worlds and rollout lengths. On procedurally generated Procgen games it transfers better to held-out environments than offline RL and world-model baselines despite a narrower training dataset; compute time per stage is reported. |
| `kim2025prefrontal` | 2025 | C2 Interaction | Meta-Dyna learns what happens after an action and uses those predictions for practice. It adjusts how much it relies on the model when the task or rules change. In a modified Pong game with changing goals and outcomes, extra practice with the model helped the agent adapt faster with the same amount of actual gameplay. |
| `pan2025video` | 2025 | C2 Interaction | VeoRL learns patterns from videos that do not show which actions were taken. It uses those patterns to guide what the world model predicts and what the game-playing agent learns from saved experience. In MineDojo’s Minecraft tasks, log-gathering success rose from 10% to 35% compared with DreamerV2. Water-gathering success rose from 36% to 83%. |
| `qiao2025modelling` | 2025 | C2 Interaction | The method learns from Argoverse driving records, then trains agents to respond to one another in a simulated traffic model. Tests across four held-out scenarios generally show smaller gaps from the target measure of strategic balance, with examples of competitive merging. |
| `savov2025exploration` | 2025 | C2 Interaction | AutoExplore uses the world model’s uncertainty to guide what gameplay it collects. On Adventure Island II, a model trained with those examples predicts the next frame more accurately than one trained with randomly collected gameplay. |
| `wang2025decentralized` | 2025 | C2 Interaction | MARO trains StarCraft agents on a shared world model, then lets each act using only its local observations. On the SMAC Corridor map, it reports an 86.8% win rate at 400,000 steps versus 71.0% for MARIE. One timing test also finds faster decisions than centralized MARO. |
| `xu2025enhanced` | 2025 | C2 Interaction | EIFB combines predicted outcomes with the current game state to help agents learn to cooperate. Across Predator-Prey and six StarCraft scenarios, gains vary. With QPLEX, median win rates rise from 25% to 92% on one map and fall from 41% to 5% on another. |
| `yang2025resim` | 2025 | C2 Interaction | ReSim takes a proposed driving path and generates the video a driver might see along it. A driving agent can respond to those frames. A second model estimates the reward the simulated drive would earn. In CARLA, the study paired expert driving routes with other sampled routes. ReSim’s reward model ranked the expert route higher in 60.0% of pairs, compared with 50.4% for Vista. |
| `anon2026generated` | 2026 | C2 Interaction | Generated Reality uses a video model to update a virtual scene in response to head and hand movements. In an 11-person VR study, participants complete tasks with 71.2% accuracy versus 3.0% for the baseline. The system generates 11 frames per second with 1.4 seconds of latency. |
| `kazantzidis2026safe` | 2026 | C2 Interaction | DROPJ: learns a World-Models-style VAE + MDN-RNN world model from reward-free trajectories; a human then plays the game inside this 'dream world' to produce trajectories, gives preferences and safety justifications over segment pairs, and the learned reward drives MPC in the model. Tested on Gym Car Racing; user-played dream trajectories cut the compute for generating queries and improve deployment return, and justifications give safer policies than preferences alone. |
| `lmo2026dual` | 2026 | C2 Interaction | Dual Process Dreamer uses a model of Sokoban to decide when to trust a fast policy and when to search more carefully. On 250 generated puzzles, it matches search-only success at 92% and reduces the reported trimmed average decision time from 0.344 to 0.243 seconds. |
| `zhao2026ma2mb` | 2026 | C2 Interaction | MA2MB: multi-agent model-based RL for pursuit-evasion in which pursuers share a mutual-advising world model, model evader uncertainty and train a multi-agent SAC on imagined adversarial rollouts. Tested on predator-prey, the OpenAI multi-agent particle environment and a grid pursuit-evasion game; higher capture rates and faster convergence than AORPO, MACI, MAMBA and model-free MARL baselines. |
| `ikram2026world` | 2026 | C3 State and persistence | The method teaches DreamerV3 and STORM to spot unusual transitions in simulated practice and ignore them when updating value estimates. Across 26 Atari games, DreamerV3’s average human-normalized score rises from 112% to 121%. STORM shows a smaller gain, from 95% to 96%. |
| `mei2023speedyzero` | 2023 | C4 Evaluation: cost and benefit | SpeedyZero: distributed system built on EfficientZero (MuZero-style learned latent dynamics with MCTS) with Priority Refresh and Clipped LARS to keep large-batch training stable. On Atari 100k it matches EfficientZero's sample efficiency with a 14.5x wall-clock speedup, reaching human-level scores in 35 minutes with 300k samples. |
| `robine2023smaller` | 2023 | C4 Evaluation: cost and benefit | A compact model learns how Atari games respond to actions and uses those predictions to train a player. Across 36 games, it performs comparably to the selected SimPLe baseline while using 10.3 million parameters versus 74 million. |
| `kuo2024empirical` | 2024 | C4 Evaluation: cost and benefit | The study varies how much search a MuZero player performs during training for Einstein Würfelt Nicht. In the stochastic game, the player trained with six simulations wins 55% against one trained with 50, when both use 50 simulations at test time. The advantage disappears in deterministic variants. |
| `blakowski2025neuromorphic` | 2025 | C4 Evaluation: cost and benefit | A spiking neural network predicts the results of actions so an agent can practice simplified Pong on a neuromorphic chip. Across ten runs per condition, the average final return rises from −0.2380 to 0.3580, and step time increases from 18.4 to 36.8 milliseconds. |
| `chen2025knot` | 2025 | C4 Evaluation: cost and benefit | KnotGym is a rope simulator. Agents use images and apply forces to points on the rope to untie a knot, tie one from a loop, or match a different knot shown in an image. After one million steps, DreamerV3 untied 89.3% of knots with four crossings in the training set. It succeeded on only 4.1% of the tying tasks and 5.4% of the tasks that required changing one knot into another. |
| `pearce2025scaling` | 2025 | C4 Evaluation: cost and benefit | Scaling-law study of pre-training for world modelling (VQGAN-tokenised transformer predicting next-frame tokens from past frames and discretised actions) and behaviour cloning, mainly on human gameplay of the 4v4 game Bleeding Edge, with a robotics (RT-1) check. Finds LLM-like power laws between loss, model size, data and compute, but the coefficients depend strongly on the tokenizer, task and architecture, which changes the optimal model and data sizes. |
| `kim2026probing` | 2026 | C4 Evaluation: cost and benefit | Scaling study of a minimalist transformer world model on Atari 100k trained on fixed offline expert datasets. Single-game models fall into distinct scaling regimes (some get better when overparameterised, others lose fidelity), while one model trained jointly on all 26 games scales monotonically everywhere; policies trained purely inside the model reach a median expert-random-normalised score of 0.770. |

<!-- END GENERATED -->
