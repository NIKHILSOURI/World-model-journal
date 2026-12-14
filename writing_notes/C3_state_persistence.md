# C3 State and persistence: State and persistence taxonomy

Feeds RQ2 (state, persistence, consistency). Scope: How world state is stored and updated, whether the world remembers earlier actions, and whether objects, events and changes persist over time.

## Synthesis notes

These notes are a first draft for the State and persistence section (RQ2). Numbers come from the screening summaries and notes; check each against the PDF before quoting. Only 13 studies have C3 as their main category, but 60 of the 155 carry it as main or also, so this section should draw on the "Also relevant" table below as much as on the main studies.

### How state is stored

The included studies keep world state in five ways.

A recurrent latent state is the default in the Dreamer family and in most agent-facing models \cite{hafner2021mastering,hafner2025mastering}. It carries information forward implicitly, and its horizon is rarely measured.

Long-context sequence models replace the recurrent core to keep more history at lower cost. Recall to Imagine combines latent dynamics with a state-space model and beat the human reference on the 9×9, 11×11 and 13×13 Memory Maze tasks after 400M steps \cite{samsami2024mastering}. The Mamba World Model and EDELINE use Mamba, the latter inside a diffusion world model, with EDELINE reporting a mean Atari 100k HNS of 1.87 \cite{cao2025mamba,lee2025edeline}. For video world models, block-wise state-space scanning \cite{po2025long} and an LSTM global memory inside each diffusion-transformer layer \cite{chen2026recurrent} keep scenes consistent beyond the attention window.

Explicit memory banks and maps store past frames or geometry and retrieve them when needed. WORLDMEM stores frames with their pose and time and attends to them by state, which lets it redraw places after large viewpoint or time gaps and keep placed objects \cite{xiao2025worldmem}. A video world model with a fused 3D point cloud redrew earlier views on revisit with LPIPS 0.307 against 0.588 for Wan2.1 inpainting \cite{wu2025video}. UCM warps time-aware positional encodings of retrieved frames \cite{xu2026ucm}. Earlier, GameGAN kept a spatial memory map \cite{swkim2020simulate}, and a ViZDoom planner kept a 3D spatial map built by differentiable rendering \cite{kayalbay2022tracking}.

Symbolic state is explicit and inspectable. Text-game models track knowledge graphs \cite{ammanabrolu2021knowledge,kim2022plm}, UNBOUNDED tracks character needs such as hunger and energy \cite{li2025unbounded}, AnimeGamer updates character attributes each turn \cite{jcheng2025animegamer}, and NovaWM keeps a symbolic history of StarCraft II units \cite{zhang2026novawm}.

Event memory for delayed effects stores only the past events whose effects come later. In VizDoom this beat recurrent and frame-stacking baselines and caught 87% of rare rewards \cite{liang2021inferring}. A multi-timescale model pairs a recurrent long-term memory with optical-flow warping of recent frames in DeepMind Lab \cite{cai2023world}.

### How long the world is remembered

Reported horizons vary by orders of magnitude, and they measure different things. GameNGen conditions on 64 frames (about 3.2 s) \cite{valevski2025diffusion}. DIAMOND uses four frames of history; its 1,000-step drift tests measure pixel stability, not memory of the world \cite{alonso2024diffusion}. The Matrix generated about an hour of 720p video, but the screening note warns that duration and consistency on revisits are separate properties \cite{feng2025matrix}. Recall to Imagine's BSuite results indicate retention over about 100 steps \cite{samsami2024mastering}. Training horizons such as STORM's 16-step imagination or IRIS's 20-step context are not memory horizons, and the screening notes keep them apart \cite{zhang2023storm,micheli2023transformers}.

### How persistence is measured

Four kinds of test appear.

- Revisit tests return the camera to an earlier pose and compare views \cite{wu2025video,xu2026ucm}. The World Stability test applies camera actions and then their inverses; on CS:GO the best setup lowered closed-loop LPIPS from 0.879 to 0.732 \cite{kwon2026stable}. That test needs actions with a meaningful inverse, so it cannot test irreversible changes.
- Long-range reconstruction scores (PSNR, LPIPS) beyond the context window \cite{xiao2025worldmem,chen2026recurrent,po2025long}.
- Memory benchmarks for agents: Memory Maze, MiniGrid Memory, BSuite and POPGym \cite{samsami2024mastering,cao2025mamba}.
- Rollout consistency and anomaly checks: map errors in Craftax rollouts \cite{dedieu2025improving} and detection of unusual imagined transitions \cite{ikram2026world}.

