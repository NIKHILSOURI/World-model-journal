# C1 Generation: Taxonomy of world-generation techniques

Feeds RQ1 (techniques), RQ2 (what is generated). Scope: What is generated (frames or video, scenes, levels, characters, whole worlds), how (diffusion, transformers, GANs, VAEs, RSSM or Dreamer-style latent models, neural simulators) and when (offline or real time).

## Synthesis notes

These notes are a first draft for the Generation section and the techniques taxonomy. Numbers come from the screening summaries and notes; check each against the PDF before it goes into the paper. Counts below are over the 62 studies whose main category is C1 unless stated otherwise; 136 of the 155 included studies carry C1 as main or also.

### What the section has to answer

RQ1 asks which generative world-modelling techniques are used; RQ2 asks what kind of world or content they produce. The C1 studies answer both, but they split into two groups that should be described separately. Most build agent-facing models: a learned simulator that an RL agent trains or plans in, judged by the agent's game score. A smaller group builds player-facing models that render a world a person can control, judged by image quality, controllability and human ratings. Of the 155 included studies, about 20 are player-facing (listed in C2); in C1 they are GameGAN, Playable Environments, Genie, DIAMOND's CS:GO model, GameNGen, UNBOUNDED, AnimeGamer and the NeRF scene editor \cite{swkim2020simulate,wmenapace2022playable,bruce2024genie,alonso2024diffusion,valevski2025diffusion,li2025unbounded,jcheng2025animegamer,kli2026dynamic}.

### Technique families and how they changed over time

Early studies predict the next frame directly with convolutional, VAE or GAN models. SimPLe trained PPO entirely inside a stochastic video-prediction model of 26 Atari games at 100k interactions \cite{kaiser2020model}. GameGAN rendered the next Pac-Man or VizDoom frame from a key press and kept an external memory map of visited places \cite{swkim2020simulate}. The Neural Game Engine predicted tiles and rewards in General Video Game AI environments, with perfect 500-step Sokoban accuracy but trouble with stochastic entities \cite{bamford2020neural}. Related pixel predictors appear in \cite{yzhong2020disentangling,andersen2021increasing}.

Recurrent latent models of the Dreamer family then became the default for agent-facing work. DreamerV2 reached a median of 2.15 times the human reference on 55 Atari games at 200M steps, against 1.29 for IQN and 1.47 for Rainbow \cite{hafner2021mastering}. DreamerV3 used one configuration across more than 150 tasks and was the first to collect diamonds in Minecraft from scratch \cite{hafner2025mastering}. Later C1 studies change one part of this design: task-aware sample weighting \cite{yuan2023task}, sparse gated state updates \cite{jain2022robust}, motion cues from frame differences \cite{zhang2025dymodreamer}, a separate ego-vehicle dynamics branch for driving \cite{li2026vehicle}, and paired fast and slow dynamics \cite{wang2026beyond}.

Transformers replaced the recurrent core from 2023. TWM, IRIS and STORM all reported Atari 100k results above the human mean: TWM 0.956 mean human-normalized score (HNS), IRIS 1.046, STORM 1.267 with one demonstration and 1.223 without \cite{robine2023transformer,micheli2023transformers,zhang2023storm}. Follow-ups tokenise only what changes between frames \cite{micheli2024efficient}, predict latent tokens with MaskGIT \cite{burchi2025accurate}, add a contrastive objective \cite{burchi2025transformer}, or refine the tokenizer \cite{dedieu2025improving}. Transformers also carry multi-agent models \cite{zhang2024decentralized,kich2026action}, offline pretraining across 15 Atari games \cite{cheng2025scaling} and a generalist multi-game model \cite{kim2026deriving}. State-space backbones (Mamba and related models) appear from 2024 as a linear-time alternative \cite{he2025glam,li2026twin,wang2025dyn}.

Diffusion models enter the C1 set in 2024. DIAMOND trained Atari agents inside a diffusion model and added a playable CS:GO model \cite{alonso2024diffusion}. GameNGen ran DOOM at 20 frames per second (FPS) on one TPU, and viewers picked the real game only about half the time in three-second clips \cite{valevski2025diffusion}. Across all 155 included studies, the overview table shows diffusion moving from 0 studies before 2024 to 13 in 2025 and 2026, while CNN, VAE and GAN predictors fall from 11 studies in 2018 to 2021 to 6 from 2024 on.

MuZero-style models learn only what search needs (value, policy and reward) and do not reconstruct observations. C1 examples model chance outcomes for backgammon and 2048 \cite{antonoglou2022planning}, add rotation equivariance \cite{deac2023equivariant}, pretrain from action-free video \cite{ye2023become}, separate history from the current observation \cite{pu2025unizero}, or add self-supervised losses \cite{scholz2021improving}.

Language models and programs form a separate branch. Worldformer and a pretrained language model predict knowledge-graph changes in Jericho text games \cite{ammanabrolu2021knowledge,kim2022plm}. Other studies use language models as next-state predictors for puzzles, text games, 2048 boards and StarCraft II \cite{yang2025efficient,wu2025rlvr,wang2025empowering,zhang2026novawm}, or align them with learned rules \cite{zhou2025wall}. Program-based world models are written or inferred by an LLM or a search procedure: BYTESIZED32 generates whole text games as Python \cite{wang2023bytesized32}, PoE-World combines many small programmatic experts for Pong and Montezuma's Revenge \cite{piriyakulkij2025poe}, and Finite Automata Extraction learns sprite rules for Pac-Man and River Raid from one gameplay video \cite{goel2026finite}. Under the team ruling, such models count as learned only when a neural network or LLM produces them.

### What is generated

Of the 62 C1 studies, 30 predict a latent state, 14 a structured state (vectors, grids, knowledge graphs or text), 13 pixels or video, 3 executable code and 2 a 3D scene. Pixel output is the norm for player-facing models; latent output is the norm for agent-facing ones. Whole interactive games are generated in two cases: as text games with code \cite{wang2023bytesized32} and as an open-ended life simulation, where an LLM drives mechanics and state and a diffusion model draws the character \cite{li2025unbounded}. Scene-level generation with user editing uses neural radiance fields \cite{wmenapace2022playable,kli2026dynamic}. Causal and object-factored models predict which objects an action affects \cite{wang2022causal,lei2023variational,wang2025dyn}.

### Offline or real time

Most agent-facing models are used during training only, so their speed is reported as training throughput, not interactive frame rate. The screening notes flag this repeatedly: TWM's 653 frames per second describes policy execution without the transformer \cite{robine2023transformer}, and Delta-IRIS's 20 versus 2 FPS is training-time data collection \cite{micheli2024efficient}. Player-facing models report interactive speed: GameNGen 20 FPS on one TPU (50 FPS for a distilled one-step variant) \cite{valevski2025diffusion}, Genie about 1 FPS with 11B parameters \cite{bruce2024genie}, UNBOUNDED about one refresh per second \cite{li2025unbounded}, and AnimeGamer 24 seconds per turn \cite{jcheng2025animegamer}.

### Domains in C1

Atari is the primary domain for 18 of the 62 C1 studies, mostly at the Atari 100k budget. Simulated control (8), text and symbolic games (7), open-world games such as Crafter and Minecraft (6) and multi-agent StarCraft (6) follow. Only GameNGen and DIAMOND's CS:GO model generate a commercial-scale 3D game in this category.

### Problems the studies report

The notes repeat a small set of failure modes. Small objects are lost or blurred in token and pixel models \cite{micheli2023transformers,zhang2023storm}. History is short: GameNGen sees only 64 frames, about 3.2 seconds \cite{valevski2025diffusion}, and DIAMOND degrades on actions not seen in training \cite{alonso2024diffusion}. Stochastic entities and whole-screen changes are hard to learn \cite{bamford2020neural}. Training is expensive for the large models: GameNGen used 128 TPU-v5e devices \cite{valevski2025diffusion}, and Genie was trained on 30k hours of video \cite{bruce2024genie}. Reward prediction can be the bottleneck in sparse-reward games, where DreamerV3 predicted almost no reward in Crafter until rewards were smoothed \cite{lee2024dreamsmooth}. Models also overfit early experience \cite{qiao2024mind}.

### Reporting caveats to carry into the text

Atari 100k scores are not always comparable across studies. Means, medians and IQMs differ; some baselines are borrowed rather than rerun; and some studies use 25 or 20 of the 26 games. Keep the metric name with every number. Results pooled across environments (for example \cite{shahane2025training}) carry the team's "use with caution" ruling.

### Tables and figures to prepare

- Taxonomy table: model family by prediction space, with example citations (from the table below and `00_overview.md`).
- Timeline figure: model family by year (overview table "Model family by period").
- Short table of player-facing generators: output, control input, frame rate, hardware.

<!-- BEGIN GENERATED: rebuilt by build_notes.py, edit above this line -->

## Taxonomy table: main studies (62)

Model family, prediction space and domain are hand-assigned in `study_tags.csv`; check them before quoting counts.

