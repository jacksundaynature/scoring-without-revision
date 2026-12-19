# Scoring without revision

A judge sees *n* performances one at a time, in random order, and must give each an integer score from a scale of *m* values right away; a score can never be changed. How should the judge score so that the final scores reproduce the true order, with no ties and no inversions? This repository contains a research report on that question, with machine-checked proofs of two of its theorems, the programs behind every number, and descriptive statistics of the scores of a real contest (the first round of the finals of the M-1 Grand Prix, 2001–2025).

**Read the paper:** [papers/sequential-scoring/paper.md](papers/sequential-scoring/paper.md) (version 3, 2026-12-19; GitHub-flavoured Markdown with MathJax).

**Version 3 (2026-12-19)** adds §11.6–11.7 (close margins at the cut; the sequence of style types; descriptive, no clear pattern, low power) and §12.11–12.14 (a closed formula for how the effect of swapping two running positions depends on the quality gap; mechanisms by which the sequence of style types can or cannot create an order effect). Referee report: `reviews/ANS-288-codex-gap-style.md`. The per-act style labels are not published; the rule is `data/styles_rules.md`.

**Second paper (2026-12-19, published before the event):** [papers/forecast-2026/paper.md](papers/forecast-2026/paper.md) — *How predictable is a comedy contest? A pre-registered probabilistic forecast of a ten-act final from twenty-one past editions*. A probabilistic forecast of the 2026 final from past records and the running order, with its validation (the winner is not predicted better than by the uniform forecast; reaching the final three is, modestly) and a scoring rule fixed in advance. The frozen forecast is `scripts/forecast/out/frozen_f1.json`. AI-written, refereed once (`reviews/ANS-287-codex-forecast.md`), not verified by a human. It names the nine announced entrants of 2026 because a forecast must; it assesses no performer or judge.

**Third paper (2026-12-19):** [papers/selection-and-order/paper.md](papers/selection-and-order/paper.md) — *Who advances, and how robustly? Selection rules, panel designs and running orders in a model of sequential scoring, with data from a televised contest*. Part I describes published scores (the final vote against the first round; pairwise majority cycles; which sets of three acts can reach the final round under some weighting of the judges). Part II studies the model of the first paper (a vote on the last finalist place when the margin is small; allocating a fixed number of scorings among judges; running orders as vertices of the permutohedron; majority cycles as the number of judges grows; a Fourier decomposition of the running-order effect over the symmetric group). AI-written; each section refereed once (`reviews/ANS-289` to `ANS-292`), revised afterwards and not refereed again; not verified by a human. It names no judge or act and recommends no rule. Programs: `scripts/data/` (finalround.py, cycles.py, weights.py), `scripts/order/` (runoff*, alloc*), `scripts/theory/permutohedron/`, `scripts/theory/cycles/`, `scripts/theory/fourier/`.

**Fourth paper (2026-12-19, published before the event):** [papers/prereg-2026/paper.md](papers/prereg-2026/paper.md) — *Pre-registered predictions of name-free score statistics for the 2026 first round and final vote of a televised contest, from a calibrated model of sequential scoring*. Predictive distributions for 18 statistics of the first-round score table and four of the final vote, from the calibrated model and from an empirical reference, with the scoring rules and the scoring script fixed in advance. The frozen forecast is `scripts/prereg/frozen_prereg.json`; `scripts/prereg/MANIFEST.sha256` lists the SHA-256 of every file of the registration, and the commit that first contains them records the time. AI-written, refereed once before publication (`reviews/ANS-296-codex-prereg.md`), not verified by a human. It names no judge or act; it does not repeat or change the forecast of the second paper.

**Fifth paper (2026-12-19):** [papers/choice-robustness-ranking/paper.md](papers/choice-robustness-ranking/paper.md) — *Choosing, rewriting and ranking: a running-order game, robustness of score aggregation to rewritten judges, and ranking models for the scores of a televised contest*. Three questions: the equilibrium of the game in which finalists choose their slots (scripts in `scripts/theory/finalorder/`); how many arbitrarily rewritten judges an aggregation rule tolerates, as a decoding problem (`scripts/theory/robust/`); and whether the judges' rankings look like a common value plus independent noise (`scripts/data/rank/`). AI-written, each section refereed once by a second AI system (`reviews/ANS-293`, `ANS-294`, `ANS-295`), not verified by a human. The robustness results are worst-case calculations about aggregation rules, not statements about any judge.

**Sixth paper (2026-12-20):** [papers/order-incentive-limits/paper.md](papers/order-incentive-limits/paper.md) — *When the order of review changes the evaluation and reviewers anticipate the rule: limits on fair, incentive-compatible selection, an exact finite model verified in Lean, and a simulation*. Lower bounds for every mechanism and a construction (they do not match in general); exact optima in a finite model of four acts, with three theorems checked in Lean 4 (`lean/M4/`, standard axioms only, no `native_decide`); an extended finite model and a simulation of re-review formats at 10 acts and 70 scorings. Scripts and exact certificates in `scripts/theory/mech/` and `scripts/order/mech/`. AI-written, refereed twice by a second AI system (`reviews/ANS-297`, `ANS-298`), not verified by a human. Model properties only; nothing is recommended.

## Status

Written by AI systems (Anthropic Claude; refereed by OpenAI Codex, which also proved several of the theorems; four referee reports are in `reviews/`). **No human has verified any proof or computation.** Not peer reviewed. Statements about prior work mean "not found in the literature we searched", nothing more. The models are mathematical models; they make no claim about how any real judge behaves, and the paper names no judge and no contestant.

