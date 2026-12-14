# Narration and structure proposal

This is a proposal for discussion before we write any section. It borrows the arc of our XR review ("What Generative AI Brings to Extended Reality, and at What Cost"). That arc runs: a vision, one concrete case where the benefit and the cost appear at different points, a question that weighs the two, findings sections with claim-style titles, a Discussion that scores the vision, and a Conclusion that returns to the opening case. From the cybersickness review (Biswas et al., ACM CSUR 2024) it borrows a taxonomy figure per contribution and practical guidelines at the end. All numbers below come from our screening notes and need checking against the PDFs.

## 1. The story in one paragraph

Game worlds are built by hand, and agents that learn to play them need vast amounts of play. Learned world models promise to cut both. A model that has watched the game being played can predict what happens after any action. An agent can then practise inside the model instead of the game, and a person could in principle play the model itself. Our corpus shows that this promise splits in two:

- **Training ground.** Most studies (135 of 155) use the world model as a training ground for an AI agent and judge it by the agent's score.
- **Game engine.** A small group (20 of 155) uses it as an engine that a person plays and judges it by how the frames look over a few seconds.

In both groups the benefit is counted in one currency and the cost is paid in another. The saving is counted in game time, and the cost is paid in compute, memory and waiting, which papers report far less often. Our review asks how close learned world models are to delivering what they promise, once what they simulate is weighed against what they cost.

## 2. Opening case (the hook): two hours of play, days of GPU time

Agreed by the team: the paper opens with the Atari case, and the Conclusion returns to it. It has the same three-step shape as the heritage example in the XR review (4 to 6 h by hand, 3 to 4 min generated, then 4 to 5 h of post-processing).

1. **The old cost.** Model-free agents such as Rainbow and IQN were trained on 200M Atari frames per game \cite{hafner2021mastering}. At 60 frames per second, that is about 926 hours, or 38.6 days, of continuous play. These are game frames: the protocol repeats each action for 4 frames, so 200M frames give the agent 50M inputs.
2. **What the world model saves.** SimPLe learned 26 Atari games from 100k interactions, about two hours of play \cite{kaiser2020model}. Later world-model agents passed the human reference on mean score at the same budget: IRIS reached a mean human-normalized score (HNS) of 1.046 and STORM 1.223 \cite{micheli2023transformers,zhang2023storm}. Play time fell from weeks to hours.
3. **Where the cost went.** The saved play time comes back as training compute. DIAMOND trains for about 2.9 days per game and seed on one RTX 4090 \cite{alonso2024diffusion}. IRIS takes about 3.5 days of an A100 per game and seed, running two games on each of eight A100 GPUs for about seven days \cite{micheli2023transformers}. Both papers use 26 games and five seeds, so a full evaluation takes about 377 GPU-days for DIAMOND and about 455 for IRIS, which is more than a year of single-GPU time each. The benefit was counted in game interactions, and the cost appeared in GPU time. Only 34 of the 154 papers we coded from full text report their own training time, and 31 report both training time and hardware.

The mismatch motivates the review. Section 8 turns it into a finding, and the Conclusion closes on it.

Facts checked on 14 December 2026:

- **Frames or steps.** DreamerV2 follows the protocol of Machado et al.: 200M environment steps, an action repeat of 4, and 108,000 steps per 30-minute episode. These steps are game frames at 60 per second, and the agent receives 50M inputs. For the 100k budget, 100k interactions are 400k frames; SimPLe gives 409,600 frames, or 114 minutes at 60 FPS.
- **IRIS hardware.** 8 A100 40GB GPUs, two games per GPU, about seven days, which the authors give as an average of 3.5 days per game.
- **Seed count.** DIAMOND and IRIS both train five seeds per game on 26 games. The totals in step 3 are 26 × 5 × 2.9 days and 26 × 5 × 3.5 days.
- **STORM.** 1.223 is the mean without the Freeway demonstration trajectory; the paper's headline 1.267 includes it.
- **The training-time count.** The figures 34 of 154 and 31 of 154 come from `coding/coding.csv`. They are lower bounds, because a cost given only in a table or figure can be missed.