### What persists and what does not

Persistence of changes the player makes is rarely tested. WORLDMEM is the only included study whose summary reports keeping objects that were placed in the world \cite{xiao2025worldmem}. Most memory tests are about static scenes or about information the agent must recall. For nine studies, the screening notes say outright that the paper does not establish persistent-world memory, even though qualitative rollouts look coherent \cite{robine2023transformer,micheli2023transformers,burchi2025transformer,zhang2024decentralized,zhou2025wall,savov2025exploration,barde2024model,wmenapace2022playable,schmidt2024act}.

### Problems the studies report

The studies report compounding error over long rollouts \cite{robine2023smaller,andersen2020safe}, disappearing or duplicated objects and wrong counters \cite{robine2023smaller}, forgetting earlier tasks in continual learning \cite{alyahya2026arrow,schiewer2022modular}, and stale symbolic memory with no stated threshold \cite{zhang2026novawm}.

### Tables and figures to prepare

- State and persistence taxonomy table: state type (recurrent latent, long-context sequence model, memory bank or map, symbolic, event memory), horizon reported, persistence test used, example citations.
- A short table of persistence measurements (revisit LPIPS, long-range PSNR, Memory Maze), with the protocol named in each row.

<!-- BEGIN GENERATED: rebuilt by build_notes.py, edit above this line -->

## Taxonomy table: main studies (13)

Model family, prediction space and domain are hand-assigned in `study_tags.csv`; check them before quoting counts.

| Cite key | Year | Model family | Predicts | Environments | Also useful for |
|---|---|---|---|---|---|
| `liang2021inferring` | 2021 | Other latent dynamics | Structured state (vector, grid, graph, text) | VizDoom | C2 |
| `cai2023world` | 2023 | CNN, VAE or GAN predictor | Pixels or video | DeepMind Lab mazes | C1, C2 |
| `samsami2024mastering` | 2024 | State-space sequence model (S4, S5, Mamba) | Latent state | Memory Maze, BSuite, POPGym | C1, C4 |
| `cao2025mamba` | 2025 | State-space sequence model (S4, S5, Mamba) | Latent state | MiniGrid Memory, Atari 100k | C1, C4 |
| `feng2025matrix` | 2025 | Diffusion | Pixels or video | Forza Horizon 5, Cyberpunk 2077 | C2, C4 |
| `lee2025edeline` | 2025 | Diffusion | Pixels or video | Atari 100k, Crafter, ViZDoom | C1, C4 |
| `po2025long` | 2025 | Diffusion | Pixels or video | Memory Maze, Minecraft | C1, C4 |
| `wu2025video` | 2025 | Diffusion | Pixels or video | MiraData walkthroughs incl. game-style clips | C1, C2 |
| `xiao2025worldmem` | 2025 | Diffusion | Pixels or video | Minecraft, RealEstate10K | C1, C2, C4 |
| `xyao2025navmorph` | 2025 | Other latent dynamics | Latent state | Habitat VLN-CE | C2, C1 |
| `chen2026recurrent` | 2026 | Diffusion | Pixels or video | Memory Maze, Minecraft | C1, C4 |
| `ikram2026world` | 2026 | Recurrent latent (RSSM, Dreamer family) | Latent state | Atari 100k | C1, C2, C4, C5 |
| `xu2026ucm` | 2026 | Diffusion | Pixels or video | RealEstate10K, Tanks and Temples, Unreal Engine set | C1, C2, C4 |

**Main studies by model family:** Diffusion 7; Other latent dynamics 2; State-space sequence model (S4, S5, Mamba) 2; CNN, VAE or GAN predictor 1; Recurrent latent (RSSM, Dreamer family) 1.

**Main studies by primary domain:** 3D navigation (ViZDoom, DMLab, Memory Maze, Habitat) 6; Atari 2; Real video with game or synthetic data, VR 2; Board, puzzle and grid games 1; Commercial 3D games 1; Open-world games (Crafter, Minecraft) 1.

## Study notes: main studies (13)

Summary and screening note as recorded at full-text screening. Numbers come from the papers via the screener; check the PDF before quoting.

### Inferring Time-delayed Causal Relations in POMDPs from the Principle of Independence of Cause and Mechanism

`liang2021inferring` · Liang and Boularias (2021) · IJCAI International Joint Conference on Artificial Intelligence · corpus S356 · screened by Tarun · also useful for C2