| Cite key | Year | Model family | Predicts | Environments | Also useful for |
|---|---|---|---|---|---|
| `bamford2020neural` | 2020 | CNN, VAE or GAN predictor | Pixels or video | GVGAI games incl. Sokoban | C2, C5 |
| `kaiser2020model` | 2020 | CNN, VAE or GAN predictor | Pixels or video | Atari (26 games) | C2, C3, C5 |
| `serban2020bottleneck` | 2020 | Feed-forward or ensemble dynamics | Structured state (vector, grid, graph, text) | Home World text game | C2, C4, C5 |
| `swkim2020simulate` | 2020 | CNN, VAE or GAN predictor | Pixels or video | Pac-Man, VizDoom | C2, C3 |
| `yzhong2020disentangling` | 2020 | CNN, VAE or GAN predictor | Pixels or video | Atari | C2 |
| `ammanabrolu2021knowledge` | 2021 | Transformer (token or latent) | Structured state (vector, grid, graph, text) | Jericho text games | C2, C3, C5 |
| `andersen2021increasing` | 2021 | CNN, VAE or GAN predictor | Pixels or video | Deep Maze, Deep Line Wars | C2, C4, C5 |
| `andersen2021oracle` | 2021 | CNN, VAE or GAN predictor | Latent state | CartPole, DeepRTS, HalfCheetah | C2, C4, C5 |
| `hafner2021mastering` | 2021 | Recurrent latent (RSSM, Dreamer family) | Latent state | Atari (55 games) | C2 |
| `scholz2021improving` | 2021 | Value-equivalent model with search (MuZero family) | Latent state | CartPole, LunarLander | C2, C3, C4, C5 |
| `antonoglou2022planning` | 2022 | Value-equivalent model with search (MuZero family) | Latent state | backgammon, 2048, Go | C2 |
| `jain2022robust` | 2022 | Recurrent latent (RSSM, Dreamer family) | Latent state | BringBackShapes, DMC | C2, C3, C4, C5 |
| `kim2022plm` | 2022 | Language model as world model | Structured state (vector, grid, graph, text) | Jericho text games | C2, C3, C5 |
| `schiewer2022modular` | 2022 | Feed-forward or ensemble dynamics | Structured state (vector, grid, graph, text) | gridworlds, ViZDoom | C2, C3, C4, C5 |
| `wang2022causal` | 2022 | Other (NeRF, spiking, causal, hybrid) | Structured state (vector, grid, graph, text) | colour-change causal simulator | C2, C5 |
| `wmenapace2022playable` | 2022 | Other (NeRF, spiking, causal, hybrid) | 3D scene | tennis video, Minecraft | C2, C3, C4, C5 |
| `deac2023equivariant` | 2023 | Value-equivalent model with search (MuZero family) | Latent state | MiniPacman, Chaser | C2, C4, C5 |
| `lei2023variational` | 2023 | Other latent dynamics | Latent state | four-particle physics simulator | C5 |
| `meng2023filtered` | 2023 | Other latent dynamics | Latent state | SMAC, toy MMDP | C2 |
| `micheli2023transformers` | 2023 | Transformer (token or latent) | Pixels or video | Atari 100k | C2, C4, C5 |
| `robine2023transformer` | 2023 | Transformer (token or latent) | Latent state | Atari 100k | C2, C3, C4, C5 |
| `wang2023bytesized32` | 2023 | LLM- or search-synthesised program | Executable code | generated text games | C4, C5 |
| `wu2023models` | 2023 | Feed-forward or ensemble dynamics | Structured state (vector, grid, graph, text) | SMAC | C2, C3 |
| `ye2023become` | 2023 | Value-equivalent model with search (MuZero family) | Latent state | Atari 100k | C2, C4, C5 |
| `yuan2023task` | 2023 | Recurrent latent (RSSM, Dreamer family) | Latent state | DMC, Atari | C2 |
| `zhang2023storm` | 2023 | Transformer (token or latent) | Latent state | Atari 100k | C2, C3, C4, C5 |
| `alonso2024diffusion` | 2024 | Diffusion | Pixels or video | Atari 100k, CS:GO | C2, C3, C4, C5 |
| `bruce2024genie` | 2024 | Transformer (token or latent) | Pixels or video | 2D platformer videos, CoinRun | C2, C3, C4, C5 |
| `lan2024sample` | 2024 | Transformer (token or latent) | Latent state | Atari 100k, DMC | C2, C3, C4, C5 |
| `lee2024dreamsmooth` | 2024 | Recurrent latent (RSSM, Dreamer family) | Latent state | Crafter, RoboDesk, Shadow Hand, Earthmoving, DMC, Atari | C2, C5 |
| `micheli2024efficient` | 2024 | Transformer (token or latent) | Pixels or video | Crafter | C4 |
| `qiao2024mind` | 2024 | Feed-forward or ensemble dynamics | Structured state (vector, grid, graph, text) | DMC, Atari (MBPO, DreamerV2) | C2, C4, C5 |
| `zhang2024decentralized` | 2024 | Transformer (token or latent) | Latent state | SMAC, MAMuJoCo | C2, C3, C4, C5 |
| `zhang2024language` | 2024 | Transformer (token or latent) | Structured state (vector, grid, graph, text) | MESSENGER | C2, C3, C4, C5 |
| `burchi2025accurate` | 2025 | Transformer (token or latent) | Latent state | Crafter | C2, C3, C4 |
| `burchi2025transformer` | 2025 | Transformer (token or latent) | Latent state | Atari 100k, DMC | C2, C3, C4, C5 |
| `cheng2025scaling` | 2025 | Transformer (token or latent) | Latent state | Atari offline (15 games) | C2, C4, C5 |
| `dedieu2025improving` | 2025 | Transformer (token or latent) | Pixels or video | Craftax-classic | C2, C3, C4, C5 |
| `hafner2025mastering` | 2025 | Recurrent latent (RSSM, Dreamer family) | Latent state | Atari, ProcGen, DMLab, DMC, Crafter, Minecraft (150+ tasks) | C2, C4, C5 |
| `he2025glam` | 2025 | State-space sequence model (S4, S5, Mamba) | Latent state | Atari 100k | none |
| `jcheng2025animegamer` | 2025 | Language model as world model | Pixels or video | anime life simulation | C2, C3 |
| `li2025unbounded` | 2025 | Language model as world model | Structured state (vector, grid, graph, text) | character life-simulation game | C2, C3, C4, C5 |
| `piriyakulkij2025poe` | 2025 | LLM- or search-synthesised program | Executable code | Pong, Montezuma's Revenge | C2 |
| `pu2025unizero` | 2025 | Value-equivalent model with search (MuZero family) | Latent state | Atari, DMC, VisualMatch | C2, C3, C4, C5 |
| `shahane2025training` | 2025 | CNN, VAE or GAN predictor | Latent state | CARLA, DMC, 2D maze | C4 |
| `valevski2025diffusion` | 2025 | Diffusion | Pixels or video | DOOM, Chrome Dino | C2, C3, C4, C5 |
| `wang2025dyn` | 2025 | State-space sequence model (S4, S5, Mamba) | Latent state | Procgen | C2, C3, C4 |
| `wang2025empowering` | 2025 | Language model as world model | Pixels or video | 2048 | C2, C4 |
| `wang2025leveraging` | 2025 | CNN, VAE or GAN predictor | Latent state | SMAC, LBF, MAMuJoCo | C2 |
| `wu2025rlvr` | 2025 | Language model as world model | Structured state (vector, grid, graph, text) | text games | C4, C2 |
| `yang2025efficient` | 2025 | Language model as world model | Structured state (vector, grid, graph, text) | Game24, BlocksWorld, BabyAI | C2 |
| `zhang2025dymodreamer` | 2025 | Recurrent latent (RSSM, Dreamer family) | Latent state | Atari 100k, DMC, Crafter | C3 |
| `zhou2025wall` | 2025 | Language model as world model | Structured state (vector, grid, graph, text) | Mars, ALFWorld | C2, C3, C4, C5 |
| `goel2026finite` | 2026 | LLM- or search-synthesised program | Executable code | Pac-Man, River Raid | C4, C5 |
| `kich2026action` | 2026 | Transformer (token or latent) | Latent state | SMAC | C2 |
| `kim2026deriving` | 2026 | Transformer (token or latent) | Latent state | Atari 100k, Pushblock 3D | C2, C3, C4, C5 |
| `kli2026dynamic` | 2026 | Other (NeRF, spiking, causal, hybrid) | 3D scene | Replica, UAV-Recon (NeRF scenes) | C2, C4, C5 |
| `li2026twin` | 2026 | State-space sequence model (S4, S5, Mamba) | Latent state | Atari 100k | none |
| `li2026vehicle` | 2026 | Recurrent latent (RSSM, Dreamer family) | Latent state | MetaDrive, CARLA | C2, C5 |
| `wang2026beyond` | 2026 | Recurrent latent (RSSM, Dreamer family) | Latent state | CARLA, DMC, Atari | C2, C3, C4, C5 |
| `ywang2026dwc` | 2026 | Feed-forward or ensemble dynamics | Structured state (vector, grid, graph, text) | MuJoCo | C2 |
| `zhang2026novawm` | 2026 | Language model as world model | Structured state (vector, grid, graph, text) | StarCraft II | C2, C3, C4, C5 |

**Main studies by model family:** Transformer (token or latent) 15; CNN, VAE or GAN predictor 8; Recurrent latent (RSSM, Dreamer family) 8; Language model as world model 8; Feed-forward or ensemble dynamics 5; Value-equivalent model with search (MuZero family) 5; Other (NeRF, spiking, causal, hybrid) 3; LLM- or search-synthesised program 3; State-space sequence model (S4, S5, Mamba) 3; Other latent dynamics 2; Diffusion 2.

**Main studies by primary domain:** Atari 18; Simulated control (DMC, MuJoCo, Gym) 8; Text and symbolic games 7; Multi-agent games (StarCraft, MPE) 6; Open-world games (Crafter, Minecraft) 6; Board, puzzle and grid games 5; 3D navigation (ViZDoom, DMLab, Memory Maze, Habitat) 3; Driving simulators 3; Real video with game or synthetic data, VR 2; Procgen and 2D platformers 2; Other simulators 2.

## Study notes: main studies (62)

Summary and screening note as recorded at full-text screening. Numbers come from the papers via the screener; check the PDF before quoting.

### Neural Game Engine: Accurate learning of generalizable forward models from pixels.

`bamford2020neural` · Bamford and Lucas (2020) · IEEE Conference on Computatonal Intelligence and Games, CIG · corpus S394 · screened by Tarun · also useful for C2, C5

**Summary.** The Neural Game Engine uses the current screen and the player’s move to predict the next image and reward. It was tested in Sokoban, where the player pushes boxes onto target squares. It got every tile and reward correct in the reported 500-step Sokoban tests and also worked across different level sizes. Random objects and changes that affect the whole screen were harder to model.

**Screening note.** The Neural Game Engine predicts the next frame and reward from game pixels and a player action. Selective gating helps preserve tile structure during multi-step prediction. Tests use ten deterministic General Video Game AI environments. For Sokoban, the reported 500-step tests achieved perfect tile and reward accuracy and the approach transferred to different level sizes. Stochastic entities and changes spanning the entire game state remain limitations.

### MODEL BASED REINFORCEMENT LEARNING FOR ATARI

`kaiser2020model` · Kaiser et al. (2020) · 8th International Conference on Learning Representations, ICLR 2020 · corpus S138 · screened by Nikhil · also useful for C2, C3, C5

**Summary.** SimPLe: stochastic video-prediction world model (with a new discrete-latent architecture) conditioned on the agent's action, used to train a PPO policy entirely inside the learned simulator. Tested on 26 Atari games at 100k interactions (about 2 hours of play); beats Rainbow and PPO at that budget on most games, by over 10x on some.

**Screening note.** ICLR 2020 full paper, 28 pp. Atari 100k. Action-conditioned frame + reward prediction. Foundational for Atari 100k benchmark.

### The bottleneck simulator: A model-based deep reinforcement learning approach

`serban2020bottleneck` · Serban et al. (2020) · Journal of Artificial Intelligence Research · corpus S338 · screened by Sameen · also useful for C2, C4, C5

**Summary.** The Bottleneck Simulator groups similar game states, learns how actions move between groups, and uses those predictions for practice. In Home World, the best setting completes an average of 63.3% of games versus 57.5% for state abstraction and 30.1% for the starting Q-learning player.

**Screening note.** Complete collected 42-page JAIR 2020 article including appendices. Home World independently establishes game-domain eligibility; Alexa dialogue is a separate application. The simulator predicts action-conditioned abstract next states and samples compatible full states, rather than generating new textual worlds. Home World uses a warm-started policy and roughly 1,500 model-training transitions, plus repeated 20-episode game evaluations every 150 simulator rollouts for selection/stopping. Table 1's learned variants use ten runs/95% intervals; the starting baseline was trained once per setting. Performance varies with cluster count and can trail state abstraction. Dialogue A/B results are mixed, and evaluations inside the learned simulator can be optimistic. Keep game data, 500k dialogue transitions, crowd labels, simulated rollouts and live ratings separate. Error bounds are conditional and counting-complexity claims are not measured compute savings. No persistent-memory or broad text-world generalization claim is established.

### Learning to Simulate Dynamic Environments With GameGAN

`swkim2020simulate` · S. W. Kim et al. (2020) · 2020 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) · corpus I118 · screened by Tarun · also useful for C2, C3

**Summary.** GameGAN draws the next game frame after a key press. It stores a map of places the player has visited so the model can draw them again when the player returns. An agent trained to dodge threats in the generated version of VizDoom scored an average of 765 on the original game. The paper used 750 as the score needed to solve that task.

**Screening note.** GameGAN renders the next game screen from a key press. An external spatial map and separate static and dynamic rendering paths help keep the scene consistent as the player moves. Tests use modified Pac-Man and VizDoom. The agent trained in generated VizDoom scored 765 on the original task against a 750-point solve threshold. Scene consistency and downstream agent performance are evaluated separately.

### Disentangling Controllable Object Through Video Prediction Improves Visual Reinforcement Learning

`yzhong2020disentangling` · Y. Zhong et al. (2020) · ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) · corpus I036 · screened by Tarun · also useful for C2

**Summary.** The model predicts which part of the Atari screen changes in response to the player’s action. In Seaquest, for example, it picks out the submarine. The agent gets that part of the image as an extra input and earns a bonus when the prediction is wrong. With both changes, the score on the paper’s common scale for Atari games rose from 222.8% to 261.4%.

**Screening note.** An action-conditioned Atari video predictor separates the player-controlled image region from the background. Double DQN uses the learned object representation and a prediction-based exploration bonus while the original game supplies observations. The reported normalized score increased from 222.8% to 261.4%. This evaluates whether an action-responsive prediction objective supports representation learning and policy performance.

### Learning Knowledge Graph-based World Models of Textual Environments

`ammanabrolu2021knowledge` · Ammanabrolu and Riedl (2021) · Advances in Neural Information Processing Systems · corpus S433 · screened by Nikhil · also useful for C2, C3, C5

**Summary.** Worldformer: transformer world model for text-based games that, given the current knowledge graph and the player's text action, predicts the change to the world as a knowledge graph and generates the set of valid next actions. Tested zero-shot on unseen Jericho games (JerichoWorld); clearly better graph and action prediction (EM and F1) than earlier textual world models.

**Screening note.** NeurIPS 2021, 19 pp. Text-based games (Jericho). Structural, action-conditioned prediction.

### Increasing sample efficiency in deep reinforcement learning using generative environment modelling

`andersen2021increasing` · Andersen et al. (2021) · Expert Systems · corpus S467 · screened by Nikhil · also useful for C2, C4, C5

**Summary.** DVAE-SWAGAN: Dreaming Variational Autoencoder extended with GAN training and stochastic weight averaging that predicts the next game state from the current state and action, so RL agents (DQN, TRPO, PPO) can train on generated experience. Tested in the authors' new Deep Maze game and Deep Line Wars; agents trained only on artificial data reach 89-96% of optimal path performance on 21x21 mazes (versus 64-78% with the plain DVAE).

**Screening note.** Expert Systems 2021 (Wiley journal, special issue), 15 pp. Custom maze and RTS-style games.

### ORACLE: End-to-End Model Based Reinforcement Learning

`andersen2021oracle` · Andersen et al. (2021) · Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics) · corpus S052 · screened by Sameen · also useful for C2, C4, C5

**Summary.** ORACLE learns how actions change observations, rewards, and costs, then trains several policies inside the model and combines their choices by voting. Its best reported settings converge at 390,000 steps in CartPole, 600,000 in DeepRTS Deathmatch, and 725,000 in HalfCheetah.

**Screening note.** Complete collected 14-page conference chapter; simulated control and DeepRTS, not physical-robot deployment. Model learning uses observed expert/RL interaction before ensemble policy training, so do not interpret the title as zero target-environment data. Table 2 convergence counts average five repetitions, rounded to 1,000; N/A means no convergence within 1M steps. Shared-model Table 3 repeats SWA Off / VQ On / LL 30 / AGC On with 565,000 and 596,000 steps, while the prose recommends all settings enabled: flagged for clarification. HalfCheetah is labeled v0 in the methods/Table 2 but v1 in Figure 1. Pretraining data, matched total interaction/compute budgets and curve uncertainty are incompletely specified. Latent leap 30 is not a memory horizon; joint multi-environment training is not held-out task generalization. Current explicit team flag: No; retain the reporting caveat in Notes and qualify or omit affected numerical claims.

### MASTERING ATARI WITH DISCRETE WORLD MODELS

`hafner2021mastering` · Hafner et al. (2021) · ICLR 2021 - 9th International Conference on Learning Representations · corpus S478 · screened by Tarun · also useful for C2

**Summary.** DreamerV2 learns a compact description of an Atari game from its images. The model predicts how the game state changes after an action, and the agent trains on the sequences the model generates. Across 55 games, the median score after 200 million steps was 2.15 on a scale where 1.0 represents the human reference. IQN and Rainbow scored 1.29 and 1.47.