Use GameNGen in the Introduction only as the named example of a player-facing model, not as a second hook.

## 3. The vision and what games demand of it

Introduction, paragraph 3. The vision is a generative game engine: a learned model that responds to any player action, runs at play speed, remembers the world and keeps its rules. Games add demands beyond those of a video generator:

- **Frame rate.** The output must keep pace with play (tens of frames per second, not seconds per frame).
- **Responsiveness.** Every action must have a visible, correct effect.
- **Persistence.** Changes the player makes must still be there later.
- **Rules.** Physics and game logic must hold, not only look right.

These four demands, plus "built with less manual work", become the rows of the vision table in the Discussion.

## 4. Title and central question

Working title options, in the style of the XR review:

1. "What Learned World Models Simulate for Games, and at What Cost: A Systematic Review"
2. "How Close Are World Models to Being Game Engines? A Systematic Review of Interactive World Models"
3. "Interactive World Models for Games and Virtual Environments: What They Simulate, What They Remember, and What They Cost"

Central question: how close are learned world models to delivering what they promise, a cheaper way to train game-playing agents and a learned engine that people can play, once what they simulate is weighed against what they cost?

Group our existing RQs under the two halves, as in the XR review. This needs no new RQs.

- **What world models simulate:** RQ1 (techniques), RQ2 (what is generated and how state persists), RQ3 (how they respond to actions).
- **At what cost:** RQ4 (computational costs and performance), RQ5 (benefits: quality, controllability, realism, persistence, generalization).

## 5. Section structure

Each findings section opens with one framing paragraph, uses claim-style subsection titles, and ends with a Summary that answers its RQs and hands over to the next section.

**1 Introduction**

1. Manual game building and its cost, then procedural generation, then learned models.
2. World models, with two named examples: GameNGen (player) and DreamerV3 (agent).
3. The vision and its four demands.
4. The gap: what existing surveys cover and what they leave out, in one paragraph. Section 2 gives the detail.
5. Opening case: two hours of play, days of GPU time (Atari).
6. Central question.
7. RQs in two groups.
8. Roadmap and overview figure.

**2 Related Work**

This section replaces a reviews table. It describes the existing surveys and states what this review adds.

- 2.1 Model-based reinforcement learning and world models for agents.
- 2.2 Video generation and generative world models.
- 2.3 Neural game engines and machine-learned procedural content generation.
- 2.4 World models for driving and embodied AI.
- 2.5 What this review adds. It is a systematic review of games and virtual environments only. It covers models used by agents and by players. It weighs what the models simulate against what they cost. It codes 154 of the 155 included studies from full text on costs, benefits, memory tests and human studies.

This section needs a related-work search, because the screening data does not cover existing surveys.

**3 Review Method**

PRISMA flow, criteria, search, screening and agreement, data extraction and coding, and the team rulings on borderline cases (`screening_bundle/fulltext_screening/README.md`).

**4 Background and Corpus Overview**

- **4.1 The interactive world model as a loop.** State and action go into the model, which predicts the next state. That prediction goes to an agent or a player, who chooses the next action. Define three codes used throughout:
  - Audience: agent or player.
  - Role: engine (the model produces what the actor sees) or helper (the real game still produces observations, and the model adds training data, plans or exploration signals). This plays the part of constituting versus enhancing in the XR review.
  - Timing: during training, at decision time, or during play.
- **4.2 Corpus overview.** Years (53 papers from 2025 and 25 from 2026), venues and domains.

**5 How Learned Models Generate Worlds (RQ1, RQ2 content)**

