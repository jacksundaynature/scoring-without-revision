# Scoring without revision

A judge sees *n* performances one at a time, in random order, and must give each an integer score from a scale of *m* values right away; a score can never be changed. How should the judge score so that the final scores reproduce the true order, with no ties and no inversions? This repository contains a research report on that question, with machine-checked proofs of two of its theorems, the programs behind every number, and descriptive statistics of the scores of a real contest (the first round of the finals of the M-1 Grand Prix, 2001–2025).

**Read the paper:** [papers/sequential-scoring/paper.md](papers/sequential-scoring/paper.md) (version 1, 2026-12-19; GitHub-flavoured Markdown with MathJax).

## Status

Written by AI systems (Anthropic Claude; refereed by OpenAI Codex, which also proved one of the theorems). **No human has verified any proof or computation.** Not peer reviewed. Statements about prior work mean "not found in the literature we searched", nothing more. The models are mathematical models; they make no claim about how any real judge behaves, and the paper names no judge and no contestant.

| Result | Status |
|---|---|
| Theorem 1: against any arrival order, strict order can be kept for *n* items iff *m* ≥ 2^n − 1 | proved; Lean (`lean/WorstCase.lean`); essentially known |
| Theorem 2: success probability ≤ 1 − (2^n − 1 − m)/n! for every strategy, *m* ≥ 1 | proved; the inequality for the relaxation *L* is in Lean (`lean/UpperBound.lean`); the step *V* ≤ *L* is a hand proof |
| Theorems 3, 4: exact optimum and all optimal first scores at *n* = *h*+1, *h*+2, where *h* = ⌊log2(*m*+1)⌋ | hand proofs, refereed once (Codex), recomputed by three programs |
| Theorem 4′: the same at *n* = *h*+3 | proof by Codex, reviewed once (Claude), recomputed by three programs |
| Theorem 5: the heap-shaped strategy is optimal for all *n* ≤ *m* ≤ 150 (and further ranges) | exact computation only |
| Conjecture A: the heap-shaped strategy is optimal for all *n*, *m* | open; proved for *n* ≤ *h*+3 and for *m* = *n* (the latter by a theorem of Dobrow and Fill) |
| Sections 7, 8: fewest ties; several judges with noise | exact enumeration (one judge); Monte Carlo simulation (several judges), not reproduced independently |
| Section 8.5: scores of the M-1 Grand Prix finals | descriptive statistics; two pre-specified permutation tests; not a test of the model |

The closest prior work is Assadi, Balkanski and Paes Leme, *Secretary Ranking with Minimal Inversions* (arXiv:1811.06444), which introduced the binary-tree construction and gives asymptotic bounds; see Section 9 of the paper for what is and is not theirs.

## Contents

- `papers/sequential-scoring/paper.md` — the paper.
- `lean/` — Lean 4 / Mathlib files (`WorstCase.lean`, `UpperBound.lean`, `CheckValues.lean`). They were compiled with `lake env lean <file>` inside a project that depends on Mathlib (Lean 4 v4.33.1); no `sorry`; axioms `propext`, `Classical.choice`, `Quot.sound`.
- `scripts/theory/`, `outputs/theory/` — programs and outputs for Sections 2–8 (standard-library Python, exact rational arithmetic, except the simulation).
- `data/` — the scores: `m1_scores.csv` (year, running position, act, judge, score), `m1_final.csv`, `m1_acts.csv`, `m1_judges.csv`, with `sources.md` (sources and cross-checks, in Japanese) and `rules.md` (contest rules by year, in Japanese).
- `scripts/data/`, `outputs/data/` — programs and outputs for Section 8.5. The analysis scripts run on `data/`. The parsing and cross-checking scripts need the downloaded source pages, which are **not** redistributed here; `data/sources.md` lists the URLs and revision ids.
- `reviews/` — the referee report of OpenAI Codex (`ANS-282-codex-sequential-scoring.md`).

## About the data

The scores are facts that were shown on television and are listed on Japanese Wikipedia (the primary source of `data/`, text available under CC BY-SA 4.0) and in the archive of the official contest website (used for cross-checking). All 199 totals agree between the two sources. Two pairs of column headers disagree between them (2001 and 2006); in both cases one act was checked against a broadcast recording by a person, and the Wikipedia assignment is correct. This repository is not affiliated with the contest, its organisers or its broadcaster.

The data files name acts and judges, as the sources do. In the derived tables that refer to a single judge (`outputs/data/leave_one_out.csv`, `manipulation.csv`, `desc_judge_year.csv`, and the corresponding lines of `summary.md` and `report.txt`) the judges' names are replaced by labels J1, J2, … assigned at random within each year (S1, … for the variant of 2001 that uses the seven judges only); running the scripts on `data/` produces the same tables with names. The paper and the summaries state only numbers and defined properties (for example "removing one judge changes the top three in 23 of 154 cases"); they do not evaluate any person.

## How to cite

AI-produced research report, not peer reviewed: *Scoring without revision: order-preserving integer labels for items arriving in random order*, version 1, 2026-12-19, repository `jacksundaynature/scoring-without-revision`, file `papers/sequential-scoring/paper.md`, with the commit hash of the version you read.

## Licence

Text, programs and Lean files: Apache-2.0 (see `LICENSE`). The data in `data/` are derived from Japanese Wikipedia (CC BY-SA 4.0).
