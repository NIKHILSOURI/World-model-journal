# Writing notes

Notes for writing the review "Interactive World Models for Games and Virtual Environments", built from the final full-text decisions of all three reviewers (team check, 14 December 2026).

## Files

| File | What it is for |
|---|---|
| `00_overview.md` | Numbers for the Methods and the start of the Results: PRISMA full-text flow, studies per category, category overlap, years, model families by period, prediction space, domains |
| `C1_generation.md` | Contribution 1, techniques taxonomy (RQ1, RQ2) |
| `C2_interaction.md` | Contribution 2, interaction taxonomy (RQ3) |
| `C3_state_persistence.md` | Contribution 3, state and persistence taxonomy (RQ2) |
| `C4_evaluation.md` | Contribution 4, cost-benefit evaluation (RQ4, RQ5) |
| `C5_synthesis.md` | Contribution 5, domains, pipelines, open challenges (Discussion) |
| `excluded_studies.md` | Supplementary table of the 23 full-text exclusions and 3 reports not retrieved |
| `included_studies.csv` | One row per included study, with category, tags, summary and note (opens in Excel) |
| `references.bib` | BibTeX for all 178 assessed studies; keys match the `\cite{}` keys in the notes |
| `study_tags.csv` | Hand-assigned model family, prediction space, primary domain and environments for each included study |
| `build_notes.py` | Rebuilds the generated parts |
| `narration_proposal.md` / `.docx` | Proposed narration, opening case and section structure for the paper |
| `coding/` | Extra coding for the narration (audience, model use, costs reported and compared, metrics, baselines, memory tests, human studies). See `coding/README.md` |

## How each category file is laid out

1. **Synthesis notes.** These are written by hand. They give the draft argument for the section, organized by sub-theme, with `\cite{}` keys, the numbers to quote, problems the studies report, and the tables or figures to prepare.
2. **Taxonomy table.** One row per main study, giving its model family, what it predicts and its environments.
3. **Study notes.** The summary and screening note for every main study, as recorded at screening.
4. **Also relevant.** Studies from other categories that the screener marked as useful here.

Parts 2 to 4 sit between the `GENERATED` markers. Rebuilding replaces only that part, so edits to the synthesis notes are safe.

## Rebuilding

From the repository root:

```
python writing_notes/build_notes.py
```

Run it again after any change to the decision files or to `study_tags.csv`. A new included study must get a row in `study_tags.csv` first; the script stops and names it otherwise.

## Before quoting anything

- **Check numbers against the PDF.** The summaries were written at screening and some notes flag inconsistencies inside the papers.
- **Model family, prediction space and domain are our tags.** They are a judgement call; check a row before you rely on a count.
- **Known gaps:**
  - Closed on 14 December 2026:
    - S489's headline result was added from the paper.
    - I230's authors were added to the corpus, so its key is now `xie2026generated`.
    - S054 was checked against the published ICML version.
    - The IRIS hardware (8 A100 GPUs, about 3.5 GPU-days per game and seed) is now in the C4 cost table.
- **Comparison with existing surveys** (C5) is not covered by the screening data.
- **Style.** The synthesis notes follow the shared paper style guide: plain sentences, numbers with baselines, and no em-dashes. Keep that when turning them into paper text.
