# Full-text screening: Interactive World Models SLR

## What's in this folder

| File | What it is |
|---|---|
| `fulltext_screening.html` | The screening desk. Open it from the repo's GitHub Pages link. Double-clicking it also works (it has built-in copies of the two files below). |
| `fulltext_corpus.json` | The 181 papers on the final retrieval tracker: 179 acquired and 2 not retrievable (S035 and S452, already counted as "not retrieved"). |
| `criteria.json` | I1 to I6 and E1 to E6 (version 2026-10-29, the same as title/abstract screening), the order of the full-text checks, and the five categories. |
| `fulltext_<name>.json` | Each person's export. You add these while you screen. |

## Who screens what

Each person screens only the papers on their own retrieval tab. That includes the papers on Sameen's tab that Nikhil downloaded: they are Sameen's to screen.

| | Papers on retrieval tab | Not retrievable | To screen |
|---|---|---|---|
| Nikhil | 63 | 0 | 63 |
| Tarun | 62 | 2 | 60 |
| Sameen | 56 | 0 | 56 |

## The plan: about 5 hours each, over one to two weeks

**Step 1. Your own papers.**
- Each paper takes about 5 minutes: about 2 for the checks, then 2 or 3 lines for an included one. 10 to 12 papers a day finishes in a week.
- Not sure? Tick **Raise with the team** (or press F) and move on. Don't stall on one paper.
- Export at the end of every session, put `fulltext_<name>.json` in this folder and push.

**Step 2. Team check (one call, about 1 hour).**
**Combine → Team check** lists every exclusion and every flagged paper. The owner reads out the reason and the others accept or object. If a decision changes, the owner opens the paper, presses **Screen again**, then exports and pushes again.

**Step 3. Finish (10 minutes).**
**Combine** shows the final PRISMA numbers (with the count for each exclusion reason) and the category counts. Download three files and commit them:
- `writing_notes.md`: the included studies grouped by main category, each with its summary. Start writing each section from here.
- `included_studies.csv`: one row per included study (authors, venue, DOI, category, summary).
- `fulltext_decisions.csv`: all 181 papers with the final decision and reason.

## Screening one paper

1. The title is copied when the paper opens. Paste it into Zotero's search, open the PDF and press **Got it** (Enter). The clock starts.
2. Answer one check at a time: **Y** meets, **N** fails. The order is format, date (filled in from the year), domain, learned model, interaction, evaluation. The first check a paper fails is its exclusion reason.
3. If it passes everything, it's included and **the clock stops**. Pick the main category (keys 1 to 5), write 2 or 3 lines, and tick any **Also useful for** categories. Nothing here is timed. **Ctrl+Enter** goes to the next paper.
4. The **Notes** box and the **Raise with the team** flag are there for every paper. Both are optional.

An included paper without a category or summary shows up under **To describe**, and the progress bar counts it until it's done.

## Team rulings on borderline cases

Agreed during full-text screening (16 November 2026). Apply them to your own papers so all three of us decide the same way.

| Case | Ruling | Check |
|---|---|---|
| ICASSP (and similar) main-track papers with 4 pages + references | Full conference papers, not short papers | I1 passes |
| Robot arms, hands or legged robots simulated in MuJoCo (no hardware) | Simulated control benchmarks | I6 passes |
| Model-based RL on a standard, unchanged world model (e.g. plain DreamerV3) where the contribution is an RL technique (reward, exploration, replay, multi-agent coordination) | Include, as I4 says | I4 passes |
| Models that only predict low-dimensional state vectors (MuJoCo joints, StarCraft unit stats, traffic speeds) | Include | I4 passes |
| World model built from non-neural rule or program learning (Bayesian program induction, schema networks) | Not a learned world model for this review | I3 fails (E3) |
| Rule or program world models written or inferred by a neural network or LLM (e.g. LLM-written planning domains, neuro-symbolic programs from video) | Learned world model | I3 passes |
| Mostly real-world video plus some synthetic or game data, with user camera navigation as the action | Include | I6 passes |
| Passes every check but reports results weakly (e.g. pooled across environments) | Include; say "use with caution" in the note | I5 passes |