**Screening note.** DreamerV2 learns a recurrent state-space model with discrete stochastic latents from Atari observations and actions. It trains behavior on imagined action-conditioned state sequences and uses the original game for experience and evaluation. Across 55 Atari games at 200M steps, median performance was 2.15× the human gamer reference versus 1.29× for IQN and 1.47× for Rainbow. The median limits the influence of extreme scores in a few games.

### Improving Model-Based Reinforcement Learning with Internal State Representations through Self-Supervision

`scholz2021improving` · Scholz et al. (2021) · Proceedings of the International Joint Conference on Neural Networks · corpus S260 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** The method adds two training objectives to MuZero so its learned state better reflects what the agent observes and how that changes. Together, they raise mean return from 281.42 to 410.59 on CartPole and from −34.86 to 100.46 on LunarLander.

**Screening note.** Complete collected eight-page IJCNN 2021 paper. Uses muzero-general with auxiliary reconstruction and stop-gradient latent-consistency losses; MCTS still plans in learned latent dynamics, and the decoder can be removed after training. Own experiments are CartPole-v1/LunarLander-v2, not the original MuZero Chess/Go/Atari benchmarks or a demonstrated robot deployment. Results average 32/25 runs; Table II gives mean ± SD over the final 500 training steps, not confidence intervals or best-checkpoint scores. Budgets are 10k/30k optimizer steps, K=10 and 50 MCTS simulations, not specified environment-step totals. Both losses improve means; consistency alone has modest CartPole benefit. Reward-free pretraining uses a separate 5k-update phase, helps early LunarLander learning but lowers final CartPole mean. The authors explicitly leave direct latent-consistency and beyond-K prediction validation to future work. GPU experiment duration is about 2–3 days without normalized allocation or inference latency. Main C1; additional C2/C3/C4/C5; team flag No.

### PLANNING IN STOCHASTIC ENVIRONMENTS WITH A LEARNED MODEL

`antonoglou2022planning` · Antonoglou et al. (2022) · ICLR 2022 - 10th International Conference on Learning Representations · corpus S366 · screened by Tarun · also useful for C2

**Summary.** Stochastic MuZero predicts what a player’s move changes, then predicts what can happen by chance before the next move. In backgammon, that means the planner can examine several possible dice rolls. With 1,600 search simulations, the method matched GNUbg Grandmaster, an established backgammon program. It also improved on standard MuZero in the puzzle game 2048.

**Screening note.** Stochastic MuZero predicts an afterstate for a chosen move and then models the possible chance outcomes. Tree search can branch over those learned outcomes in games such as 2048 and backgammon. In backgammon, search with 1,600 simulations matched GNUbg Grandmaster. Results improved on 2048 while retaining MuZero’s superhuman Go performance. This separates state changes due to player action from those due to chance.

### Learning Robust Dynamics through Variational Sparse Gating

`jain2022robust` · Jain et al. (2022) · Advances in Neural Information Processing Systems · corpus S343 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** The models learn which parts of an environment’s internal representation to update after an action and carry the rest forward. In BringBackShapes without distractors, the share of visited objects left unscored falls from 14.67% with DreamerV2 to 1.38% with VSG.

**Screening note.** Verified local source: retrival/S343-Learning-Robust-Dynamics-NeurIPS-2022.pdf. Official main-conference DOI 10.52202/068431-0118. Table 1 supports the Summary. Keep the 4.9-score and training-budget discrepancy in the extraction notes.

### PLM-based World Models for Text-based Games

`kim2022plm` · Kim et al. (2022) · Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing, EMNLP 2022 · corpus S006 · screened by Nikhil · also useful for C2, C3, C5

**Summary.** Uses pre-trained language models (T5-style) as the whole world model for text-based games, reformulating generation as constrained decoding that splits actions into verb templates and objects, to predict both the next valid actions and the knowledge-graph change caused by an action. On JerichoWorld (2.0) it beats Worldformer on valid-action and graph-change prediction and better reflects commonsense than a plain PLM.

**Screening note.** EMNLP 2022 main conference long paper, 18 pp. Text-based games (Jericho).

### Modular Networks Prevent Catastrophic Interference in Model-Based Multi-task Reinforcement Learning

`schiewer2022modular` · Schiewer and Wiskott (2022) · Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics) · corpus S027 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** The method learns separate models of how actions change each task. Across three gridworld and two ViZDoom tasks, it reduces confusion between tasks and beats a same-size shared model on two gridworld tasks and both ViZDoom tasks.

**Screening note.** Published chapter: Springer 2022, DOI 10.1007/978-3-030-95470-3_23, collected volume PDF pp. 322–336 (printed pp. 299–313). ViZDoom uses one training run and 35 evaluation trials per task. Gridworld uses three training runs. Evidence for long-term persistence is limited.

### Causal Dynamics Learning for Task-Independent State Abstraction

`wang2022causal` · Wang et al. (2022) · Proceedings of Machine Learning Research · corpus S453 · screened by Tarun · also useful for C2, C5

**Summary.** The agent changes the color of one object in a simulator. The model learns which other objects are affected and predicts how their colors change. On the version with the most connected objects, it scored 99.1% for identifying which causal links were present, versus 97.7% for the comparison model.

**Screening note.** Team ruling, 14 December 2026: include confirmed. The colour-change simulator results stand on their own. In the color-change simulator, choosing an object’s color affects causally connected objects. The model learns action-conditioned transitions over object features and identifies which state variables matter for downstream tasks. Causal-graph accuracy on the full-graph variant was 99.1% versus 97.7% for Reg (Table 1). Color prediction was also tested on unfamiliar states. The independent color-change experiment supports inclusion. The other evaluation is robot manipulation.

### Playable Environments: Video Manipulation in Space and Time

`wmenapace2022playable` · W. Menapace et al. (2022) · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) · corpus I184 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** Playable Environments learns how objects move in response to user actions and renders the result from a controllable camera. In its tennis benchmark, it reaches 95.7% accuracy in matching actions to motion versus 73.5% for the best corresponding CADDY result. It also tests Minecraft viewpoints.

**Screening note.** Complete collected ten-page CVPR 2022 paper, pp.3574–3583. Main C1; additional C2/C3/C4/C5. Learns compositional style-modulated non-rigid radiance fields plus LSTM object dynamics; users supply discrete object actions/camera/style changes after encoding an initial image. Action labels are unsupervised, but cameras, detections, ground plane and predefined objects are assumed. C3 covers explicit object state and temporal discriminator/style consistency, not proven indefinite world memory. Minecraft provides direct game-domain evidence despite real-video Tennis training. Action evaluation reconstructs held-out sequences using inferred target actions; this is not blind forecasting or a game success rate. Table 3 Tennis: 95.7% Δ-Acc, FVD485; metric-specific best CADDY values are 73.5% and727 from different variants. Some FID/ADD/MDR ablations favor baselines; do not claim all-metric superiority. Reporting/extraction caveat: clarify Δ-MSE scaling across percentage-captioned tables (32.8 versus0.293/0.271); preserve printed values. Human κ0.444 versus0.353 is agreement, not accuracy; participant/protocol details and limitations are in a separate uncollected supplement. No measured real-time FPS, hardware efficiency or indefinite-persistence result is established in this main paper. Personal verification pending; tool entry not confirmed. Current explicit team flag: No; retain the reporting caveat in Notes and qualify or omit affected numerical claims.

### Equivariant MuZero

`deac2023equivariant` · Deac et al. (2023) · Transactions on Machine Learning Research · corpus S156 · screened by Sameen · also useful for C2, C4, C5

**Summary.** Equivariant MuZero learns game dynamics that account for rotations, letting the planner apply what it learned to rotated layouts. In MiniPacman and Chaser, it earns higher returns than standard MuZero on rotated and unfamiliar mazes.

**Screening note.** Predicts action-conditioned latent states for MCTS; it does not render future game frames. Figure 3 reports returns across learner updates from three seeds per model variant (dark shading: ±1 SD; light: seed min/max), without tabulated endpoint scores or explicit significance tests. Exact planning-policy equivariance is conditional on component symmetry; stochastic execution can still produce different trajectories. Chaser uses a standard policy head, so it is a partial-equivariance experiment. Benefits diminish with more training data; known C4 symmetries and two maze games limit generality. No temporal-persistence or wall-clock/FPS benefit is established.

### Variational Causal Dynamics: Discovering Modular World Models from Interventions

`lei2023variational` · Lei et al. (2023) · Transactions on Machine Learning Research · corpus S460 · screened by Tarun · also useful for C5

**Summary.** The simulation has four particles that exert forces on each other. The agent applies force directly to particle 4 only. The model uses images and the applied force to predict how the four particles move. The study measured how closely the model’s internal variables matched the particles’ actual positions. It scored 0.908 versus 0.715 for the recurrent model used for comparison. It also needed less new data to adapt when particle 1 could only move vertically.

**Screening note.** Interactive four-particle physics simulator. Force applied to one particle is the action. The variational latent model predicts changes to the coupled particle system through separate causal transition mechanisms. Adaptation updates the affected mechanisms after an intervention.

### Filtered Observations for Model-Based Multi-agent Reinforcement Learning

`meng2023filtered` · Meng et al. (2023) · Lecture Notes in Computer Science · corpus S135 · screened by Nikhil · also useful for C2

**Summary.** UTOPIA: model-based cooperative MARL that uses guided diffusion to filter redundant information from agents' observations into a purified global state, learns a unified latent world model on it, and plans in that model for policy optimisation. On a toy MMDP and easy to super-hard SMAC maps it is more sample-efficient than strong model-free and model-based MARL baselines.

**Screening note.** ECML PKDD 2023 (LNCS/LNAI 14172, pp. 540-555), 16 pp. Found inside the proceedings PDF 978-3-031-43421-1.pdf, pp. 585-600. SMAC.

### TRANSFORMERS ARE SAMPLE-EFFICIENT WORLD MODELS

`micheli2023transformers` · Micheli et al. (2023) · 11th International Conference on Learning Representations, ICLR 2023 · corpus S226 · screened by Sameen · also useful for C2, C4, C5

**Summary.** IRIS compresses Atari images into tokens and predicts new frames, rewards, and when the game ends in response to actions. Across 26 games with 100,000 real actions each, it reaches an average human-normalized score of 1.046 and exceeds the human reference on ten games.

**Screening note.** Complete collected 21-page ICLR 2023 paper, including Appendices A–H; this is IRIS, distinct from TWM/S207. Main Atari 100k results: five training seeds per game, 100 end-of-training evaluation episodes; mean HNS 1.046, median 0.289, IQM 0.501, 10/26 superhuman games. Historical best-result claim is limited to compared methods without lookahead; EfficientZero's listed search-based results are higher. Model uses 16 image tokens, 20-timestep context and a separate 20-step imagination horizon. A 64-token ablation covers three games only; qualitative coherent rollouts do not establish persistent-world accuracy. Small-object loss and rare-stage double exploration remain failure modes. Ten-million-step results change the update ratio and are separate from the headline. Freeway uses exploration temperature 0.01, distinct from evaluation temperature 0.5. Original compute: about seven days for two Atari environments sharing one A100, averaged by the authors to 3.5 days/environment; do not treat this as individual-run latency or total benchmark cost. No dedicated memory/persistence study or playable rendering FPS is established.

### TRANSFORMER-BASED WORLD MODELS ARE HAPPY WITH 100K INTERACTIONS

`robine2023transformer` · Robine et al. (2023) · 11th International Conference on Learning Representations, ICLR 2023 · corpus S207 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** A Transformer learns to predict future Atari states, rewards, and when episodes end. An agent trains on those simulated outcomes. Across 26 games at 100,000 interactions each, it reaches a mean human-normalized score of 0.956 and a median of 0.505.

**Screening note.** Main comparisons use selected published baselines, not every contemporary planning/world-model method; TWM has five training runs per game versus 100 for several model-free comparator score sets. The 230-step Hero example is qualitative and does not establish general persistent-world accuracy. Deployment omits the transformer, so the reported 653 CPU frames/s is policy execution in Atari, not learned-world video generation speed. Table 3's 23.3-hour runtime is on a P100; do not mix it with the roughly ten-hour A100 figure. Training-time generated states and online encoded states can shift; longer imagination training has mixed effects in the low-data ablations.

### BYTESIZED32: A Corpus and Challenge Task for Generating Task-Specific World Models Expressed as Text Games

`wang2023bytesized32` · Wang et al. (2023) · EMNLP 2023 - 2023 Conference on Empirical Methods in Natural Language Processing, Proceedings · corpus S470 · screened by Nikhil · also useful for C4, C5

**Summary.** BYTESIZED32: corpus of 32 reasoning-focused text games (20k lines of Python) used as in-context templates for GPT-4 to generate new task-specific text games, i.e. explicit, interactive world models expressed as code. GPT-4 produces runnable games on unseen topics 28% of the time, rising to 57% with self-reflection on errors; new automated metrics for technical validity, specification compliance, winnability and physical/commonsense fidelity agree well with expert human ratings.

**Screening note.** EMNLP 2023 main conference, 17 pp. The 'learned model' is an LLM that generates the whole interactive game (a playable text environment), so I3 and I4 pass via 'LLM ... constructs ... virtual environments' and 'users interact with a generated environment'.

### Models as Agents: Optimizing Multi-Step Predictions of Interactive Local Models in Model-Based Multi-Agent Reinforcement Learning

`wu2023models` · Wu et al. (2023) · Proceedings of the 37th AAAI Conference on Artificial Intelligence, AAAI 2023 · corpus S182 · screened by Nikhil · also useful for C2, C3