**Summary.** The model learns which past events it needs to remember to predict the delayed effects of actions. A planner uses those predictions to choose a move in VizDoom, a first-person game simulator. It earned higher episode scores than models that relied on recent observations or recurrent memory. For rare rewards, it caught 87% of the events and was correct 86% of the times it predicted one.

**Screening note.** VizDoom supplies an in-scope test independent of the robot tasks. The learned transition model extends the partially observed state with memory variables for earlier events whose effects are delayed. The resulting action-conditioned predictor supports tree search. The planner exceeded recurrent and history-stacking baselines on episode scores. The memory mechanism is evaluated on delayed effects rather than on visual reconstruction.

### Learning a World Model With Multitimescale Memory Augmentation

`cai2023world` · Cai et al. (2023) · IEEE Transactions on Neural Networks and Learning Systems · corpus S466 · screened by Nikhil · also useful for C1, C2

**Summary.** Two-branch action-conditioned video prediction world model with multi-timescale memory: an RNN encodes long-term history in latent space, while the most recent frames are warped by a self-supervised, action-conditioned optical-flow module to reconstruct the next frame directly (avoiding compounding error), then corrected with the long-term memory. On DeepMind Lab maze navigation it gives more realistic long-term predictions and much better prediction accuracy than state-of-the-art baselines, and its imagined frames drive an exploration strategy that improves a model-free controller.

**Screening note.** IEEE TNNLS 2023, 10 pp. DeepMind Lab mazes.

### MASTERING MEMORY TASKS WITH WORLD MODELS

`samsami2024mastering` · Samsami et al. (2024) · 12th International Conference on Learning Representations, ICLR 2024 · corpus S158 · screened by Tarun · also useful for C1, C4

**Summary.** In Memory Maze, an agent has to find objects it saw earlier while moving through a 3D maze. Recall to Imagine gives its world model a way to keep information for longer and use it when predicting the effects of later moves. After 400 million steps, it beat the reported human reference on the 9×9, 11×11 and 13×13 mazes.

**Screening note.** Recall to Imagine combines action-conditioned latent dynamics with a state-space sequence model, so the policy can use information observed long before its current action. Tests include BSuite, POPGym and a 3D Memory Maze. After 400M environment steps, performance exceeded the human reference on the 9×9, 11×11 and 13×13 Memory Maze variants (Figure 5). Results on the 15×15 maze exceeded the learned baselines. BSuite results indicate retention over approximately 100 steps.

### Mamba World Model for RL: Enhancing Long-term Memory in Model-based Reinforcement Learning

`cao2025mamba` · Cao et al. (2025) · Proceedings - 2025 24th International Conference on Machine Learning and Applications, ICMLA 2025 · corpus S071 · screened by Nikhil · also useful for C1, C4

**Summary.** Mamba World Model (MWM): replaces the RNN or Transformer in a Dreamer-style world model with Mamba, giving long histories at O(1) inference cost, plus a new entropy term for sample efficiency. Beats DreamerV3, STORM and DRAMA on large MiniGrid Memory tasks and matches them on Atari 100k with a 19.7M-parameter model and shorter training time than other PyTorch MBRL methods.

**Screening note.** ICMLA 2025 (IEEE), 8 pp. MiniGrid Memory + Atari 100k. Memory is the lead claim.

### The Matrix: Infinite-Horizon World Generation with Real-Time Moving Control

`feng2025matrix` · Feng et al. (2025) · Advances in Neural Information Processing Systems · corpus S230 · screened by Tarun · also useful for C2, C4

**Summary.** The Matrix generates video as a player steers through a scene. The authors showed runs lasting about an hour at 720p, with settings learned from games including Forza Horizon 5 and Cyberpunk 2077. The fastest version reached 16 frames per second on eight A100 GPUs. In the Forza Horizon 5 test, the speedup reduced the visual quality of the generated video.

**Screening note.** The Matrix generates video with a sliding window and movement conditioning while a player steers through the scene. It demonstrates hour-scale 720p generation in settings learned from games including Forza Horizon 5 and Cyberpunk 2077. Duration and consistency on revisits are separate properties. The 2.7B model reached 16 FPS on eight A100s. On the Horizon 5 ablation, acceleration raises frame rate and worsens FVD. The performance claim depends on the reported hardware and quality trade-off.

### EDELINE: Enhancing Memory in Diffusion-based World Models via Linear-Time Sequence Modeling

`lee2025edeline` · Lee et al. (2025) · Advances in Neural Information Processing Systems · corpus S261 · screened by Nikhil · also useful for C1, C4