Added at the joint review of flagged papers (14 December 2026):

| Case | Ruling | Check |
|---|---|---|
| Robot-manipulation suites such as RLBench, even when simulated | Out of scope; the MuJoCo ruling covers control benchmarks only | I6 fails (E6) |
| Abstract game-theory or networked-control settings (Markov, graphon or graphical games) with no game, virtual world or standard benchmark, including theory-only papers | Out of scope; domain is checked before evaluation | I6 fails (E6) |
| Only real recorded video, with no game or synthetic data | Out of scope | I6 fails (E6) |
| Full-length peer-reviewed workshop papers | Full papers | I1 passes |
| Benchmark papers that evaluate standard learned world models (e.g. DreamerV3, TD-MPC2) | Include | I4 passes |
| Scene or world expansion that runs automatically, never driven by an agent's or user's action | No meaningful interaction | I4 fails (E4) |

## Picking the category

| Key | Category | Pick it when the main contribution is... | Contribution in the paper |
|---|---|---|---|
| 1 | Generation | the world model itself: a new or better architecture, or a new kind of thing it generates | Taxonomy of world-generation techniques |
| 2 | Interaction | actions and control: how actions drive the model, how controllable it is, or how an agent plans, explores or learns inside it | Interaction taxonomy |
| 3 | State and persistence | memory or consistency over time: longer horizons, remembering places or events, state tracking, less drift | State and persistence taxonomy |
| 4 | Evaluation: cost and benefit | cost or measurement: a faster, smaller or cheaper model, or new metrics, benchmarks, or user and playability studies | Cost-benefit evaluation |
| 5 | Synthesis: domain and challenges | an application to one domain or genre, an end-to-end pipeline, or a study of a limitation or open problem | Domain analysis and open challenges |

When two fit:
- Pick the one the paper's title and abstract lead with, and put the other under **Also useful for**.
- Tick every other category the paper has real material for, as many as apply. **All of them** ticks the other four in one click. A paper earns an extra category by giving that section something to use: cost numbers or quality metrics (Evaluation), memory, drift or horizon analysis (State and persistence), a distinct domain or a limitation study (Synthesis).
- Almost every model-based RL paper claims sample efficiency. That alone is not a reason to pick Evaluation.

## Writing the summary

2 or 3 lines in your own words: what they built, what it generates or predicts, where it was tested, and the main result. For example:

> Diffusion world model of DOOM that runs at 20 FPS on one TPU and responds to keyboard input. Human raters barely tell short clips from the real game, but it forgets the world after about 3 seconds.

Write the numbers you would want to quote (FPS, FID, horizon length, game score). That saves opening the PDF again while writing.

## Keys

| Key | What it does |
|---|---|
| Enter | Got it (start) / next paper |
| Y / N | Meets / fails the current check |
| 1 to 5 | Main category (included papers) |
| Ctrl+Enter | Next paper, also from inside the summary box |
| F | Flag for the team check |
| S | Screen again |
| U | Undo the last decision |
| C | Copy the title |
| ← → | Previous / next paper |
| / | Search |

## Saving your work

Everything is saved in your browser as you go, but only in that browser. Export (Setup tab) at the end of every session and push `fulltext_<name>.json` to this folder. To carry on in another browser, open the desk there, pick your name and use **Import my decisions file**.

## For the methods section

> Full texts were assessed against the same eligibility criteria used at title and abstract screening. Each report was assessed by one reviewer, using a fixed order of checks in which the first criterion a report failed was recorded as the reason for exclusion. All exclusions and all reports marked as uncertain were then reviewed by the full team and settled by consensus. Each included study was assigned one main category (generation, interaction, state and persistence, evaluation, or synthesis) and a short summary to support the synthesis.