**Summary.** MAG (Models as Agents): in multi-agent model-based RL, each agent-wise local dynamics model is trained as if it were an agent making multi-step decisions, with current policies treated as its dynamics, so local models account for how their errors spread to others over rollouts. On low-data StarCraft II (SMAC) tasks it clearly beats MAMBA, and model error analysis shows smaller compounding error.

**Screening note.** AAAI 2023 main track, 9 pp. SMAC.

### BECOME A PROFICIENT PLAYER WITH LIMITED DATA THROUGH WATCHING PURE VIDEOS

`ye2023become` · Ye et al. (2023) · 11th International Conference on Learning Representations, ICLR 2023 · corpus S455 · screened by Sameen · also useful for C2, C4, C5

**Summary.** FICC learns how actions change a game by watching videos without action labels, then adapts those predictions for planning. Across 26 Atari games, mean human-normalized score is 1.184 versus 0.638 for EfficientZero trained from scratch, after replay pretraining and 50,000 downstream steps per game.

**Screening note.** Action-free video is used for pretraining only; downstream actual actions are mapped through an adapter into a learned forward dynamics model (§4.3). Main results use 1M replay transitions for pretraining plus 50k downstream environment steps; the 50k pretraining optimizer steps are a different unit. Mean/median HNS are 1.184/0.360, not win rates; three seeds and 100 evaluations per game are described. The claimed 85.6%/65.1% gains over scratch are relative increases. SGI uses a different action-labeled pretraining corpus/budget. Six-game shared pretraining is followed by separate fine-tuning on those same games. Figure 5 latent actions use adjacent observed states; five-step visualization is not blind future prediction or persistence evidence. Continuous-action handling and total compute efficiency remain unestablished.

### Task-aware world model learning with meta weighting via bi-level optimization

`yuan2023task` · Yuan et al. (2023) · Advances in Neural Information Processing Systems · corpus S371 · screened by Nikhil · also useful for C2

**Summary.** TEMPO: bi-level training for a DreamerV2 world model in which a meta-weighter network reweights training samples with a task-aware loss, keeping a likelihood model but focusing it on what matters for the task. Tested on DeepMind Control and Atari; better asymptotic return, stability and convergence speed than DreamerV2 and value-equivalent baselines.

**Screening note.** NeurIPS 2023, 20 pp. DMC + Atari. Action-conditioned RSSM.

### STORM: Efficient Stochastic Transformer based World Models for Reinforcement Learning

`zhang2023storm` · Zhang et al. (2023) · Advances in Neural Information Processing Systems · corpus S111 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** STORM uses a Transformer to predict what happens after Atari actions and train a player on those predictions. Across 26 games, mean human-normalized score is 126.7% with one Freeway demonstration and 122.3% without it. Training takes 4.3 hours on one RTX 3090.

**Screening note.** Complete collected twenty-page NeurIPS 2023 paper with Appendices A–F. The 126.7% mean HNS includes one Freeway trajectory from a pretrained DQN agent (2,048 action steps/8,192 game frames); no-demo mean is 122.3%. Median is 58.4%, not an IQM or completion rate. Five seeds; 20 evaluation episodes per checkpoint; headline scores use final checkpoints. Figure 6 shading is the seed min–max range, not confidence intervals. Training: 100k actions/400k game frames per game, with separate evaluation and offline-demo resources. A run takes 4.3h on RTX 3090; some comparator V100 times are extrapolated. Training FPS is not playable-model rendering FPS. Distinguish 64-step model training sequences, 8-step imagination context, 16-step imagined training horizon and 16-step environment context. The 56-step decoded rollout is qualitative. Small-object errors, model non-stationarity and starting-state distribution mismatch remain limitations; no unlimited world persistence is shown.

### Diffusion for World Modeling: Visual Details Matter in Atari

`alonso2024diffusion` · Alonso et al. (2024) · Advances in Neural Information Processing Systems · corpus S359 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** DIAMOND generates Atari frames in response to actions using a diffusion model, giving an agent a place to practice. Across 26 games, it raises the mean human-normalized score over STORM, with a much smaller improvement in the middle half of scores.

**Screening note.** Collected 28-page arXiv v2 of the NeurIPS 2024 main-track paper. The scaled playable CS:GO section was added after acceptance. Atari: 100k real-environment actions/game, 26 games, five seeds; mean improvement over STORM is clearer than the near-equal IQM, and BBF/EfficientZero have higher overall means under different approaches. About 2.9 days/run on RTX 4090; 13M total parameters versus 4M dynamics-only. Four-frame dynamics history and 15-step policy-training horizon are distinct from 1,000-step drift tests. The one-step ablation selects ten top games and has only one seed, versus five-seed default results. Keep scaled CS:GO's 381M parameters/10 Hz separate from Appendix M's smaller 122M/7.4-Hz, 20-step offline experiment; the latter uses six initial frames, recorded actions and 16-frame clips. Novel-action degeneration and short memory remain; pixel stability is not persistent world correctness. Recorded motorway driving is ancillary, not the basis for game-domain eligibility.

### Genie: Generative Interactive Environments

`bruce2024genie` · Bruce et al. (2024) · Proceedings of Machine Learning Research · corpus S346 · screened by Nikhil · also useful for C2, C3, C4, C5

**Summary.** Genie: 11B-parameter generative interactive environment trained unsupervised on 30k hours of Internet 2D-platformer videos, made of a spatiotemporal video tokenizer, an autoregressive dynamics model and a latent action model with 8 discrete actions learned without action labels. From a text-generated image, sketch or photo it produces a playable, frame-by-frame controllable world (about 1 FPS); evaluated with FVD and a controllability metric (delta-PSNR), with scaling ablations, and latent actions transfer to behaviour cloning in unseen CoinRun levels.

**Screening note.** ICML 2024 (PMLR 235), 27 pp. Platformer game videos + robotics video (secondary). Domain passes on game videos.

### Sample Efficient Deep Reinforcement Learning With Online State Abstraction and Causal Transformer Model Prediction

`lan2024sample` · Lan et al. (2024) · IEEE Transactions on Neural Networks and Learning Systems · corpus S225 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** AMPL groups similar states and uses a Transformer to predict what happens after an action and what reward follows. Agents learn from those predictions. The method records the highest mean score on 14 of 26 Atari games and improves learning on the tested simulated control tasks.

**Screening note.** Complete collected 15-page IEEE TNNLS article; issue year 2024, first online 15 August 2023. AMPL uses β-VAE → adaptive multistep-bisimulation abstraction → action-conditioned causal Transformer latent/reward prediction, with imagined trajectories and multistep λ-target SAC. Main C1; additional C2/C3/C4/C5. Five-seed Atari 100k means: best algorithm score in 14/26 games; clean/noisy DMControl curves report means and SD. The authors report 39.1% distractor-task improvement, without a complete endpoint/aggregation table. Reporting/extraction caveat: Figure 8 Atari ablations use M-steps to 200 and text says 200M, whereas the principal table and sensitivity tests use 100k; do not treat those ablations as matched-budget 100k evidence. CTMP removal also switches to one-step SAC, confounding architecture and model usage. Default L=20; longer rollouts are not consistently better, and no direct prediction-error-versus-horizon or persistent-world-memory evaluation is given. Theoretical loss bound is tabular and qualitative for the neural implementation. Training throughput is 36.4 frames/s on Pong and 36.1 on Cheetah-Run on i9-12900H/RTX3080, not rendering/inference FPS. Personal verification pending; tool entry not confirmed. Current explicit team flag: No; retain the reporting caveat in Notes and qualify or omit affected numerical claims. Verified Table III, PDF p. 11: Upndown at L=10 is 7951 ± 2376.

### DREAMSMOOTH: IMPROVING MODEL-BASED REINFORCEMENT LEARNING VIA REWARD SMOOTHING

`lee2024dreamsmooth` · Lee et al. (2024) · 12th International Conference on Learning Representations, ICLR 2024 · corpus S075 · screened by Nikhil · also useful for C2, C5

**Summary.** DreamSmooth: shows that reward prediction is often the bottleneck of model-based RL with sparse rewards (e.g. DreamerV3 predicts almost no reward in Crafter), and has the world model predict a temporally smoothed reward instead of the exact per-step reward. Plugged into DreamerV3, TD-MPC and MBPO it reaches state-of-the-art sample efficiency and final performance on long-horizon sparse-reward tasks (RoboDesk, Shadow Hand, Earthmoving, Crafter) without hurting DMC or Atari.

**Screening note.** ICLR 2024, 20 pp. The reward head is part of an action-conditioned world model (not a standalone reward predictor), so I4 passes. RoboDesk/Shadow Hand are simulated.

### Efficient World Models with Context-Aware Tokenization

`micheli2024efficient` · Micheli et al. (2024) · Proceedings of Machine Learning Research · corpus S007 · screened by Tarun · also useful for C4

**Summary.** Delta-IRIS predicts what changes between game frames after the player acts. It represents those changes with codes and uses them to draw the next frame. In Crafter, a game about gathering resources and making tools, it scored 16.1 after 10 million frames, versus 15.1 for DreamerV3 XL. It also collected game frames during training ten times as fast as the IRIS baseline that used 64 codes per frame.

**Screening note.** Delta-IRIS uses action history and recent observations to predict discrete codes for changes between frames. A decoder applies the predicted change to produce the next observation. The model can devote tokens to changes instead of repeatedly encoding static content. At 10M Crafter frames, the score was 16.1 versus 15.1 for DreamerV3 XL. The training setup collected 20 frames per second versus 2 for 64-token IRIS. These figures measure training throughput.

### Mind the Model, Not the Agent: The Primacy Bias in Model-Based RL

`qiao2024mind` · Qiao et al. (2024) · Frontiers in Artificial Intelligence and Applications · corpus S038 · screened by Sameen · also useful for C2, C4, C5

**Summary.** The study finds that world models can become biased toward early training experience and tests periodically resetting their weights. Resets help most when early overfitting is pronounced. On DeepMind Control tasks, the aggregate score improves slightly, with overlapping 95% confidence intervals.

**Screening note.** Complete collected eight-page ECAI 2024 paper; referenced Appendices A/C are not included. Main DMC/Atari aggregates select the best results across model-update ratios for each method. DMC gains are modest with overlapping 95% intervals; HalfCheetah shows little benefit. MBPO resets the last two hidden layers of all seven models every 20k steps. DreamerV2 resets only its transition-predictor hidden layer using 20% old plus 80% random weights; the stated 200k-environment-step interval needs clarification for Atari 100k (team flag). Do not assume an unstated frame/action conversion or alternate schedule. Model-accuracy tests are MBPO-only; the one-million-step SAC runs supply diagnostic data. AutoMBPO's model-update ratio is fixed in the comparison, and no wall-clock/compute savings are measured. “10” is sometimes shorthand for a default-ratio multiplier, not necessarily ten optimizer updates per step. This concerns learning plasticity, not persistent world-state memory. Current explicit team flag: No; retain the reporting caveat in Notes and qualify or omit affected numerical claims.

### Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models

`zhang2024decentralized` · Zhang et al. (2024) · Transactions on Machine Learning Research · corpus S307 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** MARIE shares information across agents to predict the consequences of their actions and generate practice for their policies. In one StarCraft II scenario, it reaches a 78.4% win rate at 200,000 steps versus 13.4% for MAMBA. It also tests simulated multi-agent control.

**Screening note.** Full collected 28-page TMLR article including appendices; journal year is 2025, as recorded in the corrected desk corpus. Uses vector observations and learned latent/token dynamics, not rendered video. SMAC budgets are 100k/200k/400k environment steps with four seeds; default imagination horizons are 15/8/5. The 25-step error analysis and horizon ablation do not establish persistent-world memory. Deployment avoids dynamics/aggregation inference but retains VQ-VAE observation preprocessing. MARIE is larger than MAMBA; reported model sizes are MB. Rough training cost is 1–4 days and 22 GB GPU memory on an RTX 3090. MAMuJoCo is best on two of three tasks; MAMBA's Walker curve stops at 1M steps. Aggregation FLOPs are component costs, not end-to-end latency.

### Language-Guided World Models A Model-Based Approach to AI Control

`zhang2024language` · Zhang et al. (2024) · SpLU-RoboNLP 2024 - 4th Workshop on Spatial Language Understanding and Grounded Communication for Robotics, Proceedings of the Workshop · corpus S149 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** EMMA-LWM uses a text manual to connect game objects and actions to their likely outcomes. On the hardest MESSENGER-WM split, precision for predicting nonzero rewards rises from 0.50 to 0.70, and average return rises from 0.30 to 0.62 under the reported imitation setup.

**Screening note.** Team ruling, 14 December 2026: include confirmed. Full-length peer-reviewed workshop paper passes I1. Full archival peer-reviewed workshop paper. Experiments use idealized entity-disentangled MESSENGER grids, not pixel-based worlds or physical robots; trajectories are at most 32 steps. Human feedback is simulated using manuals and rule-based/learned experts. Five world-model seeds support Table 1, but policy adaptation uses one selected world-model run; its reported confidence intervals are across environments. Appendix D says 10 test environments per split, whereas Table 6 says 30 per split: clarify this sampling description with the team. Return values are rewards, not success percentages; no general human-safety guarantee is established. Team flag also covers workshop status under the user instruction of 22 November 2026: confirm that this full peer-reviewed SpLU-RoboNLP 2024 workshop paper is eligible under I1; retain the existing sampling question.