- 5.1 From frames to latents and back to frames: CNN and GAN predictors, then recurrent and transformer latents, then diffusion pixels.
- 5.2 What is predicted: latents for agents, pixels for players, states and code for rules.
- 5.3 Generated during training, rarely during play.
- 5.4 Atari leads, and commercial games are rare (40 of 155 against 3 of 155).
- 5.5 Summary.

**6 How Worlds Respond to Actions (RQ3)**

- 6.1 Agents act, players rarely do (135 against 20).
- 6.2 From key presses to camera paths, text and latent actions.
- 6.3 The model as engine or as helper: imagined training, search, exploration, hierarchy and language guidance.
- 6.4 Responsive enough to play? Frame rate, latency and controllability.
- 6.5 Summary.

**7 How Worlds Remember (RQ2 state and persistence)**

- 7.1 Where state lives: recurrent latents, long-context models, memory banks and maps, symbolic state.
- 7.2 Seconds, not sessions: the horizons reported.
- 7.3 What is tested as persistence: revisits, long-range reconstruction, memory benchmarks.
- 7.4 Player changes rarely persist (WORLDMEM alone tests placed objects).
- 7.5 Summary.

**8 What It Costs and What It Returns (RQ4, RQ5)**

- 8.1 Where the cost lies: data, training, inference and decision time. Include a table of what is reported against what is measured.
- 8.2 Play time saved, GPU time spent: the opening case measured across the corpus. How many papers report training time and hardware, and how the saving in interactions compares with the compute spent.
- 8.3 Benefits measured on the agent against benefits measured on the world, with the Atari 100k ledger.
- 8.4 Players are rarely asked: 6 human studies and no playability study.
- 8.5 Summary.

**9 Discussion**

- 9.1 Vision table (see Section 6 below): each demand scored as largely met, partly met, not yet met or unknown.
- 9.2 Evidence centres on agents more than on players. Test explanations for this: benchmark culture, compute, data with action labels, venue mix.
- 9.3 World models move cost from play time to GPU time. This echoes the opening case. Cost moves from interactions with the game to compute, and, for player-facing models, from hand-written engines and assets to gameplay data and accelerators.
- 9.4 When a world model is worth its cost. Give decision questions for researchers and game developers, in the style of the cybersickness review's guidelines.
- 9.5 Studies that would settle the open questions:
  - persistence tests of player-made changes;
  - interactive latency with its endpoints stated;
  - costs reported with hardware;
  - playability studies;
  - comparison with the real engine.
- 9.6 Risks: games built from scraped gameplay, hallucinated rules, and safety counted as negative rewards.
- 9.7 Limitations and the choices behind this review. These include our decision not to filter by venue: all 155 studies are analysed, and Section 4.2 reports the venue mix.

**10 Conclusion**

Return to the Atari case: weeks of play cut to two hours, paid back in days of GPU time. Give the answer to the central question, and one suggestion for the field: report the compute alongside the interactions saved.

## 6. Vision table skeleton (Section 9.1)

| Part of the vision | Our first reading | Evidence so far | What would settle it |
|---|---|---|---|
| Responds to any player action | Partly met | Keyboard control of DOOM; camera paths; text; only 8 latent actions in Genie | Large action sets tested for correct effects |
| Runs at play speed | Partly met | 20 FPS on one TPU (GameNGen); 16 FPS on eight A100s (The Matrix); 11 FPS with 1.4 s latency (VR); about 1 FPS (Genie) | FPS and latency on consumer hardware |
| Remembers the world | Not yet met | 64-frame history (about 3.2 s) in GameNGen; one study tests placed objects | Revisit and change-persistence tests over minutes |
| Keeps the game's rules | Partly met | Perfect 500-step Sokoban (Neural Game Engine); 2048 rule score 0.612; stochastic entities hard | Rule-violation rates over long play |
| Less manual work to build | Unknown | Genie trained on 30k hours of video; no study compares effort with authoring | Data and effort to build against a hand-made engine |
| Fun to play | Unknown | No playability study among the 155 | Player studies over full sessions |