| Result | Status |
|---|---|
| Theorem 1: against any arrival order, strict order can be kept for *n* items iff *m* ≥ 2^n − 1 | proved; Lean (`lean/WorstCase.lean`); essentially known |
| Theorem 2: success probability ≤ 1 − (2^n − 1 − m)/n! for every strategy, *m* ≥ 1 | proved; the inequality for the relaxation *L* is in Lean (`lean/UpperBound.lean`); the step *V* ≤ *L* is a hand proof |
| Theorems 3, 4: exact optimum and all optimal first scores at *n* = *h*+1, *h*+2, where *h* = ⌊log2(*m*+1)⌋ | hand proofs, refereed once (Codex), recomputed by three programs |
| Theorems 4′, 4″: the same at *n* = *h*+3, *h*+4; Theorem 6.2: the case *n* = *m* − 1 | proofs by Codex, reviewed line by line (Claude), recomputed; a finite list of base cases is by computation |
| Theorem 5: the heap-shaped strategy is optimal in all computed cases (0 ≤ *n*, *m* ≤ 320 and further ranges) | exact computation only |
| Conjecture A: the heap-shaped strategy is optimal for all *n*, *m* | open; proved for *n* ≤ *h*+4, for *m* = *n* (by a theorem of Dobrow and Fill) and for *n* = *m* − 1 |
| Section 8: selecting the top *K*; worst-case threshold *m* ≥ C(*n*,*K*)+1 | hand proofs (one direction by Codex), refereed once; exact computation on a 20-value band |
| Section 9: a judge who knows the quality distribution; comparison of the two poles; optimal quantizers | hand proofs and exact computation, refereed once; one conjecture open |
| Sections 7, 10: fewest ties; several judges with noise | exact enumeration (one judge); Monte Carlo simulation (several judges), main table reproduced by the referee |
| Section 11: scores of a televised contest, 2001–2025 | descriptive statistics; two pre-specified permutation tests; not a test of the model |
| Section 12: running order, disclosure of other judges' scores, revision | simulation of a calibrated model, a few proved statements; refereed once and revised, not refereed again; compared with the same data it was calibrated on |

The closest prior work is Assadi, Balkanski and Paes Leme, *Secretary Ranking with Minimal Inversions* (arXiv:1811.06444), which introduced the binary-tree construction and gives asymptotic bounds; see Section 13 of the paper for what is and is not theirs.

## Contents

- `papers/sequential-scoring/paper.md` — the paper.
- `lean/` — Lean 4 / Mathlib files (`WorstCase.lean`, `UpperBound.lean`, `CheckValues.lean`). They were compiled with `lake env lean <file>` inside a project that depends on Mathlib (Lean 4 v4.33.1); no `sorry`; axioms `propext`, `Classical.choice`, `Quot.sound`.
- `scripts/theory/`, `outputs/theory/` — programs and outputs for Sections 2–10 (standard-library Python, exact rational arithmetic, except the simulations); subfolders `band20/`, `empirical/`, `review283/`.
- `scripts/order/` — programs and outputs for Section 12 (simulation; needs numpy).
- `data/` — the scores: `m1_scores.csv` (year, running position, act, judge, score), `m1_final.csv`, `m1_acts.csv`, `m1_judges.csv`, with `sources.md` (sources and cross-checks, in Japanese) and `rules.md` (contest rules by year, in Japanese).
- `scripts/data/`, `outputs/data/` — programs and outputs for Section 11. The analysis scripts run on `data/`. The parsing and cross-checking scripts need the downloaded source pages, which are **not** redistributed here; `data/sources.md` lists the URLs and revision ids.
- `reviews/` — the referee reports of OpenAI Codex: `ANS-282` (version 1), `ANS-283` (Conjecture A, the fourth layer), `ANS-285` (Section 12), `ANS-286` (Sections 8–9).

## About the data

The scores are facts that were shown on television and are listed on Japanese Wikipedia (the primary source of `data/`, text available under CC BY-SA 4.0) and in the archive of the official contest website (used for cross-checking). All 199 totals agree between the two sources. Two pairs of column headers disagree between them (2001 and 2006); in both cases one act was checked against a broadcast recording by a person, and the Wikipedia assignment is correct. This repository is not affiliated with the contest, its organisers or its broadcaster.

The data files name acts and judges, as the sources do. In the derived tables that refer to a single judge (`outputs/data/leave_one_out.csv`, `manipulation.csv`, `desc_judge_year.csv`, and the corresponding lines of `summary.md` and `report.txt`) the judges' names are replaced by labels J1, J2, … assigned at random within each year (S1, … for the variant of 2001 that uses the seven judges only); running the scripts on `data/` produces the same tables with names. The paper and the summaries state only numbers and defined properties (for example "removing one judge changes the top three in 23 of 154 cases"); they do not evaluate any person. The further derived tables of version 2 that list individual judges or acts are not distributed; the scripts regenerate them from `data/`.

## How to cite

AI-produced research report, not peer reviewed: *Scoring without revision: order-preserving integer labels for items arriving in random order*, version 3, 2026-12-19, repository `jacksundaynature/scoring-without-revision`, file `papers/sequential-scoring/paper.md`, with the commit hash of the version you read.

## Licence

Text, programs and Lean files: Apache-2.0 (see `LICENSE`). The data in `data/` are derived from Japanese Wikipedia (CC BY-SA 4.0).