### Accurate and Efficient World Modeling with Masked Latent Transformer

`burchi2025accurate` · Burchi and Timofte (2025) · Proceedings of Machine Learning Research · corpus S004 · screened by Nikhil · also useful for C2, C3, C4

**Summary.** EMERALD: Dreamer-style world model with a spatial latent state and a MaskGIT transformer predictor that generates accurate latent trajectories conditioned on actions, so the agent trains in latent space without decoding pixels. On Crafter (10M steps) it scores 58.1% versus 50.5% for human experts and 42.5% for Delta-IRIS, unlocks all 22 achievements, and collects 27 FPS on an RTX 3090 (faster than Delta-IRIS).

**Screening note.** ICML 2025 (PMLR 267), 19 pp. Crafter. Reports FPS.

### LEARNING TRANSFORMER-BASED WORLD MODELS WITH CONTRASTIVE PREDICTIVE CODING

`burchi2025transformer` · Burchi and Timofte (2025) · 13th International Conference on Learning Representations, ICLR 2025 · corpus S329 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** TWISTER teaches a Transformer to distinguish likely future states from alternatives and lets the agent practice inside the model. In 26 Atari games at 100,000 interactions each, the mean human-normalized score rises from 112% to 162% compared with the same model without that prediction objective.

**Screening note.** Atari 100k means 100k agent interactions/400k frames with action repeat; scores average five seeds. The 162%/77% figures are mean/median human-normalized returns; the matched No AC-CPC ablation is 112%/44%. Claims concern the paper's model-based comparison without look-ahead search. Removing future-action conditioning from CPC does not remove action conditioning from the dynamics. K=10 contrastive steps, H=15 imagination, attention context 8 and sequence length 64 are distinct; decoded rollouts do not prove persistent world memory. Appendix DMC scores use a separate 1M-step budget and are not percentages. No wall-clock/FPS advantage is measured.

### SCALING OFFLINE MODEL-BASED RL VIA JOINTLY-OPTIMIZED WORLD-ACTION MODEL PRETRAINING

`cheng2025scaling` · Cheng et al. (2025) · 13th International Conference on Learning Representations, ICLR 2025 · corpus S049 · screened by Sameen · also useful for C2, C4, C5

**Summary.** JOWA trains one Transformer to predict the effects of actions and estimate how valuable those actions are, then searches possible moves. On 15 Atari games using prerecorded data, its middle-half average human-normalized score is 78.9% versus 50.2% for EDT.

**Screening note.** Full collected 23-page ICLR 2025 paper. Team flag: PDF abstract claims 71.4% average improvement, while official proceedings HTML says 31.6%; retain exact table scores pending version/aggregation clarification. Pretraining uses 10M transitions per game across 15 games (150M total; about 6B tokens), not an Atari 100k budget. 78.9% is IQM HNS; median is 45.6%. Held-out transfer uses 5k expert transitions per game plus 50k fine-tuning updates and selects the best checkpoint; 64.7% is IQM DQN-normalized score, not HNS or zero-shot performance. Sixteen evaluation episodes are not independent training seeds; tables lack confidence intervals. Main pretraining excludes synthetic transitions/planning; model use is decision-time search, with synthetic segments also described for fine-tuning. Search improves scores but is slower than no search; its MCTS speed comparison covers seven selected games. Optimality claims are conditional. Synthetic pretraining worsens results in a separate COMBO-based ablation. No persistent-memory result is established. Current explicit team flag: No; retain the reporting caveat in Notes and qualify or omit affected numerical claims.

### Improving TransformerWorld Models for Data-Efficient RL

`dedieu2025improving` · Dedieu et al. (2025) · Proceedings of Machine Learning Research · corpus S389 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** The study improves how a Transformer represents images and predicts their changes after actions, then uses those predictions for practice. After one million Craftax-classic steps, the agent reaches 69.66% normalized reward and a 31.77% achievement score. It beats the cited human reward while trailing human achievement scores.

**Screening note.** Complete collected 25-page ICML 2025 paper and Appendices A–F read. All checks Yes; main C1, additional C2/C3/C4/C5. Action-conditioned transformer predicts visual tokens/reward/termination for Dyna PPO training after 200k-step warmup; not decision-time tree search. At 1M Craftax-classic interactions, M5 slow reward69.66±1.20%, score31.77±1.43%; best MFRL55.49±1.33%,16.77±1.11% (ten seeds, SEM). Fast and slow use500 versus4000 world-model updates; fast is used for ablations/rollout diagnostics. Human65.0 reward/50.5 score and several published comparators are prior Crafter results, not exact Craftax-classic matches; no overall statistically superhuman conclusion. C3 covers measured rollout consistency/drift, not indefinite persistence; 99% is the auxiliary symbol evaluator's accuracy. Grid-aligned patch size is oracle-provided, with poorer alternatives; all models retain map errors. Full-Craftax and four MinAtar results support broader grid-game applicability, with adapted training settings. Reporting/extraction caveat: full-Craftax buffer48k in prose versus128k in Table8, whose classic/full assignments conflict with AppendixA; clarify timing hardware because §4 says8H100 but §3.2 best-MFRL15min is1A100. Preserve raw reported times. Personal verification pending; tool entry not confirmed. Current explicit team flag: No; retain the reporting caveat in Notes and qualify or omit affected numerical claims.

### Mastering diverse control tasks through world models

`hafner2025mastering` · Hafner et al. (2025) · Nature · corpus S390 · screened by Nikhil · also useful for C2, C4, C5

**Summary.** DreamerV3: a single-configuration world-model agent (RSSM with robustness tricks such as symlog, free bits, return normalisation) that learns by imagining futures. Across 150+ tasks (Atari, ProcGen, DMLab, DMC, Crafter, BSuite, Minecraft) it beats specialised methods, is the first to collect diamonds in Minecraft from scratch without human data, and larger models give both higher scores and better data efficiency.

**Screening note.** Nature 2025, 19 pp. Foundational Dreamer reference.

### GLAM: Global-Local Variation Awareness in Mamba-based World Model

`he2025glam` · He et al. (2025) · Proceedings of the AAAI Conference on Artificial Intelligence · corpus S150 · screened by Nikhil

**Summary.** GLAM: Mamba-based world model with two parallel reasoning modules, GMamba (global variation patterns across the sequence) and LMamba (local variation between adjacent states, for reward, termination and image prediction), used for imagination-based policy training. On the 26-game Atari 100k benchmark it beats earlier world-model agents on human-normalised score.

**Screening note.** AAAI 2025, 9 pp (AAAI main track full paper). Atari 100k.

### AnimeGamer: Infinite Anime Life Simulation with Next Game State Prediction

`jcheng2025animegamer` · J. Cheng et al. (2025) · 2025 IEEE/CVF International Conference on Computer Vision (ICCV) · corpus I086 · screened by Tarun · also useful for C2, C3

**Summary.** The player types what an anime character should do next. AnimeGamer uses the earlier shots to generate a new clip and update the character’s state for the next turn. A turn takes 24 seconds. Human judges gave AnimeGamer 9.95 for following the player’s instructions, versus 7.37 for the best comparison on that measure.

**Screening note.** Anime life simulation with turn-based text control. A multimodal model uses earlier animation shots and the current instruction to predict the next shot representation and update character attributes. A video diffusion model renders the shot. Prior visual context carries events forward between turns. Inference takes 24 seconds per turn. The experiment measures turn-level instruction following and consistency.

### UNBOUNDED: A GENERATIVE INFINITE GAME OF CHARACTER LIFE SIMULATION

`li2025unbounded` · Li et al. (2025) · 13th International Conference on Learning Representations, ICLR 2025 · corpus S490 · screened by Nikhil · also useful for C2, C3, C4, C5

**Summary.** UNBOUNDED: a 'generative infinite game' of character life simulation where a distilled LLM generates game mechanics, narrative and state (hunger, energy, fun) from the player's natural-language input, and a diffusion model with a dynamic regional IP-Adapter draws the character consistently across new environments, refreshing about once per second. Evaluated with automatic consistency metrics and human evaluation against GPT-4o and other LLM game engines; comparable or better quality and better character and environment consistency.

**Screening note.** ICLR 2025, 27 pp. Interactive generative game; human evaluation.

### PoE-World: Compositional World Modeling with Products of Programmatic Experts

`piriyakulkij2025poe` · Piriyakulkij et al. (2025) · Advances in Neural Information Processing Systems · corpus S299 · screened by Nikhil · also useful for C2

**Summary.** PoE-World: world model represented as an exponentially weighted product of many small programmatic experts (Python rules) synthesised by an LLM from a few observed transitions, handling stochastic, non-grid dynamics. Embedded in a model-based planning agent, it learns Atari Pong and Montezuma's Revenge from a handful of demonstrations, plans to goals such as grabbing the key, and generalises to altered versions of the games where deep RL baselines (PPO, DreamerV3) and the earlier WorldCoder fall short.