## 7. Coding needed to support this narration

Status, 14 December 2026: 154 of the 155 papers are coded in `coding/coding.csv`, and only S141 still needs a PDF; `coding/README.md` gives the method and the counts. Several claims above need these fields before we draft Sections 6 to 8. The XR review used 18 fields, and these are the ones this arc needs:

- Audience: agent or player. A draft list exists in C2.
- Role: engine or helper.
- Timing: training, decision time or play time.
- Costs reported, and costs measured: training time, parameters, data size, FPS or latency, hardware. Kept as two fields, reported and measured, because the XR review's main finding (145 papers reported costs against 21 that measured them) came from that split.
- Benefit metric type: agent score, frame quality, controllability, consistency, human judgement.
- Baseline type: model-free agent, other world model, the real game engine, or a human.
- Longest horizon tested, and whether it is a persistence test.
- Human study: yes or no, with the number of participants.

## 8. Decisions for the team

Decided on 14 December 2026:

1. **Venue filter: none.** All 155 included studies are analysed. In the paper, Section 9.7 (Limitations) states this choice and Section 4.2 reports the venue mix.
2. **Opening case:** the Atari case (two hours of play, days of GPU time).
3. **Reviews table: dropped.** Existing surveys are covered in a Related Work section instead, Section 2 of the paper.
4. **Coding: accepted** as it stands in `coding/coding.csv`.

Still open:

5. **Title.** One of the options in Section 4.

## 9. Remaining steps (status on 14 December 2026)

Done: the narration, the Atari opening case and the section structure are agreed, including Related Work. The coding of 154 of the 155 included studies in `coding/coding.csv` is accepted by the team.

**Decision for the team.** Only the title is still open (Section 8, item 5).

**Coding.** The coding is complete and the team accepted it on 14 December 2026.

- S141 has no full text (Sameen; Xu and Kaneko, ICONIP 2024, DOI 10.1007/978-981-96-6954-7_11). Its audience, model use and timing are coded, and its cost and metric fields stay blank. If its PDF turns up, it can be added. The file `Extra papers/2505.05262v1.pdf` is a different paper.
- A check of 10 random rows found 1 wrong value among their 80 cost fields: S004's frame rate was coded N and is now Y.

**Related-work search.** Find the existing surveys for Section 2, in the five areas listed there.

**Facts checked on 14 December 2026.**

- **S489:** headline result added to Tarun's decision file. The model-based credit assignment beats multi-agent PPO and the model-free Q-Shapley on reward and learning speed. The results appear only as curves over five seeds.
- **I230:** authors added to the corpus (Xie, Sun, Neall, Wu, Cai and Wetzstein, Stanford), so the cite key is now `xie2026generated`.
- **IRIS:** 8 A100 40GB GPUs, about 3.5 GPU-days per game and seed. This is now in the C4 cost table.
- **S054:** checked against the published ICML version, now saved in Full Papers. Its results appear only in figures, and its summary now states them.
- **DreamerV2:** 200M counts game frames, with an action repeat of 4.
- **Seed count:** five seeds on 26 games for both DIAMOND and IRIS. A full evaluation takes about 377 and 455 GPU-days, so the hook now says "more than a year of single-GPU time".
- **S193:** still not retrieved. Li et al. 2022 (JIFS, DOI 10.3233/JIFS-211935) is closed access, and the institutional repository record has no PDF.

**Drafting order.**

1. Method, using the PRISMA numbers in `00_overview.md`.
2. Related Work (Section 2), after the related-work search.
3. Results: Sections 5 to 8.
4. Discussion, built on the vision table.
5. Introduction and Conclusion, both built on the Atari case.

**Housekeeping.** Commit or delete three untracked files in `screening_bundle/fulltext_screening/`: `FINALS/`, `fulltext_nikhil_32_screened.json` and `sameen_papers_to_download.md`. Delete the merged local branches.
