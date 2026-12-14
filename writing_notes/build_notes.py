"""Build the writing notes from the final full-text decisions.

Run from the repository root:  python writing_notes/build_notes.py
Reads   screening_bundle/fulltext_screening/{fulltext_corpus,criteria,fulltext_*}.json
        writing_notes/study_tags.csv  (hand-assigned model family, prediction space, domain)
Writes  writing_notes/00_overview.md, C1..C5 category files, excluded_studies.md,
        included_studies.csv, references.bib
In the category files only the text between the GENERATED markers is replaced, so the
hand-written synthesis above the markers survives a rebuild.
"""
import collections as C
import csv
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FT = ROOT / "screening_bundle" / "fulltext_screening"
OUT = ROOT / "writing_notes"
BEGIN, END = "<!-- BEGIN GENERATED: rebuilt by build_notes.py, edit above this line -->", "<!-- END GENERATED -->"

FAMILY = {"RSSM": "Recurrent latent (RSSM, Dreamer family)", "TRF": "Transformer (token or latent)", "DIF": "Diffusion",
          "SSM": "State-space sequence model (S4, S5, Mamba)", "MUZ": "Value-equivalent model with search (MuZero family)",
          "CNN": "CNN, VAE or GAN predictor", "MLP": "Feed-forward or ensemble dynamics", "LAT": "Other latent dynamics",
          "LLM": "Language model as world model", "PROG": "LLM- or search-synthesised program", "OTH": "Other (NeRF, spiking, causal, hybrid)"}
SPACE = {"P": "Pixels or video", "L": "Latent state", "S": "Structured state (vector, grid, graph, text)", "C": "Executable code", "3D": "3D scene"}
DOMAIN = {"ATARI": "Atari", "OPEN": "Open-world games (Crafter, Minecraft)", "CTRL": "Simulated control (DMC, MuJoCo, Gym)",
          "MULTI": "Multi-agent games (StarCraft, MPE)", "BOARD": "Board, puzzle and grid games", "DRIVE": "Driving simulators",
          "NAV3D": "3D navigation (ViZDoom, DMLab, Memory Maze, Habitat)", "TEXT": "Text and symbolic games",
          "PROC": "Procgen and 2D platformers", "REAL": "Real video with game or synthetic data, VR", "COMM": "Commercial 3D games",
          "OTHER": "Other simulators"}
RQ = {"C1": "RQ1 (techniques), RQ2 (what is generated)", "C2": "RQ3 (actions and control)", "C3": "RQ2 (state, persistence, consistency)",
      "C4": "RQ4 (costs), RQ5 (benefits)", "C5": "Domain analysis and open challenges (all RQs)"}
FILES = {"C1": "C1_generation.md", "C2": "C2_interaction.md", "C3": "C3_state_persistence.md", "C4": "C4_evaluation.md", "C5": "C5_synthesis.md"}
STOP = set("a an the of for and in on with to via from by is are towards toward using learning".split())


def ws(t):
    return re.sub(r"\s+", " ", t or "").strip()


def load():
    corpus = json.loads((FT / "fulltext_corpus.json").read_text(encoding="utf-8"))
    crit = json.loads((FT / "criteria.json").read_text(encoding="utf-8"))
    fin = {}
    for name in ("nikhil", "tarun", "sameen"):
        for d in json.loads((FT / f"fulltext_{name}.json").read_text(encoding="utf-8"))["decisions"]:
            fin[d["corpus_id"]] = d
    tags = {r["corpus_id"]: r for r in csv.DictReader((OUT / "study_tags.csv").open(encoding="utf-8"))}
    used = C.Counter()
    recs = []
    for r in corpus["records"]:
        a = r["authors"][0] if r["authors"] else "anon"
        s = re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", a.split(",")[0]).encode("ascii", "ignore").decode().lower()) or "anon"
        w = next((w for w in re.findall(r"[a-z0-9]+", r["title"].lower()) if w not in STOP), "x")
        k = f"{s}{r['year']}{w}"
        used[k] += 1
        r = dict(r, key=k if used[k] == 1 else k + chr(96 + used[k]), dec=fin.get(r["id"]), tag=tags.get(r["id"]))
        recs.append(r)
    return corpus, crit, recs


def cite(r):
    a = r["authors"]
    who = "[authors missing]" if not a else a[0].split(",")[0] + (" et al." if len(a) > 2 else f" and {a[1].split(',')[0]}" if len(a) == 2 else "")
    return f"{who} ({r['year']})"


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c).replace("|", "/") for c in row) + " |" for row in rows]
    return "\n".join(out)