**Screening note.** NeurIPS 2025, 30 pp. Atari (Pong, Montezuma's Revenge). Program-structured, action-conditioned world model.

### UniZero: Generalized and Efficient Planning with Scalable Latent World Models

`pu2025unizero` · Pu et al. (2025) · Transactions on Machine Learning Research · corpus S381 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** UniZero keeps the current observation separate from its history of earlier actions and observations, giving its planner a clearer basis for predicting what happens next. Across Atari games, the median human-normalized score rises from 0.13 to 0.22 compared with reproduced MuZero, while the mean falls.

**Screening note.** Multitask UniZero shares its encoder/backbone but uses separate dynamics and decision heads per game; a shared-head variant reportedly loses about 50% performance. Atari results depend on metric and budget: Table 10 is at 200K environment steps, while the eight-game comparison is described at 400K; do not label every result a standard 100K comparison. §4.1's four-million-frame statement conflicts with Appendix A.2's correct 100K decisions/400K frames at frame skip four. VisualMatch modifies the earlier task's rewards/exploration duration, so its published SAC-GPT reference is not a confirmed matched-configuration rerun. Longer context is not always better, and the model does not generally reconstruct observations. Reported training cost is about four hours for one Atari 100K run on an A100 80GB; this is not measured interactive FPS or an established universal speedup over MuZero.

### Training AI to Simulate Reality Through Self-Constructed Representations

`shahane2025training` · Shahane et al. (2025) · 2025 International Conference on Information, Implementation, and Innovation in Technology, I2ITCON 2025 · corpus S224 · screened by Nikhil · also useful for C4

**Summary.** VAE + GAN encoder-decoder with a GRU latent world model that predicts the next latent state from the current state and action, trained self-supervised. Reported on CARLA, DeepMind Control and a 2D maze: about 22% lower prediction MSE than a World Models baseline, SSIM 0.86 vs 0.79, 15% higher Inception Score and FID 24.1 vs 27.8.

**Screening note.** I2ITCON 2025 (IEEE conference), 7 pp. Team decision 2026-11-16: included. Use with caution in the synthesis: results are one table pooled across CARLA, DMC and a maze with no per-environment breakdown.

### DIFFUSION MODELS ARE REAL-TIME GAME ENGINES

`valevski2025diffusion` · Valevski et al. (2025) · 13th International Conference on Learning Representations, ICLR 2025 · corpus S147 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** GameNGen generates DOOM frames in response to player actions at 20 frames per second on one TPU. When shown pairs of three-second clips sampled after several minutes of generation, viewers identified the real game about half the time.

**Screening note.** The main model runs at 20 FPS on one TPU-v5; 50 FPS belongs to a separate distilled one-step variant, while training uses 128 TPU-v5e devices. PSNR 29.43/LPIPS 0.249 are teacher-forced next-frame results, not long-rollout state accuracy. The human 50% result concerns three-second excerpts after 5–10 minutes of generation. Only 64 frames (~3.2 seconds) of history are directly available; incorrect state heuristics, incomplete exploration and human/agent distribution shift remain limitations. Main evaluation is DOOM, with an additional Chrome Dino demonstration. New-game authoring and consumer-hardware deployment remain limited or untested.

### Dyn-O: Building Structured World Models with Object-Centric Representations

`wang2025dyn` · Wang et al. (2025) · Advances in Neural Information Processing Systems · corpus S239 · screened by Nikhil · also useful for C2, C3, C4

**Summary.** Dyn-O: object-centric world model that extracts slots from pixels and predicts next-step slots with a state-space model conditioned on the action, splitting each slot into static and dynamic parts. On Procgen games it beats DreamerV3 on rollout accuracy (PSNR, LPIPS, FVD) and allows fine-grained edits to imagined trajectories.

**Screening note.** NeurIPS 2025, 25 pp incl. appendix. Procgen (+CLEVR, ALE in appendix).

### Empowering Multimodal Large Language Model as A Small Rule-Abiding World Simulator

`wang2025empowering` · Wang et al. (2025) · IEEE International Conference on Intelligence and Security Informatics, ISI · corpus S454 · screened by Tarun · also useful for C2, C4

**Summary.** The model gets an image of a 2048 board and a written move, such as sliding the tiles left. It generates an image of the board after that move. Adding descriptions of what changed during training raised the rule-following score from 0.112 to 0.612. The generated images were also closer to the reference images. The image difference score, FID, fell from 516 to 92.

**Screening note.** A multimodal language model takes a puzzle-board image and a requested move in text and predicts the next board image. The resulting board can be checked against the rules of the game. In the 2048 experiment, integrated transition text increases the rule-following score from 0.112 to 0.612 and improves FID from 516 to 92 (Table I). The two metrics capture rule compliance and visual fidelity separately.

### Leveraging World Model Disentanglement in Value-Based Multi-Agent Reinforcement Learning

`wang2025leveraging` · Wang and Meger (2025) · Proceedings of the International Joint Conference on Neural Networks · corpus S162 · screened by Tarun · also useful for C2

**Summary.** The StarCraft world model separates changes caused by the agents’ actions, changes that happen on their own, and things that stay fixed. Agents use these predictions to practise working together. On the hardest battle maps in the study, the method averaged a 67% win rate versus 56% for the strongest comparison on those maps.

**Screening note.** VDFD separates action-driven, independent and static factors in a latent world model. The agents train cooperative value functions with imagined outcomes generated by those components. On the hardest StarCraft maps, mean win rate is 67% versus 56% for the strongest reported comparison in that group. Level-Based Foraging and multi-agent MuJoCo provide additional evaluations.

### RLVR-World: Training World Models with Reinforcement Learning

`wu2025rlvr` · Wu et al. (2025) · Advances in Neural Information Processing Systems · corpus S298 · screened by Tarun · also useful for C4, C2

**Summary.** In a text game, the model reads the current game state and a player action, then predicts what the game says changed. It gets training feedback when its answer matches the expected next state. The 7-billion-parameter model’s test accuracy rose from 51.76% to 65.53%. It got 40.33% right in the harder cases where the action actually changed the state.

**Screening note.** RLVR-World uses verifiable rewards calculated from decoded next-state predictions. On text games, the model receives the current symbolic state and action and predicts the resulting state. The paper also investigates other domains separately. The 7B model’s overall accuracy is 65.53% versus 51.76% with supervised fine-tuning. On actions that change the state, accuracy is 40.33%. Overall accuracy includes easier cases where the state remains the same.

### Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning

`yang2025efficient` · Yang et al. (2025) · EMNLP 2025 - 2025 Conference on Empirical Methods in Natural Language Processing, Findings of EMNLP 2025 · corpus S160 · screened by Tarun · also useful for C2

**Summary.** A language model looks up similar past examples before predicting the result of an action. In Game24, where players combine numbers to make 24, it predicts what the puzzle looks like after an arithmetic step. The 7-billion-parameter version got 85.3% of Game24 test cases right with one retrieved example, compared with 61.2% with none.

**Screening note.** The language model takes the current symbolic state and action and predicts the next state using retrieved transition examples. The examples provide context for a prediction. The evaluation does not measure persistence of changes in a continuing rollout. On Game24, the 7B model reached 85.3% test accuracy with one retrieved example versus 61.2% zero-shot. BlocksWorld and BabyAI supply additional symbolic environment tests.

### DyMoDreamer: World Modeling with Dynamic Modulation

`zhang2025dymodreamer` · Zhang et al. (2025) · Advances in Neural Information Processing Systems · corpus S328 · screened by Tarun · also useful for C3

**Summary.** DyMoDreamer compares consecutive frames to find what moved. It uses those changes to help predict the next game state after an action. On Atari 100k, its average score was 156.6 on a scale where 100 is the human reference. It also averaged 832 reward points on DeepMind Visual Control, which contains simulated movement and control tasks.

**Screening note.** DyMoDreamer highlights moving regions through frame differences and uses those cues to modulate a recurrent latent predictor. The next latent state depends on the agent’s action. The resulting rollouts train policies in the original environment. Reported outcomes are 156.6% mean human-normalized score on Atari 100k, 832 mean return on DeepMind Visual Control and a 9.5% Crafter improvement at 1M steps. The benchmarks use different metrics and budgets.

### WALL-E: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents

`zhou2025wall` · Zhou et al. (2025) · Advances in Neural Information Processing Systems · corpus S431 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** WALL-E learns rules about objects and actions from previous interactions and uses them to improve a language model’s predictions for planning. It reports a 15.3% achievement score in Mars and solves 98% of the 134 household tasks tested in ALFWorld.

**Screening note.** Include under the team ruling accepting LLM-inferred rule/program world models, even without gradient-based fine-tuning. Rules mainly model local transition feasibility and assume deterministic outcomes; Appendix G acknowledges limited temporal expressiveness and stochastic robustness. Some baseline results are taken from prior work, and DreamerV3 uses a much larger interaction budget. Mars averages exclude the Default world; use Table 1's reward and score labels because the abstract/conclusion describe some reward improvements as success-rate improvements. Scene-graph memory is not evidence of validated long-term persistence.

### Finite Automata Extraction: Low-data World Model Learning as Programs from Gameplay Video

`goel2026finite` · Goel et al. (2026) · Proceedings of the 21st International Conference on the Foundations of Digital Games · corpus A006 · screened by Nikhil · also useful for C4, C5

**Summary.** Finite Automata Extraction (FAE): learns a neuro-symbolic game world model as readable programs in a new DSL (Retro Coder) from a single gameplay video, with rules saying how each sprite reacts to the player-controlled entity and to other sprites (e.g. ghosts follow Pac-Man, pellets vanish when touched). On Pac-Man and River Raid it predicts frames far better than GameGAN at this tiny data budget (FID 0.23-0.28 vs about 10) and gives more general code (about 2 vs 73 conditions) than Game Engine Learning.

**Screening note.** FDG 2026 full paper, 10 pp. Team decision 2026-11-16: included; learned rules predict how the world reacts to the player-controlled entity, even though the player sprite itself is not modelled from inputs.

### Action-Conditioned Transformers for Decentralized Multi-Agent World Models

`kich2026action` · Kich et al. (2026) · Transactions on Machine Learning Research · corpus S095 · screened by Tarun · also useful for C2

**Summary.** In StarCraft, each agent controls units that need to coordinate in battle. MACT uses the agents’ planned actions and shared team information to predict how the battle state will change. Across 12 maps with matched training budgets, its average win rate was 67.4% versus 52.0% for the strongest comparison overall. Every method failed to win on the 6h_vs_8z map.

**Screening note.** A Transformer with Perceiver cross-agent context predicts future team latents in cooperative StarCraft micromanagement. The prediction objective receives each agent’s action sequence. The ablation isolates the effect of action conditioning. Across 12 maps at matched budgets, mean win rate was 67.4% versus 52.0% for the strongest aggregate baseline (Table 2). Every method scored zero on 6h_vs_8z. The results concern coordination and control in the game.

### Deriving a Data-Efficient, Generalist Agent Through World Models

`kim2026deriving` · Kim (2026) · IEEE Access · corpus S066 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** One model predicts what happens after an action and helps train a separate player for each game. Across 26 Atari games, the average human-normalized score is 1.15. In a separate 3D task, the agent places an average of 1.86 out of two boxes.

**Screening note.** Strongest Atari results share the world model but use game-specific actor–critics; a fully shared policy is weaker overall. Atari baselines use published scores rather than reruns, and reported training times are not hardware-normalized. Pushblock uses 100K episodes, not Atari's 100K interactions. Limitations include accumulated prediction errors, multi-GPU training, and evaluation restricted to Atari and one simulated 3D task.

### Towards Dynamic World Model Generation with Monocular Video

`kli2026dynamic` · K. Li et al. (2026) · ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) · corpus I195 · screened by Nikhil · also useful for C2, C4, C5

**Summary.** Lightweight pipeline that turns monocular video into an interactive world model: a depth- and mask-guided NeRF (with a new depth contrastive loss) reconstructs objects, controllable deformation fields let users move, rotate, scale and recolour any object in real time, and a physics engine adds physical interaction, giving editable environments for UAV and robot training. On Replica and Cube-Diorama it beats vMAP, RO-MAP and COLMAP on reconstruction accuracy and completeness, and builds worlds faster and lighter than game-engine pipelines (also shown on a new 10,000-image UAV-Recon aerial dataset).

**Screening note.** ICASSP 2026, 4 pp + references. Team ruling 2026-11-16: ICASSP main-track papers are full conference papers, so I1 passes. Passes I6 because the output is an interactive virtual environment for agent training, though the input data are real captures (Replica, UAV-Recon). Learned part is the NeRF scene model; dynamics come from a physics engine, and interaction is user editing of the generated scene (I4 'users modify a generated virtual environment').

### Twin World Model Assisted by Multifrequency-Enhanced Image Features

`li2026twin` · Li et al. (2026) · IEEE Transactions on Systems, Man, and Cybernetics: Systems · corpus S092 · screened by Nikhil

**Summary.** MF-TWM: twin world model that processes the original image and a Fourier/filter-bank multifrequency-enhanced view with shared weights, aligned by a Gaussian-weighted cross-view contrastive loss, on top of a hybrid Mamba2-Transformer dynamics backbone; the agent trains in imagination. On Atari 100k it gets the highest mean and median human-normalised score among compared world-model agents, slightly behind DreamerV3 on a few games such as Road Runner.

**Screening note.** IEEE Transactions on Systems, Man, and Cybernetics: Systems 2026, 14 pp. Atari 100k.

### Vehicle Dynamics Embedded World Models for Autonomous Driving

`li2026vehicle` · Li et al. (2026) · IEEE Transactions on Intelligent Transportation Systems · corpus S444 · screened by Nikhil · also useful for C2, C5

**Summary.** VDD (Vehicle Dynamics embedded Dreamer): a Dreamer world model that separates ego-vehicle dynamics from environment transition dynamics, plus two policy-robustness tricks (adjustment at deployment, augmentation in training). Tested in MetaDrive (with nuPlan scenarios) and CARLA; better driving performance and robustness to changed vehicle parameters than Dreamer-based baselines.

**Screening note.** IEEE T-ITS 2026, 14 pp. MetaDrive + CARLA simulators.

### Beyond Single-Speed Reasoning: Coordinating Fast and Slow Dynamics for Efficient World Modeling

`wang2026beyond` · Wang et al. (2026) · Proceedings of the AAAI Conference on Artificial Intelligence · corpus S405 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** The model pairs fast and slow predictions of what happens after an action. When those predictions disagree, the agent is encouraged to explore. It reports stronger returns across driving, simulated control, and Atari tests. In variable-weather CARLA, it scores 606 versus TWISTER’s 501.

**Screening note.** Complete collected nine-page AAAI 2026 paper. Five-seed averages; six selected Atari games, six DMC tasks and six CARLA weather settings, not a full 26-game Atari evaluation. Tables provide returns without per-cell uncertainty; higher point estimates do not establish significance. Atari values are raw returns. The slow update interval k is introduced but its numeric setting and complete training configuration are not supplied. Fast-only action selection coexists with slow-branch training and curiosity computation; no runtime, FPS, memory, parameter or compute comparison establishes total savings. Lower prior–posterior loss is indirect evidence of coherence, not a measured open-loop horizon or persistent-memory guarantee. Table 4's pooled CARLA/DMC score has unspecified aggregation and should remain separate from main-table results. The fast-fast comparison lacks parameter/compute counts. Weather-setting performance does not establish unseen-weather/map transfer.

### DWC-PO: Dynamic Weight Constraints for Model-Based Policy Optimization via Wasserstein Policy Improvement Bounds

`ywang2026dwc` · Y. Wang et al. (2026) · ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) · corpus I019 · screened by Nikhil · also useful for C2

**Summary.** DWC-PO: derives a Wasserstein policy-improvement lower bound that ties monotonic return gains to a combined model-bias plus model-shift error, and turns it into a dynamics-model training objective with adaptive weights (accuracy early, shift penalty when it threatens improvement) for MBPO-style learning. On MuJoCo Humanoid, Walker2d, Ant and HalfCheetah it beats USB-PO, CMLO and MBPO in sample efficiency and final return with smoother learning, and exceeds model-free SAC asymptotically on HalfCheetah.

**Screening note.** ICASSP 2026, 4 pp + references. Team ruling 2026-11-16: ICASSP main-track papers are full conference papers, so I1 passes. MuJoCo (Gym).

### NovaWM: An Action-Conditioned World Model for State Simulation in StarCraft II

`zhang2026novawm` · Zhang and Luo (2026) · Proceedings of 2026 3rd International Conference on Machine Learning, Natural Language Processing and Modeling, CMNM 2026 · corpus S449 · screened by Sameen · also useful for C2, C3, C4, C5

**Summary.** NovaWM predicts where units will be and how the StarCraft II state will change five seconds after an action. It improves enemy-position predictions over StarWM. In a small gameplay test, an agent using NovaWM wins five of 20 games versus two with a zero-shot model.

**Screening note.** Predicts partial structured observations at a fixed five-second horizon; it does not replace the SC2 engine. Historical Memory is a symbolic input tracker, hierarchy is prompt-level, and the learned predictor is LoRA-fine-tuned Qwen3-8B. Data cover Terran-vs.-Terran on Bel’Shir Vestige; each model is trained once with seed 42. Online results are preliminary: 5/20 wins versus 2/20 for zero-shot simulation, without established statistical significance or matched-seed replication. Queue F1 ties StarWM at 0.92. The stale-memory threshold is unspecified; no long-rollout persistence, inference-latency or total-cost benefit is measured.

## Also relevant to this category (74)

Studies with another main category that the screener also marked as useful here.