**Summary.** EDELINE: diffusion world model that adds a Mamba state-space backbone to the diffusion predictor (replacing DIAMOND's fixed frame context), giving linear-time memory and unified reward and termination heads. Tested on Atari 100k (mean human-normalised score 1.87, superhuman on 13 games), memory-demanding Crafter and 3D ViZDoom; beats DIAMOND, DreamerV3 and other world-model baselines.

**Screening note.** NeurIPS 2025, 40 pp incl. appendix. Atari 100k, Crafter, ViZDoom. Memory is the lead claim.

### Long-Context State-Space Video World Models

`po2025long` · Po et al. (2025) · Proceedings of the IEEE International Conference on Computer Vision · corpus S358 · screened by Nikhil · also useful for C1, C4

**Summary.** Action-conditioned autoregressive video diffusion world model that uses block-wise state-space model scanning for long-term memory plus dense local attention for frame-to-frame coherence. On Memory Maze and Minecraft spatial retrieval and reasoning tasks it keeps memory over much longer horizons than attention and Diffusion Forcing baselines while keeping constant per-frame cost, fast enough for interactive use.

**Screening note.** ICCV 2025, 12 pp. Memory Maze + Minecraft. Memory/consistency is the lead claim.

### Video World Models with Long-term Spatial Memory

`wu2025video` · Wu et al. (2025) · Advances in Neural Information Processing Systems · corpus S005 · screened by Tarun · also useful for C1, C2

**Summary.** A video model builds a 3D map as the camera moves through a generated scene. It uses the map to draw the earlier view when the camera returns to the same position. The study compared the two images from that position. Their visual difference, measured by LPIPS, was 0.307 versus 0.588 for Wan2.1 Inpainting. Human judges also rated the generated scenes more consistent.

**Screening note.** Team ruling, 14 December 2026: include confirmed. Mostly real video plus game-style clips, with camera navigation as the action (ruling 7). A video diffusion model uses camera trajectories and action instructions. It maintains a fused 3D point cloud plus episodic and working memory as new frames are generated. Forward and reversed camera paths test whether the same pose still shows the same scene. Revisit LPIPS was 0.307 versus 0.588 for Wan2.1 Inpainting, and 20 participants ranked outputs. The evaluation measures revisits in generated walkthroughs, including game-style cases, initialized from real MiraData clips.

### WORLDMEM: Long-term Consistent World Simulation with Memory

`xiao2025worldmem` · Xiao et al. (2025) · Advances in Neural Information Processing Systems · corpus S400 · screened by Nikhil · also useful for C1, C2, C4

**Summary.** WORLDMEM: action-conditioned diffusion-transformer world model (Diffusion Forcing) with a memory bank of past frames plus their states (pose, timestamp) and state-aware memory attention, so it can reconstruct previously seen places after large viewpoint or time gaps and model changes over time such as placed objects. On Minecraft (MineDojo) and RealEstate10K it beats Diffusion Forcing and other baselines on long-range PSNR, LPIPS and consistency.

**Screening note.** NeurIPS 2025, 21 pp. Minecraft (game) + RealEstate10K (real video); domain passes on Minecraft.

### NavMorph: A Self-Evolving World Model for Vision-and-Language Navigation in Continuous Environments

`xyao2025navmorph` · X. Yao et al. (2025) · 2025 IEEE/CVF International Conference on Computer Vision (ICCV) · corpus I196 · screened by Tarun · also useful for C2, C1

**Summary.** The agent has to follow written directions through a simulated building. NavMorph remembers what it has seen and predicts how its view will change after a move. In the test with panoramic views, adding NavMorph to the HNR navigation system raised the share of successful routes from 58% to 60%. The agent also stopped closer to the goal on average.

**Screening note.** NavMorph predicts a successor visual embedding for a candidate navigation action in Habitat. Contextual memory updates as the agent follows language instructions and observes the scene. On the panoramic R2R-CE test, NavMorph with HNR raised navigation success from 58% to 60% and reduced distance from the goal. The prediction is latent. The benchmark measures navigation outcomes.

### Recurrent Autoregressive Diffusion: Global Memory Meets Local Attention

`chen2026recurrent` · Chen et al. (2026) · Lecture Notes in Computer Science · corpus S171 · screened by Nikhil · also useful for C1, C4

**Summary.** RAD (Recurrent Autoregressive Diffusion): action-conditioned diffusion transformer that adds an LSTM block after attention in each DiT layer as a fixed-size global memory, with full attention on overlapping sliding windows and no train-inference gap. On Memory Maze and Minecraft long-video generation it keeps scenes more consistent beyond the attention window than sliding-window, TTT and Mamba variants (better PSNR, LPIPS and VBench), with FLOPs analysis of the cost.

**Screening note.** ECCV 2026 (LNCS vol. 17029), 20 pp. Found inside the proceedings PDF 978-3-032-37627-5.pdf, pp. 514-533. Action conditioning via adaLN confirmed.

### World Model Anomaly Detection with a Latent Linear Prior

`ikram2026world` · Ikram et al. (2026) · Transactions on Machine Learning Research · corpus S252 · screened by Sameen · also useful for C1, C2, C4, C5

**Summary.** The method teaches DreamerV3 and STORM to spot unusual transitions in simulated practice and ignore them when updating value estimates. Across 26 Atari games, DreamerV3’s average human-normalized score rises from 112% to 121%. STORM shows a smaller gain, from 95% to 96%.

**Screening note.** Table 1's 112% to 121% is a nine-percentage-point gain, not a 9% relative improvement. Skipping about 11% of critic updates is not evidence of an 11% total-runtime saving. LP may reject rare valid transitions or sharp discontinuities; its explanation for STORM's low rejection rate is not directly validated. Appendix E's threshold and mechanism tests use a single seed despite Appendix H's broad five-seed wording. Heavy-tailed residuals mean the nominal Gaussian threshold does not establish an exact 5% false-positive rate. Pixel reconstructions alone do not reliably establish latent-state correctness (Appendix I).

### UCM: Unified Modeling of Camera Control and Memory with Time-aware Positional Encoding Warping for World Models

`xu2026ucm` · Xu et al. (2026) · Proceedings - SIGGRAPH 2026 Conference Papers · corpus S131 · screened by Nikhil · also useful for C1, C2, C4

**Summary.** UCM: video-diffusion world model that unifies camera-trajectory control and long-term memory by warping time-aware positional encodings of retrieved memory frames, trained on 500K+ monocular videos with point-cloud rendering used to fake scene revisits. On RealEstate10K, Tanks and Temples and the Unreal-Engine Context-as-Memory set it gives better camera accuracy and long-term scene consistency than Context-as-Memory, VMem and VWM, and is faster per frame.

**Screening note.** SIGGRAPH 2026 conference paper, 12 pp. Team decision 2026-11-16: included; real-world video plus a synthetic Unreal-Engine set, with user camera navigation as the action.

## Also relevant to this category (47)

Studies with another main category that the screener also marked as useful here.

| Cite key | Year | Main | Summary |
|---|---|---|---|
| `kaiser2020model` | 2020 | C1 Generation | SimPLe: stochastic video-prediction world model (with a new discrete-latent architecture) conditioned on the agent's action, used to train a PPO policy entirely inside the learned simulator. Tested on 26 Atari games at 100k interactions (about 2 hours of play); beats Rainbow and PPO at that budget on most games, by over 10x on some. |
| `swkim2020simulate` | 2020 | C1 Generation | GameGAN draws the next game frame after a key press. It stores a map of places the player has visited so the model can draw them again when the player returns. An agent trained to dodge threats in the generated version of VizDoom scored an average of 765 on the original game. The paper used 750 as the score needed to solve that task. |
| `ammanabrolu2021knowledge` | 2021 | C1 Generation | Worldformer: transformer world model for text-based games that, given the current knowledge graph and the player's text action, predicts the change to the world as a knowledge graph and generates the set of valid next actions. Tested zero-shot on unseen Jericho games (JerichoWorld); clearly better graph and action prediction (EM and F1) than earlier textual world models. |
| `scholz2021improving` | 2021 | C1 Generation | The method adds two training objectives to MuZero so its learned state better reflects what the agent observes and how that changes. Together, they raise mean return from 281.42 to 410.59 on CartPole and from −34.86 to 100.46 on LunarLander. |
| `jain2022robust` | 2022 | C1 Generation | The models learn which parts of an environment’s internal representation to update after an action and carry the rest forward. In BringBackShapes without distractors, the share of visited objects left unscored falls from 14.67% with DreamerV2 to 1.38% with VSG. |
| `kim2022plm` | 2022 | C1 Generation | Uses pre-trained language models (T5-style) as the whole world model for text-based games, reformulating generation as constrained decoding that splits actions into verb templates and objects, to predict both the next valid actions and the knowledge-graph change caused by an action. On JerichoWorld (2.0) it beats Worldformer on valid-action and graph-change prediction and better reflects commonsense than a plain PLM. |
| `schiewer2022modular` | 2022 | C1 Generation | The method learns separate models of how actions change each task. Across three gridworld and two ViZDoom tasks, it reduces confusion between tasks and beats a same-size shared model on two gridworld tasks and both ViZDoom tasks. |
| `wmenapace2022playable` | 2022 | C1 Generation | Playable Environments learns how objects move in response to user actions and renders the result from a controllable camera. In its tennis benchmark, it reaches 95.7% accuracy in matching actions to motion versus 73.5% for the best corresponding CADDY result. It also tests Minecraft viewpoints. |
| `robine2023transformer` | 2023 | C1 Generation | A Transformer learns to predict future Atari states, rewards, and when episodes end. An agent trains on those simulated outcomes. Across 26 games at 100,000 interactions each, it reaches a mean human-normalized score of 0.956 and a median of 0.505. |
| `wu2023models` | 2023 | C1 Generation | MAG (Models as Agents): in multi-agent model-based RL, each agent-wise local dynamics model is trained as if it were an agent making multi-step decisions, with current policies treated as its dynamics, so local models account for how their errors spread to others over rollouts. On low-data StarCraft II (SMAC) tasks it clearly beats MAMBA, and model error analysis shows smaller compounding error. |
| `zhang2023storm` | 2023 | C1 Generation | STORM uses a Transformer to predict what happens after Atari actions and train a player on those predictions. Across 26 games, mean human-normalized score is 126.7% with one Freeway demonstration and 122.3% without it. Training takes 4.3 hours on one RTX 3090. |
| `alonso2024diffusion` | 2024 | C1 Generation | DIAMOND generates Atari frames in response to actions using a diffusion model, giving an agent a place to practice. Across 26 games, it raises the mean human-normalized score over STORM, with a much smaller improvement in the middle half of scores. |
| `bruce2024genie` | 2024 | C1 Generation | Genie: 11B-parameter generative interactive environment trained unsupervised on 30k hours of Internet 2D-platformer videos, made of a spatiotemporal video tokenizer, an autoregressive dynamics model and a latent action model with 8 discrete actions learned without action labels. From a text-generated image, sketch or photo it produces a playable, frame-by-frame controllable world (about 1 FPS); evaluated with FVD and a controllability metric (delta-PSNR), with scaling ablations, and latent actions transfer to behaviour cloning in unseen CoinRun levels. |
| `lan2024sample` | 2024 | C1 Generation | AMPL groups similar states and uses a Transformer to predict what happens after an action and what reward follows. Agents learn from those predictions. The method records the highest mean score on 14 of 26 Atari games and improves learning on the tested simulated control tasks. |
| `zhang2024decentralized` | 2024 | C1 Generation | MARIE shares information across agents to predict the consequences of their actions and generate practice for their policies. In one StarCraft II scenario, it reaches a 78.4% win rate at 200,000 steps versus 13.4% for MAMBA. It also tests simulated multi-agent control. |
| `zhang2024language` | 2024 | C1 Generation | EMMA-LWM uses a text manual to connect game objects and actions to their likely outcomes. On the hardest MESSENGER-WM split, precision for predicting nonzero rewards rises from 0.50 to 0.70, and average return rises from 0.30 to 0.62 under the reported imitation setup. |
| `burchi2025accurate` | 2025 | C1 Generation | EMERALD: Dreamer-style world model with a spatial latent state and a MaskGIT transformer predictor that generates accurate latent trajectories conditioned on actions, so the agent trains in latent space without decoding pixels. On Crafter (10M steps) it scores 58.1% versus 50.5% for human experts and 42.5% for Delta-IRIS, unlocks all 22 achievements, and collects 27 FPS on an RTX 3090 (faster than Delta-IRIS). |
| `burchi2025transformer` | 2025 | C1 Generation | TWISTER teaches a Transformer to distinguish likely future states from alternatives and lets the agent practice inside the model. In 26 Atari games at 100,000 interactions each, the mean human-normalized score rises from 112% to 162% compared with the same model without that prediction objective. |
| `dedieu2025improving` | 2025 | C1 Generation | The study improves how a Transformer represents images and predicts their changes after actions, then uses those predictions for practice. After one million Craftax-classic steps, the agent reaches 69.66% normalized reward and a 31.77% achievement score. It beats the cited human reward while trailing human achievement scores. |
| `jcheng2025animegamer` | 2025 | C1 Generation | The player types what an anime character should do next. AnimeGamer uses the earlier shots to generate a new clip and update the character’s state for the next turn. A turn takes 24 seconds. Human judges gave AnimeGamer 9.95 for following the player’s instructions, versus 7.37 for the best comparison on that measure. |
| `li2025unbounded` | 2025 | C1 Generation | UNBOUNDED: a 'generative infinite game' of character life simulation where a distilled LLM generates game mechanics, narrative and state (hunger, energy, fun) from the player's natural-language input, and a diffusion model with a dynamic regional IP-Adapter draws the character consistently across new environments, refreshing about once per second. Evaluated with automatic consistency metrics and human evaluation against GPT-4o and other LLM game engines; comparable or better quality and better character and environment consistency. |
| `pu2025unizero` | 2025 | C1 Generation | UniZero keeps the current observation separate from its history of earlier actions and observations, giving its planner a clearer basis for predicting what happens next. Across Atari games, the median human-normalized score rises from 0.13 to 0.22 compared with reproduced MuZero, while the mean falls. |
| `valevski2025diffusion` | 2025 | C1 Generation | GameNGen generates DOOM frames in response to player actions at 20 frames per second on one TPU. When shown pairs of three-second clips sampled after several minutes of generation, viewers identified the real game about half the time. |
| `wang2025dyn` | 2025 | C1 Generation | Dyn-O: object-centric world model that extracts slots from pixels and predicts next-step slots with a state-space model conditioned on the action, splitting each slot into static and dynamic parts. On Procgen games it beats DreamerV3 on rollout accuracy (PSNR, LPIPS, FVD) and allows fine-grained edits to imagined trajectories. |
| `zhang2025dymodreamer` | 2025 | C1 Generation | DyMoDreamer compares consecutive frames to find what moved. It uses those changes to help predict the next game state after an action. On Atari 100k, its average score was 156.6 on a scale where 100 is the human reference. It also averaged 832 reward points on DeepMind Visual Control, which contains simulated movement and control tasks. |
| `zhou2025wall` | 2025 | C1 Generation | WALL-E learns rules about objects and actions from previous interactions and uses them to improve a language model’s predictions for planning. It reports a 15.3% achievement score in Mars and solves 98% of the 134 household tasks tested in ALFWorld. |
| `kim2026deriving` | 2026 | C1 Generation | One model predicts what happens after an action and helps train a separate player for each game. Across 26 Atari games, the average human-normalized score is 1.15. In a separate 3D task, the agent places an average of 1.86 out of two boxes. |
| `wang2026beyond` | 2026 | C1 Generation | The model pairs fast and slow predictions of what happens after an action. When those predictions disagree, the agent is encouraged to explore. It reports stronger returns across driving, simulated control, and Atari tests. In variable-weather CARLA, it scores 606 versus TWISTER’s 501. |
| `zhang2026novawm` | 2026 | C1 Generation | NovaWM predicts where units will be and how the StarCraft II state will change five seconds after an action. It improves enemy-position predictions over StarWM. In a small gameplay test, an agent using NovaWM wins five of 20 games versus two with a zero-shot model. |
| `andersen2020safe` | 2020 | C2 Interaction | The method predicts how actions change a warehouse or game and lets an agent practice in those simulations. Across warehouse, Atari, and strategy-game tests, it often reduces events marked by negative rewards. Longer predictions become less reliable, and two DeepLineWars settings fail to converge. |
| `aovalle2020bootstrapped` | 2020 | C2 Interaction | A model predicts what the Minipacman board will look like after a move, including the player, ghost and remaining food. The planner corrects predictions that break the game’s rules before trying the next move. At its best tested search depth, the version with multiple predictors and the rule check scored more than three times as high as the version with one predictor. |
| `hma2022maxent` | 2022 | C2 Interaction | MaxEnt Dreamer encourages an agent to explore while it practices in a model that predicts the consequences of its actions. Across ten visual control tasks at 500,000 steps, it averages 876 points versus 711 for the reproduced Dreamer baseline. |
| `kayalbay2022tracking` | 2022 | C2 Interaction | Real-time navigation by planning (A*) in a learned 3D spatial world model built with differentiable rendering from RGB-D, combined with a learned agent dynamics prior and a point-to-plane pose tracker for state estimation. In six ViZDoom levels built from human-designed floor plans it reaches up to 92% navigation success at 15 Hz under stochastic continuous dynamics. |
| `liu2024grounded` | 2024 | C2 Interaction | LBI: language-guided world model (VQ-VAE image tokenizer + causal transformer dynamics, bidirectional transformer reward learned from expert demos) used as a simulator to train a MAPPO joint policy, whose rollout in the model is returned as an image-sequence 'answer' to a multi-agent task. On StarCraft II (SMAC) maps it beats imitation learning and offline RL baselines on win rate and return, and generalises to unseen tasks. |
| `mattes2024hieros` | 2024 | C2 Interaction | Hieros learns several levels of decision-making, with higher levels proposing goals and lower levels choosing actions inside learned dynamics. In the assessed version, it achieves a mean human-normalized score of 120% and a median of 56% across 25 Atari games at 100,000 actions each. |
| `li2025open` | 2025 | C2 Interaction | In the MineDojo Minecraft tasks, the model can predict what happens after one move or jump ahead to what the world might look like near a goal. This lets the agent plan toward a resource without simulating every step. Compared with DreamerV3, log gathering succeeded 80.63% of the time versus 53.33%. Sheep shearing succeeded 54.28% of the time versus 25.13%. |
| `qiao2025modelling` | 2025 | C2 Interaction | The method learns from Argoverse driving records, then trains agents to respond to one another in a simulated traffic model. Tests across four held-out scenarios generally show smaller gaps from the target measure of strategic balance, with examples of competitive merging. |
| `savov2025exploration` | 2025 | C2 Interaction | AutoExplore uses the world model’s uncertainty to guide what gameplay it collects. On Adventure Island II, a model trained with those examples predicts the next frame more accurately than one trained with randomly collected gameplay. |
| `wang2025decentralized` | 2025 | C2 Interaction | MARO trains StarCraft agents on a shared world model, then lets each act using only its local observations. On the SMAC Corridor map, it reports an 86.8% win rate at 400,000 steps versus 71.0% for MARIE. One timing test also finds faster decisions than centralized MARO. |
| `xu2025enhanced` | 2025 | C2 Interaction | EIFB combines predicted outcomes with the current game state to help agents learn to cooperate. Across Predator-Prey and six StarCraft scenarios, gains vary. With QPLEX, median win rates rise from 25% to 92% on one map and fall from 41% to 5% on another. |
| `lmo2026dual` | 2026 | C2 Interaction | Dual Process Dreamer uses a model of Sokoban to decide when to trust a fast policy and when to search more carefully. On 250 generated puzzles, it matches search-only success at 92% and reduces the reported trimmed average decision time from 0.344 to 0.243 seconds. |
| `zhao2026ma2mb` | 2026 | C2 Interaction | MA2MB: multi-agent model-based RL for pursuit-evasion in which pursuers share a mutual-advising world model, model evader uncertainty and train a multi-agent SAC on imagined adversarial rollouts. Tested on predator-prey, the OpenAI multi-agent particle environment and a grid pursuit-evasion game; higher capture rates and faster convergence than AORPO, MACI, MAMBA and model-free MARL baselines. |
| `robine2023smaller` | 2023 | C4 Evaluation: cost and benefit | A compact model learns how Atari games respond to actions and uses those predictions to train a player. Across 36 games, it performs comparably to the selected SimPLe baseline while using 10.3 million parameters versus 74 million. |
| `wang2025drama` | 2025 | C4 Evaluation: cost and benefit | DRAMA turns Atari images into a compact game state. It uses a sequence model called Mamba-2 to predict how that state changes after each action. The agent trains on those predicted situations. The world model has 7 million trainable parameters. On Atari 100k, it scored 105 on average on a scale where 100 is the human reference. Sampling training experiences uniformly gave a score of 80. |
| `kwon2026stable` | 2026 | C4 Evaluation: cost and benefit | The World Stability test moves a camera in a generated game scene, then reverses the controls to return to the starting viewpoint. The two views are compared to see if the model kept the scene consistent. On Counter-Strike, the best tested setup lowered the visual difference from 0.879 to 0.732 on the LPIPS scale. |
| `zollicoffer2025novelty` | 2025 | C5 Synthesis: domain and challenges | Novelty detection for world-model agents: uses the mismatch between the DreamerV2 world model's predicted (hallucinated) states and the observed states, with KL-based bounds, to detect sudden changes in visuals or transition dynamics without hand-set thresholds. On MiniGrid, Atari and DeepMind Control novelties it gives lower false-positive rates and detection delay, higher AUC than standard and RL-specific novelty detectors, and runs in real time. |
| `rodionov2026executable` | 2026 | C5 Synthesis: domain and challenges | A coding agent builds Python models of how games respond to actions, checks their predictions against observed outcomes, and uses them to plan moves. On 25 public ARC-AGI-3 games, GPT-5.5 with high reasoning solves 15 games versus eight for GPT-5.4 with the same setting. |

<!-- END GENERATED -->