def category_block(c, recs, cats):
    inc = [r for r in recs if r["dec"] and r["dec"]["decision"] == "include"]
    main = sorted((r for r in inc if r["dec"]["category"] == c), key=lambda r: (r["year"], r["key"]))
    also = sorted((r for r in inc if c in r["dec"]["also"]), key=lambda r: (r["dec"]["category"], r["year"], r["key"]))
    L = [BEGIN, "", f"## Taxonomy table: main studies ({len(main)})", "",
         "Model family, prediction space and domain are hand-assigned in `study_tags.csv`; check them before quoting counts.", ""]
    L.append(table(["Cite key", "Year", "Model family", "Predicts", "Environments", "Also useful for"],
                   [[f"`{r['key']}`", r["year"], FAMILY[r["tag"]["model_family"]], SPACE[r["tag"]["prediction_space"]],
                     r["tag"]["environments"], ", ".join(r["dec"]["also"]) or "none"] for r in main]))
    fam = C.Counter(FAMILY[r["tag"]["model_family"]] for r in main)
    dom = C.Counter(DOMAIN[r["tag"]["domain"]] for r in main)
    L += ["", "**Main studies by model family:** " + "; ".join(f"{k} {v}" for k, v in fam.most_common()) + ".",
          "", "**Main studies by primary domain:** " + "; ".join(f"{k} {v}" for k, v in dom.most_common()) + ".", ""]
    L += [f"## Study notes: main studies ({len(main)})", "",
          "Summary and screening note as recorded at full-text screening. Numbers come from the papers via the screener; check the PDF before quoting.", ""]
    for r in main:
        d = r["dec"]
        L += [f"### {r['title']}", "",
              f"`{r['key']}` · {cite(r)} · {ws(r['venue'])} · corpus {r['id']} · screened by {d['owner']}"
              + (f" · also useful for {', '.join(d['also'])}" if d["also"] else ""), "",
              f"**Summary.** {ws(d['summary'])}", "", f"**Screening note.** {ws(d['note'])}", ""]
    L += [f"## Also relevant to this category ({len(also)})", "",
          "Studies with another main category that the screener also marked as useful here.", ""]
    L.append(table(["Cite key", "Year", "Main", "Summary"],
                   [[f"`{r['key']}`", r["year"], f"{r['dec']['category']} {cats[r['dec']['category']]['name']}", ws(r["dec"]["summary"])] for r in also]))
    L += ["", END, ""]
    return "\n".join(L)


def write_category(c, recs, cats):
    p = OUT / FILES[c]
    block = category_block(c, recs, cats)
    if p.exists() and BEGIN in (txt := p.read_text(encoding="utf-8")):
        head = txt.split(BEGIN)[0]
    else:
        k = cats[c]
        head = (f"# {c} {k['name']}: {k['contribution']}\n\nFeeds {RQ[c]}. Scope: {k['what']}\n\n"
                "## Synthesis notes\n\n_To be written._\n\n")
    p.write_text(head + block, encoding="utf-8")


def overview(corpus, crit, recs, cats):
    dec = [r for r in recs if r["dec"]]
    inc = [r for r in dec if r["dec"]["decision"] == "include"]
    exc = [r for r in dec if r["dec"]["decision"] == "exclude"]
    nr = len(recs) - len(dec) + sum(r["dec"]["decision"] == "not_retrieved" for r in dec)
    lab = {x["code"]: x["label"] for x in crit["exclude"]}
    ec = C.Counter(r["dec"]["primary"] for r in exc)
    L = ["# Overview: numbers for the methods and results", "",
         "Built from the final full-text decisions (team check of 14 December 2026). Rebuild with `python writing_notes/build_notes.py`.", "",
         "## PRISMA flow (full-text stage)", "",
         table(["Step", "Count"], [["Reports sought for retrieval", len(recs)], ["Reports not retrieved", nr],
                                   ["Reports assessed for eligibility", len(recs) - nr], ["Reports excluded", len(exc)]]
               + [[f"  {k}: {lab[k]}", ec[k]] for k in sorted(ec)] + [["Studies included", len(inc)]]), "",
         "Earlier stages (identification, deduplication, title and abstract screening) are in the repository README and `screening_bundle/`.", "",
         "## Included studies by category", "",
         table(["Category", "Feeds", "Main", "Also useful for", "Any"],
               [[f"{c} {cats[c]['name']}", RQ[c], sum(r["dec"]["category"] == c for r in inc), sum(c in r["dec"]["also"] for r in inc),
                 sum(r["dec"]["category"] == c or c in r["dec"]["also"] for r in inc)] for c in cats]), "",
         "## Co-occurrence of categories", "", "Each cell counts included studies tagged (main or also) with both categories.", ""]
    tagged = [{r["dec"]["category"], *r["dec"]["also"]} for r in inc]
    L += [table([""] + list(cats), [[a] + [sum(a in t and b in t for t in tagged) for b in cats] for a in cats]), ""]
    years = sorted({r["year"] for r in inc})
    L += ["## Publication year by main category", "",
          table(["Year"] + list(cats) + ["All"], [[y] + [sum(r["year"] == y and r["dec"]["category"] == c for r in inc) for c in cats]
                                                 + [sum(r["year"] == y for r in inc)] for y in years]), ""]
    L += ["## Model family by period", "", "Hand-assigned primary family (`study_tags.csv`).", "",
          table(["Model family", "2018-2021", "2022-2023", "2024", "2025", "2026", "All"],
                [[FAMILY[f]] + [sum(r["tag"]["model_family"] == f and lo <= int(r["year"]) <= hi for r in inc)
                                for lo, hi in ((2018, 2021), (2022, 2023), (2024, 2024), (2025, 2025), (2026, 2026))]
                 + [sum(r["tag"]["model_family"] == f for r in inc)] for f in FAMILY]), ""]
    L += ["## Prediction space by main category", "",
          table(["Predicts"] + list(cats) + ["All"], [[SPACE[s]] + [sum(r["tag"]["prediction_space"] == s and r["dec"]["category"] == c for r in inc) for c in cats]
                                                     + [sum(r["tag"]["prediction_space"] == s for r in inc)] for s in SPACE]), ""]
    L += ["## Primary domain by main category", "",
          table(["Domain"] + list(cats) + ["All"], [[DOMAIN[d]] + [sum(r["tag"]["domain"] == d and r["dec"]["category"] == c for r in inc) for c in cats]
                                                   + [sum(r["tag"]["domain"] == d for r in inc)] for d in DOMAIN]), ""]
    kinds = C.Counter("Journal" if r["type"] == "JOUR" else "Conference" for r in inc)
    L += ["## Publication type", "", f"Included: {kinds['Conference']} conference papers, {kinds['Journal']} journal articles.", ""]
    (OUT / "00_overview.md").write_text("\n".join(L), encoding="utf-8")