| Cite key | Year | Main | Summary |
|---|---|---|---|
| `haber2018play` | 2018 | C2 Interaction | An agent in a simulated room can move around and apply forces to objects. One model predicts what it will see after an action. A second estimates where those predictions are weakest and guides exploration. On a separate test of locating objects in images, the agent trained this way had an average error of 5.94 pixels. Training with random play from random starts gave an error of 15.04 pixels. |
| `huang2019bootstrap` | 2019 | C2 Interaction | TreeQN uses a learned model to predict what happens after each move. This version makes several predictions for the same move and treats disagreement as a sign that the agent should explore it. It predicted rewards more accurately in a box-pushing puzzle and scored higher than the original TreeQN on eight of the nine Atari games tested. |
| `pan2019policy` | 2019 | C2 Interaction | POME uses a learned next-state model to identify surprising outcomes and encourage a PPO agent to explore them. Its fixed exploration bonus beats published PPO scores in 33 of 49 Atari games. A bonus that decreases over time beats PPO in 32. |
| `andersen2020safe` | 2020 | C2 Interaction | The method predicts how actions change a warehouse or game and lets an agent practice in those simulations. Across warehouse, Atari, and strategy-game tests, it often reduces events marked by negative rewards. Longer predictions become less reliable, and two DeepLineWars settings fail to converge. |
| `aovalle2020bootstrapped` | 2020 | C2 Interaction | A model predicts what the Minipacman board will look like after a move, including the player, ghost and remaining food. The planner corrects predictions that break the game’s rules before trying the next move. At its best tested search depth, the version with multiple predictors and the rule check scored more than three times as high as the version with one predictor. |
| `luo2020pma` | 2020 | C2 Interaction | PMA-DRL: each parallel A3C worker learns a local action-conditioned dynamics model, and an ensemble of these models generates imagined rollouts that augment policy training. Tested on CartPole, Acrobot, LunarLander and Atari (e.g. Freeway, Frostbite); more sample-efficient than plain A3C and than gradient- or transition-syncing variants. |
| `rajeswaran2020game` | 2020 | C2 Interaction | Casts model-based RL as a two-player game between a policy player (maximise reward in the learned model) and a model player (fit the data the policy collects), and derives Stackelberg-style algorithms (Policy-As-Leader, Model-As-Leader). On simulated MuJoCo control tasks (7DOF Reacher, 24-DOF in-hand pen, ROBEL DClaw-Turn and DKitty-Orient) they reach state-of-the-art sample efficiency and match model-free asymptotic performance. |
| `chuang2021deductive` | 2021 | C2 Interaction | DeRL: a deduction reasoner learns an environment model that predicts future transitions from a semantic image encoding and the agent's action, then scores the imagined trajectory to guide a DDPG-style driving policy. Tested on the CARLA urban navigation benchmark; higher success rate and fewer traffic infractions than model-free RL baselines. |
| `li2021model` | 2021 | C2 Interaction | Learns an ensemble neural-network dynamics model used inside model predictive control, and uses the model-based controller to pre-train a model-free policy that is then fine-tuned with a 'soft' PPO update. On MuJoCo HalfCheetah it gets higher average reward than model-free and model-based baselines with good sample efficiency. |
| `foffano2022robust` | 2022 | C2 Interaction | REAL trains a player against difficult simulated outcomes by letting an adversary choose which of three learned models predicts each move. Across Frozen Lake, CartPole, and Pendulum, it reports the clearest gain over averaging the models on CartPole. |
| `hafner2022deep` | 2022 | C2 Interaction | Director splits decisions between a manager that sets goals and a worker that acts in a learned world model. It learns some Ant maze and Pin Pad tasks where flat agents fail, with about 20% more training compute time than DreamerV2. |
| `hma2022maxent` | 2022 | C2 Interaction | MaxEnt Dreamer encourages an agent to explore while it practices in a model that predicts the consequences of its actions. Across ten visual control tasks at 500,000 steps, it averages 876 points versus 711 for the reproduced Dreamer baseline. |
| `villaflor2022addressing` | 2022 | C2 Interaction | One model proposes actions for a simulated car. A second predicts several possible outcomes, such as the car ahead braking suddenly. The planner chooses a sequence of actions based on those outcomes. In the simplified braking test, it succeeded in 100% of trials versus 91.7% for the comparison search method. IQL, a different learning algorithm, performed better on the CARLA town-driving test. |
| `chung2023thinker` | 2023 | C2 Interaction | Thinker lets an agent try a move in a learned model, reset to its current position, and try another move before acting in the game. In Sokoban, the goal is to push boxes onto target squares. After 50 million frames of training, Thinker solved 94.5% of the puzzles. The same learning algorithm without the option to try moves in the model solved 56.7%. |
| `jwu2023uncertainty` | 2023 | C2 Interaction | UA-MBRL: an action-conditioned ensemble environment model with uncertainty estimates supplies virtual interactions to a SAC agent, and an adaptive truncation cuts imagined rollouts when model uncertainty gets too high. In CARLA (Town10) end-to-end lateral driving scenarios it learns faster than model-free SAC and both faster and better than earlier model-based RL. |
| `nottingham2023do` | 2023 | C2 Interaction | In Minecraft, crafting a stone pickaxe requires the right materials and tools in the right order. DECKARD asks a language model what steps lead to others, then checks and revises those links as it plays. It learned to craft the pickaxe in 2.6 million steps. The same agent without language-model guidance took 32 million steps. |
| `sasso2023posterior` | 2023 | C2 Interaction | PSDRL: scalable posterior sampling for deep RL that keeps uncertainty over a latent state-space world model (Bayesian last layer on the transition model) and plans continually with a value function on sampled models, giving deep exploration. On 55 Atari games (1M steps) it clearly beats earlier scalable posterior-sampling methods and is competitive with DreamerV2 in sample efficiency and wall-clock time. |
| `zhang2023dyna` | 2023 | C2 Interaction | Dyna-Validator predicts Atari frames and rewards, then filters out unreliable simulated experiences before an agent learns from them. In ten games, the paper reports the best scores over five runs. On MsPacman, it reaches 7,563.21 versus 896.30 for Dyna-DQN. |
| `barde2024model` | 2024 | C2 Interaction | MOMA-PPO learns from recorded interactions to predict what happens when several agents act together, then trains their individual policies in simulation. It matches or exceeds reported model-free averages on the tested cooperative tasks, including a normalized return of 1.42 versus 1.33 in one simulated Ant task. |
| `capone2024biologically` | 2024 | C2 Interaction | A spiking neural network predicts what happens after each action and lets a player practice through imagined experience. The agent learns simplified Pong faster than when it practices only in the game. It also improves at Boxing when the model uses compressed images. |
| `li2024mvp` | 2024 | C2 Interaction | In Overcooked, agents share a kitchen and have to finish a recipe together. The planner asks GPT-4o to predict the next kitchen state for a move, including where things are and what each agent is holding. In the salad task with the open-divider layout, the version that searched through possible moves finished in 16 steps. The version without search took 50. |
| `lin2024model` | 2024 | C2 Interaction | Dynalang: agent with a multimodal world model that predicts future text, image representations and reward, and learns to act from imagined rollouts, treating language (hints, game rules, descriptions, instructions) as a signal for predicting the future; it can also be pre-trained on text-only data. Tested on HomeGrid, Messenger, VLN-CE (Habitat home scans) and LangRoom; outperforms model-free language-conditioned agents and uses diverse language better. ICML version: Dynalang fits the hardest Messenger stage (S3), where EMMA, IMPALA and R2D2 do not reach non-trivial performance (2 seeds). On VLN-CE it completes more instructions than R2D2 (3 versus 2 seeds) but is not competitive with state-of-the-art navigation methods. Dynalang models have 148M to 281M parameters, against about 10M for the baselines, and were trained on A100 GPUs. Results are given in figures, without numbers in the text. |
| `liu2024grounded` | 2024 | C2 Interaction | LBI: language-guided world model (VQ-VAE image tokenizer + causal transformer dynamics, bidirectional transformer reward learned from expert demos) used as a simulator to train a MAPPO joint policy, whose rollout in the model is returned as an image-sequence 'answer' to a multi-agent task. On StarCraft II (SMAC) maps it beats imitation learning and offline RL baselines on win rate and return, and generalises to unseen tasks. |
| `mattes2024hieros` | 2024 | C2 Interaction | Hieros learns several levels of decision-making, with higher levels proposing goals and lower levels choosing actions inside learned dynamics. In the assessed version, it achieves a mean human-normalized score of 120% and a median of 56% across 25 Atari games at 100,000 actions each. |
| `menapace2024promptable` | 2024 | C2 Interaction | Promptable Game Models: a masked-diffusion animation model predicts future, past or interpolated game states from player poses, object positions and detailed text actions, and a NeRF-based synthesis model renders the scene from any viewpoint with controllable style. Tested on new annotated Minecraft and broadcast-tennis datasets; better rendering quality (FID, LPIPS, FVD) than earlier neural video game simulators, plus text-driven action reasoning such as 'make the opponent miss'. |
| `schmidt2024act` | 2024 | C2 Interaction | LAPO infers actions from gameplay recordings and learns to predict what those actions will do. In 16 Procgen games, it recovers expert-level performance on average within four million online interactions. With fewer than 256 labeled examples, its offline setup matches PPO trained from scratch for four million steps. |
| `abbood2025durable` | 2025 | C2 Interaction | DURABLE-RL learns several models of how actions change the environment and aims to use imagined practice when the predictions are reliable. The paper reports better results on Atari and MuJoCo, but conflicting tables and unclear cross-task averaging leave the size of the gains unresolved. |
| `ahmed2025synthesizing` | 2025 | C2 Interaction | TheoryCoder uses GPT-4o to write and revise Python models of how game actions change the world. It uses those models for planning in four game environments, completing each reported curriculum with seven or fewer model-writing calls versus 19 to 49 calls for direct planning. |
| `as2025actsafe` | 2025 | C2 Interaction | ACTSAFE predicts what a move will do and whether it might break a safety rule. The predictions help the agent explore tasks such as reaching a target or pressing a button in a simulator. In Safety Gym, it broke the rules less often than the comparison methods and earned slightly less reward than LAMBDA. It also improved performance on a task where the agent has to swing a pole upright and gets little feedback while exploring. |
| `cheng2025enhancing` | 2025 | C2 Interaction | World-model-assisted CEM-MARL: an RSSM world model that also infers opponents' mental states predicts and scores future trajectories, so an evolutionary population of single-agent policies is updated in imagination and exchanges guidance with the MARL policy. In 4v4 F-16 air-combat scenarios in Gym-JSBSim it learns about 40x faster than model-free MARL (MAPPO, MADDPG, HAPPO) and about 10x faster than the variant without evolution. |
| `chernyavskiy2025applying` | 2025 | C2 Interaction | Each player learns how its moves affect the game. The method also estimates what nearby players will do and feeds that information into the predictions. Predicting the other players helped in repeated games where players had to coordinate their choices. In a StarCraft battle where two units had to work together, agents learned the basic coordinated move with the regular environment model alone. |
| `guzel2025imagined` | 2025 | C2 Interaction | IMAC (Imagined Autocurricula): trains agents entirely inside a diffusion world model (DIAMOND-style EDM) learned from offline data, using Unsupervised Environment Design to build an automatic curriculum over imagined worlds and rollout lengths. On procedurally generated Procgen games it transfers better to held-out environments than offline RL and world-model baselines despite a narrower training dataset; compute time per stage is reported. |
| `lee2025counterfactual` | 2025 | C2 Interaction | A learned world model predicts what happens next if an agent takes an action it did not try in that situation. For example, it can estimate what happens after a lane change in simulated traffic. The agent trains on those predictions alongside its actual experience. In a highway simulation where the goal is to drive quickly and avoid crashes, the same driving algorithm’s end-of-training score rose from 13.5 to 51.5. The score adds up the rewards earned during a run. The extra examples made performance worse on a separate task where the agent had to swing a pendulum upright and balance it. |
| `li2025open` | 2025 | C2 Interaction | In the MineDojo Minecraft tasks, the model can predict what happens after one move or jump ahead to what the world might look like near a goal. This lets the agent plan toward a resource without simulating every step. Compared with DreamerV3, log gathering succeeded 80.63% of the time versus 53.33%. Sheep shearing succeeded 54.28% of the time versus 25.13%. |
| `mittal2025search` | 2025 | C2 Interaction | D-TSN (Differentiable Tree Search Network): learns to build best-first search trees from demonstration sequences alone, jointly training an encoder, value function and latent world model, with the tree-expansion policy optimised by REINFORCE with variance reduction. Tested on Game of 24 (known model), 2D grid navigation and Procgen games (learned latent model); beats supervised and model-based search baselines, most clearly when the world model is learned jointly. Limited to deterministic, discrete-action problems. |
| `pan2025video` | 2025 | C2 Interaction | VeoRL learns patterns from videos that do not show which actions were taken. It uses those patterns to guide what the world model predicts and what the game-playing agent learns from saved experience. In MineDojo’s Minecraft tasks, log-gathering success rose from 10% to 35% compared with DreamerV2. Water-gathering success rose from 36% to 83%. |
| `qiao2025modelling` | 2025 | C2 Interaction | The method learns from Argoverse driving records, then trains agents to respond to one another in a simulated traffic model. Tests across four held-out scenarios generally show smaller gaps from the target measure of strategic balance, with examples of competitive merging. |
| `savov2025exploration` | 2025 | C2 Interaction | AutoExplore uses the world model’s uncertainty to guide what gameplay it collects. On Adventure Island II, a model trained with those examples predicts the next frame more accurately than one trained with randomly collected gameplay. |
| `wang2025decentralized` | 2025 | C2 Interaction | MARO trains StarCraft agents on a shared world model, then lets each act using only its local observations. On the SMAC Corridor map, it reports an 86.8% win rate at 400,000 steps versus 71.0% for MARIE. One timing test also finds faster decisions than centralized MARO. |
| `xu2025enhanced` | 2025 | C2 Interaction | EIFB combines predicted outcomes with the current game state to help agents learn to cooperate. Across Predator-Prey and six StarCraft scenarios, gains vary. With QPLEX, median win rates rise from 25% to 92% on one map and fall from 41% to 5% on another. |
| `yang2025resim` | 2025 | C2 Interaction | ReSim takes a proposed driving path and generates the video a driver might see along it. A driving agent can respond to those frames. A second model estimates the reward the simulated drive would earn. In CARLA, the study paired expert driving routes with other sampled routes. ReSim’s reward model ranked the expert route higher in 60.0% of pairs, compared with 50.4% for Vista. |
| `he2026pre` | 2026 | C2 Interaction | Dynamic World Simulation adds action inputs to a video generator so it can predict what the next frames will show after a game move. In the platform game CoinRun, the authors use these predictions as extra training examples. With those examples, the same learning algorithm’s average reward per run increased from 8.52 to 8.93. |
| `liu2026perceiving` | 2026 | C2 Interaction | Defines the world model's 'knowledge boundary' via disagreement in an ensemble of lightweight predictors, and uses that uncertainty both as an intrinsic exploration reward toward learnable but unexplored regions and as a filter that drops unreliable imagined rollouts from policy learning. Beats leading model-based and model-free methods on CARLA, DeepMind Control, Atari 100k and Memory Maze. |
| `lmo2026dual` | 2026 | C2 Interaction | Dual Process Dreamer uses a model of Sokoban to decide when to trust a fast policy and when to search more carefully. On 250 generated puzzles, it matches search-only success at 92% and reduces the reported trimmed average decision time from 0.344 to 0.243 seconds. |
| `wang2026multi` | 2026 | C2 Interaction | MMSA: multi-agent model-based RL in which a VAE world model is augmented with state-action learned embeddings (SALE), used both for imagined rollouts and for the QMIX-style joint value network. Tested on SMAC/SMACv2, Multi-Agent MuJoCo and Level-Based Foraging; consistently beats model-free MARL and model-based MAMBA, MAG and MABL. |
| `xie2026generated` | 2026 | C2 Interaction | Generated Reality uses a video model to update a virtual scene in response to head and hand movements. In an 11-person VR study, participants complete tasks with 71.2% accuracy versus 3.0% for the baseline. The system generates 11 frames per second with 1.4 seconds of latency. |
| `zhao2026ma2mb` | 2026 | C2 Interaction | MA2MB: multi-agent model-based RL for pursuit-evasion in which pursuers share a mutual-advising world model, model evader uncertainty and train a multi-agent SAC on imagined adversarial rollouts. Tested on predator-prey, the OpenAI multi-agent particle environment and a grid pursuit-evasion game; higher capture rates and faster convergence than AORPO, MACI, MAMBA and model-free MARL baselines. |
| `cai2023world` | 2023 | C3 State and persistence | Two-branch action-conditioned video prediction world model with multi-timescale memory: an RNN encodes long-term history in latent space, while the most recent frames are warped by a self-supervised, action-conditioned optical-flow module to reconstruct the next frame directly (avoiding compounding error), then corrected with the long-term memory. On DeepMind Lab maze navigation it gives more realistic long-term predictions and much better prediction accuracy than state-of-the-art baselines, and its imagined frames drive an exploration strategy that improves a model-free controller. |
| `samsami2024mastering` | 2024 | C3 State and persistence | In Memory Maze, an agent has to find objects it saw earlier while moving through a 3D maze. Recall to Imagine gives its world model a way to keep information for longer and use it when predicting the effects of later moves. After 400 million steps, it beat the reported human reference on the 9×9, 11×11 and 13×13 mazes. |
| `cao2025mamba` | 2025 | C3 State and persistence | Mamba World Model (MWM): replaces the RNN or Transformer in a Dreamer-style world model with Mamba, giving long histories at O(1) inference cost, plus a new entropy term for sample efficiency. Beats DreamerV3, STORM and DRAMA on large MiniGrid Memory tasks and matches them on Atari 100k with a 19.7M-parameter model and shorter training time than other PyTorch MBRL methods. |
| `lee2025edeline` | 2025 | C3 State and persistence | EDELINE: diffusion world model that adds a Mamba state-space backbone to the diffusion predictor (replacing DIAMOND's fixed frame context), giving linear-time memory and unified reward and termination heads. Tested on Atari 100k (mean human-normalised score 1.87, superhuman on 13 games), memory-demanding Crafter and 3D ViZDoom; beats DIAMOND, DreamerV3 and other world-model baselines. |
| `po2025long` | 2025 | C3 State and persistence | Action-conditioned autoregressive video diffusion world model that uses block-wise state-space model scanning for long-term memory plus dense local attention for frame-to-frame coherence. On Memory Maze and Minecraft spatial retrieval and reasoning tasks it keeps memory over much longer horizons than attention and Diffusion Forcing baselines while keeping constant per-frame cost, fast enough for interactive use. |
| `wu2025video` | 2025 | C3 State and persistence | A video model builds a 3D map as the camera moves through a generated scene. It uses the map to draw the earlier view when the camera returns to the same position. The study compared the two images from that position. Their visual difference, measured by LPIPS, was 0.307 versus 0.588 for Wan2.1 Inpainting. Human judges also rated the generated scenes more consistent. |
| `xiao2025worldmem` | 2025 | C3 State and persistence | WORLDMEM: action-conditioned diffusion-transformer world model (Diffusion Forcing) with a memory bank of past frames plus their states (pose, timestamp) and state-aware memory attention, so it can reconstruct previously seen places after large viewpoint or time gaps and model changes over time such as placed objects. On Minecraft (MineDojo) and RealEstate10K it beats Diffusion Forcing and other baselines on long-range PSNR, LPIPS and consistency. |
| `xyao2025navmorph` | 2025 | C3 State and persistence | The agent has to follow written directions through a simulated building. NavMorph remembers what it has seen and predicts how its view will change after a move. In the test with panoramic views, adding NavMorph to the HNR navigation system raised the share of successful routes from 58% to 60%. The agent also stopped closer to the goal on average. |
| `chen2026recurrent` | 2026 | C3 State and persistence | RAD (Recurrent Autoregressive Diffusion): action-conditioned diffusion transformer that adds an LSTM block after attention in each DiT layer as a fixed-size global memory, with full attention on overlapping sliding windows and no train-inference gap. On Memory Maze and Minecraft long-video generation it keeps scenes more consistent beyond the attention window than sliding-window, TTT and Mamba variants (better PSNR, LPIPS and VBench), with FLOPs analysis of the cost. |
| `ikram2026world` | 2026 | C3 State and persistence | The method teaches DreamerV3 and STORM to spot unusual transitions in simulated practice and ignore them when updating value estimates. Across 26 Atari games, DreamerV3’s average human-normalized score rises from 112% to 121%. STORM shows a smaller gain, from 95% to 96%. |
| `xu2026ucm` | 2026 | C3 State and persistence | UCM: video-diffusion world model that unifies camera-trajectory control and long-term memory by warping time-aware positional encodings of retrieved memory frames, trained on 500K+ monocular videos with point-cloud rendering used to fake scene revisits. On RealEstate10K, Tanks and Temples and the Unreal-Engine Context-as-Memory set it gives better camera accuracy and long-term scene consistency than Context-as-Memory, VMem and VWM, and is faster per frame. |
| `robine2023smaller` | 2023 | C4 Evaluation: cost and benefit | A compact model learns how Atari games respond to actions and uses those predictions to train a player. Across 36 games, it performs comparably to the selected SimPLe baseline while using 10.3 million parameters versus 74 million. |
| `cohen2024improving` | 2024 | C4 Evaluation: cost and benefit | REM represents the next Atari image as a set of codes. It uses the action and recent images to predict all the codes for the next image together. The simulated sequences used to train the agent ran 15.4 times as fast as with IRIS, which predicts one code at a time. The trained agent beat the human reference on 12 of 26 Atari 100k games. |
| `kuo2024empirical` | 2024 | C4 Evaluation: cost and benefit | The study varies how much search a MuZero player performs during training for Einstein Würfelt Nicht. In the stochastic game, the player trained with six simulations wins 55% against one trained with 50, when both use 50 simulations at test time. The advantage disappears in deterministic variants. |
| `blakowski2025neuromorphic` | 2025 | C4 Evaluation: cost and benefit | A spiking neural network predicts the results of actions so an agent can practice simplified Pong on a neuromorphic chip. Across ten runs per condition, the average final return rises from −0.2380 to 0.3580, and step time increases from 18.4 to 36.8 milliseconds. |
| `pearce2025scaling` | 2025 | C4 Evaluation: cost and benefit | Scaling-law study of pre-training for world modelling (VQGAN-tokenised transformer predicting next-frame tokens from past frames and discretised actions) and behaviour cloning, mainly on human gameplay of the 4v4 game Bleeding Edge, with a robotics (RT-1) check. Finds LLM-like power laws between loss, model size, data and compute, but the coefficients depend strongly on the tokenizer, task and architecture, which changes the optimal model and data sizes. |
| `robine2025simple` | 2025 | C4 Evaluation: cost and benefit | SGF uses recent Atari images and actions to predict the next game state in a compact form. The agent trains on those predictions without the model having to draw the screen. On Atari 100k, its average score was 88.4 on a scale where 100 is the human reference. Training took 1.5 hours on one NVIDIA A100 GPU. |
| `wang2025drama` | 2025 | C4 Evaluation: cost and benefit | DRAMA turns Atari images into a compact game state. It uses a sequence model called Mamba-2 to predict how that state changes after each action. The agent trains on those predicted situations. The world model has 7 million trainable parameters. On Atari 100k, it scored 105 on average on a scale where 100 is the human reference. Sampling training experiences uniformly gave a score of 80. |
| `kim2026probing` | 2026 | C4 Evaluation: cost and benefit | Scaling study of a minimalist transformer world model on Atari 100k trained on fixed offline expert datasets. Single-game models fall into distinct scaling regimes (some get better when overparameterised, others lose fidelity), while one model trained jointly on all 26 games scales monotonically everywhere; policies trained purely inside the model reach a median expert-random-normalised score of 0.770. |
| `andersen2019model` | 2019 | C5 Synthesis: domain and challenges | DVAE-2: component-based Dreaming VAE that encodes states, learns their time dynamics conditioned on actions and generates artificial experience for model-based RL, motivated by safety-critical logistics. Introduces the Deep Warehouse simulator and tests on Deep Warehouse, Deep RTS, Deep Line Wars and CartPole; better sample efficiency than DQN and PPO (preliminary results, 12 trials). |
| `adockhorn2020forward` | 2020 | C5 Synthesis: domain and challenges | A planner predicts the outcomes of several moves using a learned model. It picks the first move, observes what happens, then plans again. After 100,000 steps, its average score on CartPole, where a cart moves to balance a pole, was 376 versus 325 for DQN. It scored below DQN on Lunar Lander, where the agent must guide a spacecraft to a landing. |
| `andersen2024safe` | 2024 | C5 Synthesis: domain and challenges | S-ORACLE: safety-aware model-based RL that learns a VAE + stochastic recurrent state-space world model of observations, rewards, actions and safety costs, and trains a risk-aware policy in it. Tested on real-time strategy games (Deep RTS, ELF MiniRTS, MicroRTS, StarCraft II) and Deep Warehouse; better safety, lower compute cost and CO2 footprint than state-of-the-art baselines at similar performance. |
| `sheng2024traffic` | 2024 | C5 Synthesis: domain and challenges | Knowledge-informed model-based residual RL for connected automated vehicles: the virtual environment model combines the intelligent driver model (IDM) for basic car-following dynamics with a neural network that learns the residual dynamics, and the policy learns a residual on top of a classical controller. In SUMO/Flow mixed-traffic scenarios it dissipates stop-and-go waves better and learns faster than model-free RL, pure model-based RL and classical controllers. |
| `cardenas2025object` | 2025 | C5 Synthesis: domain and challenges | DreamerV2-OB: adds an object-location channel and a dual reconstruction loss so DreamerV2's latent world model explicitly learns where key objects are, studied in Atari MsPacman. With 10M frames it scores about 50% above the DreamerV2 baseline (around 3,000 points, much better per-frame efficiency than the 200M-frame original), and the object type supplied shapes behaviour: collectibles give aggressive play, own position gives cautious play, unlabelled ghosts hurt. Training-time costs are reported. |
| `ramasubramanian2025improving` | 2025 | C5 Synthesis: domain and challenges | The study changes how the world model trains so small changes to the model have less effect on its errors. The agent still uses the same planner. Across 20 Atari games, it raised TWISTER’s average human-normalized score by 27.6%. At the same batch size, training took about 1.7 times as long. |
| `alyahya2026arrow` | 2026 | C5 Synthesis: domain and challenges | ARROW: model-based continual RL that extends DreamerV3 with a memory-efficient replay design (a short-term FIFO buffer plus a long-term distribution-matching buffer) so the world model keeps earlier tasks while learning new ones. On task sequences without shared structure (Atari) and with shared structure (Procgen CoinRun variants) it forgets much less than model-free and model-based baselines with same-size buffers while keeping forward transfer. |
| `rodionov2026executable` | 2026 | C5 Synthesis: domain and challenges | A coding agent builds Python models of how games respond to actions, checks their predictions against observed outcomes, and uses them to plan moves. On 25 public ARC-AGI-3 games, GPT-5.5 with high reasoning solves 15 games versus eight for GPT-5.4 with the same setting. |

<!-- END GENERATED -->