def excluded(crit, recs):
    lab = {x["code"]: x["label"] for x in crit["exclude"]}
    exc = sorted((r for r in recs if r["dec"] and r["dec"]["decision"] == "exclude"), key=lambda r: (r["dec"]["primary"], r["key"]))
    nr = [r for r in recs if not r["dec"] or r["dec"]["decision"] == "not_retrieved"]
    L = ["# Excluded and not retrieved studies", "", "For the supplementary table of full-text exclusions. The reason is the first failed check in the fixed order (I1, I2, I6, I3, I4, I5).", "",
         table(["Cite key", "Study", "Reason", "Why"], [[f"`{r['key']}`", f"{cite(r)}, {ws(r['title'])}", f"{r['dec']['primary']} {lab[r['dec']['primary']]}", ws(r["dec"]["note"])] for r in exc]),
         "", "## Not retrieved", "", table(["Cite key", "Study", "Status"], [[f"`{r['key']}`", f"{cite(r)}, {ws(r['title'])}",
                                                                              "No full text after retrieval" if not r["dec"] else ws(r["dec"]["note"])] for r in nr]), ""]
    (OUT / "excluded_studies.md").write_text("\n".join(L), encoding="utf-8")


def included_csv(recs, cats):
    cols = ["cite_key", "corpus_id", "year", "first_author", "title", "venue", "type", "doi", "category", "also", "model_family",
            "prediction_space", "domain", "environments", "summary", "note", "screened_by"]
    with (OUT / "included_studies.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in sorted((r for r in recs if r["dec"] and r["dec"]["decision"] == "include"), key=lambda r: r["key"]):
            d, t = r["dec"], r["tag"]
            w.writerow([r["key"], r["id"], r["year"], r["authors"][0] if r["authors"] else "", r["title"], r["venue"], r["type"], r["doi"],
                        d["category"], ";".join(d["also"]), FAMILY[t["model_family"]], SPACE[t["prediction_space"]], DOMAIN[t["domain"]],
                        t["environments"], ws(d["summary"]), ws(d["note"]), d["owner"]])


def bib(recs):
    esc = lambda s: re.sub(r"([&%#_$])", r"\\\1", ws(s))
    out = []
    for r in sorted((r for r in recs if r["dec"] and r["dec"]["decision"] in ("include", "exclude")), key=lambda r: r["key"]):
        jour = r["type"] == "JOUR"
        f = {"author": " and ".join(r["authors"]) or "[authors missing in corpus]", "title": "{" + esc(r["title"]) + "}",
             ("journal" if jour else "booktitle"): esc(r["venue"]), "year": r["year"], "volume": r["volume"], "number": r["issue"],
             "pages": f"{r['start_page']}--{r['end_page']}" if r["start_page"] and r["end_page"] else r["start_page"],
             "publisher": esc(r["publisher"]), "doi": r["doi"], "note": f"Corpus {r['id']}, {r['dec']['decision']}d at full text"}
        out.append(f"@{'article' if jour else 'inproceedings'}{{{r['key']},\n" + ",\n".join(f"  {k} = {{{v}}}" for k, v in f.items() if v) + "\n}\n")
    (OUT / "references.bib").write_text("\n".join(out), encoding="utf-8")


def main():
    corpus, crit, recs = load()
    cats = {c["code"]: c for c in crit["categories"]}
    inc = [r for r in recs if r["dec"] and r["dec"]["decision"] == "include"]
    missing = [r["id"] for r in inc if not r["tag"]]
    assert not missing, f"add these to study_tags.csv: {missing}"
    for c in cats:
        write_category(c, recs, cats)
    overview(corpus, crit, recs, cats)
    excluded(crit, recs)
    included_csv(recs, cats)
    bib(recs)
    print(f"{len(inc)} included studies written to {OUT}")


if __name__ == "__main__":
    main()
