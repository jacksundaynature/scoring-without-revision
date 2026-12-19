"""Score the frozen predictions (frozen_prereg.json) against one contest.

usage: python3 score_prereg.py FROZEN.json SCORES_CSV YEAR [FINAL_CSV] [options]
  SCORES_CSV : rows in the format of m1_scores.csv (year,order,act,judge,score), one row per judge and act
  FINAL_CSV  : rows in the format of m1_final.csv (year,final_order,act,judge,vote), one row per judge and
               finalist, vote 0 or 1; optional
  --winner POS            : running position (1..n) of the announced winner, overriding the tie rule
  --published-order P,... : running positions in the published first-round place order (best first); fixes
                            every place (optional; otherwise all orders admissible under the rule are used)
  --check-against DIR     : compare with cycles_year.csv, weights_year.csv, final_year.csv and
                            leave_one_out.csv in DIR (past years; a test of this script)

Rules fixed before the contest (paper, Section 4):
  continuous quantity : hit = value inside the central 90% interval [q05, q95] of the forecast;
                        interval score IS = (u - l) + 20 (l - y)+ + 20 (y - u)+;
                        QS = 2 * mean over the 199 frozen levels a of the pinball loss rho_a(y - q_a): a
                        finite-grid average quantile score, an approximation to the CRPS.
  discrete quantity   : hit = category inside the frozen 90% set; log score = -ln p(category); a category of
                        frozen probability 0 has log score +infinity (only (U) has such categories).
  comparison          : (E) - (M) of the summed QS, IS and log score (positive = the model scored better);
                        final vote: (U) - (E) of the summed log score (positive = (E) better).
  overall             : number of hits among the first-round quantities scored, against the 5% lower point of
                        the hits' distribution if they were independent (a rough guide only).
Exceptions (decided in advance; paper, Section 4):
  (a) judges != 9 or acts != 10: (M) printed but VOID; (E) scored.
  (b) places: total, then the judges' majority inside a group of equal totals (qty.observed);
      published finalists and a published place order are authoritative; any quantity that differs between
      the admissible orders agreeing with the published information is VOID.
  (c) scores: those confirmable on the official site, otherwise in major news reports, by 2026-12-21 23:59 JST
      (the day after the broadcast), including corrections made by then; later corrections are not used.
      The input file is kept with its SHA-256.
  (d) final vote: an announced winner is given with --winner; F1-F4 are defined with it and with the actual
      first-round places of the finalists.  (E) needs three finalists and one vote per voter; (U) in addition
      exactly nine voters.  Otherwise VOID.  A negative margin (announced winner with fewer votes) is VOID.
  (e) radius with no tie anywhere on the weight simplex: recorded as 99.
  (f) W with every judge tying every act concerned: VOID.
"""
import csv
import hashlib
import json
import math
import sys
from fractions import Fraction as Fr

import numpy as np

import load_data
import qty


def poisson_binomial_lower(ps, alpha=0.05):
    """Largest k with P(X < k) <= alpha, X = number of hits if independent with probabilities ps (as freeze.py)."""
    dist = np.zeros(len(ps) + 1); dist[0] = 1.0
    for p in ps:
        dist[1:] = dist[1:] * (1 - p) + dist[:-1] * p
        dist[0] *= (1 - p)
    cdf = np.cumsum(dist)
    k = 0
    while k + 1 <= len(ps) and cdf[k] <= alpha:
        k += 1
    return k, dist


def grid_qs(levels, qs, y):
    levels = np.asarray(levels); qs = np.asarray(qs)
    pin = np.where(y >= qs, levels * (y - qs), (1 - levels) * (qs - y))
    return float(2 * pin.mean())


def interval_score(l, u, y, alpha=0.1):
    return float((u - l) + (2 / alpha) * max(l - y, 0) + (2 / alpha) * max(y - u, 0))


def to_cat(F, name, v):
    lo, hi = F["support"][name]
    return int(min(max(v, lo), hi))


def score_one(F, fc, name, y):
    if fc["kind"] == "continuous":
        l, u = fc["i90"]
        return dict(hit=int(l <= y <= u), qs=grid_qs(F["levels"], fc["quantiles"], y), IS=interval_score(l, u, y))
    c = to_cat(F, name, y)
    p = fc["probs"][str(c)]
    s = fc["set90"]
    hit = (c in s) if name == "condorcet" else (s[0] <= c <= s[1])
    return dict(hit=int(hit), logscore=(float(-math.log(p)) if p > 0 else math.inf), p=float(p))


def compute(scores_csv, year, final_csv, winner_pos=None, published_order=None):
    c = load_data.read_contest(scores_csv, year, final_csv)
    s = c["s"]
    pub = [p - 1 for p in published_order] if published_order else None
    q, allplaces, notes = qty.observed(s, c["finalists"], pub)
    fv, fnotes = None, []
    if c.get("final_votes"):
        chk = c["final_check"]
        fin = c["finalists"]
        okE = chk["n_finalists"] == 3 and chk["one_vote_each"]
        okU = okE and chk["voters"] == 9 and chk["total_votes"] == 9
        places = {a: allplaces[a] for a in fin}
        if not okE:
            fnotes.append(f"final file: {chk['n_finalists']} finalists, one vote each: {chk['one_vote_each']}: "
                          "final-vote quantities VOID for (E) and (U)")
        if not okU:
            fnotes.append(f"final vote not nine single votes among three finalists ({chk['voters']} voters, "
                          f"{chk['total_votes']} votes): (U) VOID")
        known = all(places[a] is not None for a in fin)
        byplace = sorted(fin, key=lambda a: (places[a] if places[a] is not None else 99, a))
        v = [c["final_votes"][a] for a in byplace]
        win = None
        if winner_pos is not None:
            if winner_pos - 1 not in fin:
                raise load_data.InputError("--winner is not a finalist")
            win = byplace.index(winner_pos - 1)
        pl = [places[a] for a in byplace]
        if known:
            fv = qty.final_vote(v, pl, win)
        else:
            fv = qty.final_vote(v, [i + 1 for i in range(len(v))], win)
            # F1 and F2 depend on unresolved places only if the winner's place is unknown
            wa = byplace[win if win is not None else max(range(len(v)), key=lambda i: (v[i], -i))]
            if places[wa] is None:
                fv["winner_is_first"] = fv["winner_place"] = None
                fnotes.append("winner's first-round place unresolved: F1, F2 VOID")
            else:
                fv["winner_place"] = places[wa]; fv["winner_is_first"] = int(places[wa] == 1)
            if win is None:
                fnotes.append("finalists' places unresolved and no announced winner given: the vote tie rule used "
                              "the running order among unresolved places")
        if fv["vote_margin"] is None:
            fnotes.append("announced winner has fewer votes than another finalist: F4 VOID")
        fv["votes_by_place"] = v
        fv["places"] = pl
        fv["valid_E"], fv["valid_U"] = okE, okU
    return c, q, fv, notes + fnotes


def check_against(d, year, q, fv, J):
    """Compare with the outputs of the data sections (past years).  Returns list of (field, ours, theirs, ok)."""
    rows = []
    cy = {r["year"]: r for r in csv.DictReader(open(f"{d}/cycles_year.csv", encoding="utf-8"))}[str(year)]
    wy = {(r["contest"], r["region"]): r for r in csv.DictReader(open(f"{d}/weights_year.csv", encoding="utf-8"))}[(str(year), "1")]
    fy = {r["year"]: r for r in csv.DictReader(open(f"{d}/final_year.csv", encoding="utf-8"))}[str(year)]
    lo = [r for r in csv.DictReader(open(f"{d}/leave_one_out.csv", encoding="utf-8")) if r["year"] == str(year)]
    cwp = cy["condorcet_winner_place"]
    their_cond = 0 if cwp == "" else (1 if cwp == "1" else 2)
    pairs = [("strict_cycles", q["strict_cycles"], int(cy["strict_cycles"])),
             ("draw_cycles", q["draw_cycles"], int(cy["cycles_with_draws"])),
             ("condorcet", q["condorcet"], their_cond),
             ("reversed_pairs", q["reversed_pairs"], int(cy["pairs_total_vs_majority_reversed"])),
             ("radius", q["radius_exact"], wy["radius"]),
             ("sets_delta1", q["sets_delta1"], int(wy["sets_strict"])),
             ("W_finalists", round(q["W_finalists"], 4), round(float(fy["kendall_W"]), 4)),
             ("loo_changes", q["loo_changes"], sum(r["topK_change"] == "変わる" for r in lo)),
             ("loo_judges_listed", J, len(lo))]
    if fv:
        vb = [int(x) for x in fy["votes_by_place"].split(";")]
        pairs += [("votes_by_place", fv["votes_by_place"], vb),
                  ("winner_place", fv["winner_place"], int(fy["winner_first_round_place"])),
                  ("unanimous", fv["unanimous"], int(fy["unanimous"])),
                  ("vote_margin", fv["vote_margin"], int(fy["margin_votes"]))]
    for name, a, b in pairs:
        try:
            ok = (Fr(a) == Fr(b)) if name == "radius" else (a == b)
        except (TypeError, ValueError):
            ok = False
        rows.append((name, a, b, ok))
    return rows


def fmt(x):
    return "inf" if x == math.inf else f"{x:.4f}"


def main():
    args = sys.argv[1:]
    opts = {}
    for flag in ("--check-against", "--winner", "--published-order"):
        if flag in args:
            i = args.index(flag); opts[flag] = args[i + 1]; args = args[:i] + args[i + 2:]
    F = json.load(open(args[0]))
    scores_csv, year = args[1], int(args[2])
    final_csv = args[3] if len(args) > 3 else None
    winner = int(opts["--winner"]) if "--winner" in opts else None
    pub = [int(x) for x in opts["--published-order"].split(",")] if "--published-order" in opts else None
    try:
        c, q, fv, notes = compute(scores_csv, year, final_csv, winner, pub)
    except load_data.InputError as e:
        print(f"INPUT ERROR: {e}")
        sys.exit(2)
    void_M = c["J"] != F["contest"]["J"] or c["n"] != F["contest"]["n"]
    if void_M:
        notes.append(f"contest has {c['J']} judges and {c['n']} acts; model forecasts were for "
                     f"{F['contest']['J']} and {F['contest']['n']}: (M) scores VOID (printed for reference)")
    print(f"# Scoring of {year}: {c['J']} judges, {c['n']} acts")
    for f in [scores_csv] + ([final_csv] if final_csv else []):
        print(f"input sha256 {hashlib.sha256(open(f, 'rb').read()).hexdigest()}  ({'scores' if f == scores_csv else 'final'})")
    if winner:
        print(f"announced winner given: running position {winner}")
    for nte in notes:
        print("NOTE:", nte)
    tot = {s: dict(hits=0, m=0, qs=0.0, IS=0.0, log=0.0, cov=[]) for s in ("base", "anchor", "E")}
    print("\n| quantity | value | base: 90% | hit | score | anchor: 90% | hit | score | E: 90% | hit | score |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for name in qty.FIRST_ROUND:
        y = q[name]
        if y is None:
            print(f"| {name} | VOID | | | | | | | | | |"); continue
        if name == "radius" and (y != y):
            y = F["radius_none_value"]
        cells = []
        for src in ("base", "anchor", "E"):
            fc = (F["model"][src] if src != "E" else F["empirical"])["quantities"][name]
            r = score_one(F, fc, name, y)
            t = tot[src]; t["hits"] += r["hit"]; t["m"] += 1; t["cov"].append(fc["coverage90"])
            if fc["kind"] == "continuous":
                t["qs"] += r["qs"]; t["IS"] += r["IS"]
                rng = f"[{fc['i90'][0]:.4g}, {fc['i90'][1]:.4g}]"
                sc = f"QS {r['qs']:.4g}, IS {r['IS']:.4g}"
            else:
                t["log"] += r["logscore"]
                rng = "{" + ",".join(map(str, fc["set90"])) + "}" if name == "condorcet" else f"[{fc['set90'][0]}, {fc['set90'][1]}]"
                sc = f"-ln p {fmt(r['logscore'])}"
            cells += [rng, "yes" if r["hit"] else "no", sc]
        val = f"{y:.4g}" if isinstance(y, float) else str(y)
        print(f"| {name} | {val} | " + " | ".join(cells) + " |")
    print("\n## Totals over the first-round quantities scored (lower QS / IS / log score = better)")
    for src, t in tot.items():
        k5, _ = poisson_binomial_lower(t["cov"])      # over the quantities actually scored (VOID ones left out)
        extra = (f"; expected hits {sum(t['cov']):.2f}; fewer than {k5} hits would be below "
                 f"the 5% point under independence (rough guide)")
        if void_M and src != "E":
            extra += " [VOID]"
        print(f"{src}: hits {t['hits']}/{t['m']}; sum QS {t['qs']:.4f}; sum IS {t['IS']:.4f}; "
              f"sum log score {fmt(t['log'])}{extra}")
    for src in ("base", "anchor"):
        print(f"(E) - (M:{src}): QS {tot['E']['qs'] - tot[src]['qs']:+.4f}, IS {tot['E']['IS'] - tot[src]['IS']:+.4f}, "
              f"log {tot['E']['log'] - tot[src]['log']:+.4f}  (positive = model better)")
    if fv:
        print("\n## Final vote (votes by first-round place: " + ";".join(map(str, fv["votes_by_place"]))
              + "; places " + ";".join(str(p) for p in fv["places"]) + ")")
        print("| quantity | value | E: 90% set | hit | p | -ln p | U: 90% set | hit | p | -ln p |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        sE = sU = 0.0
        hE = hU = 0
        for name in qty.FINAL:
            y = fv[name]
            if y is None or not fv["valid_E"]:
                print(f"| {name} | VOID | | | | | | | | |"); continue
            fE = F["empirical"]["quantities"][name]
            rE = score_one(F, fE, name, y)
            sE += rE["logscore"]; hE += rE["hit"]
            cells = [f"[{fE['set90'][0]}, {fE['set90'][1]}]", "yes" if rE["hit"] else "no", f"{rE['p']:.4f}", fmt(rE["logscore"])]
            if fv["valid_U"]:
                fU = F["uniform"]["quantities"][name]
                rU = score_one(F, fU, name, y)
                sU += rU["logscore"]; hU += rU["hit"]
                cells += [f"[{fU['set90'][0]}, {fU['set90'][1]}]", "yes" if rU["hit"] else "no", f"{rU['p']:.4f}", fmt(rU["logscore"])]
            else:
                cells += ["VOID", "", "", ""]
            print(f"| {name} | {y} | " + " | ".join(cells) + " |")
        print(f"E: hits {hE}; sum log score {fmt(sE)}" + (f"; U: hits {hU}; sum log score {fmt(sU)}; (U) - (E) "
              f"{fmt(sU - sE) if sU != math.inf else 'inf'} (positive = E better)" if fv["valid_U"] else "; U VOID"))
    if "--check-against" in opts:
        print("\n## Check against existing outputs")
        rows = check_against(opts["--check-against"], year, q, fv, c["J"])
        for name, a, b, ok in rows:
            print(f"{name}: computed {a}, existing {b}: {'match' if ok else 'MISMATCH'}")
        print("all match" if all(r[3] for r in rows) else "MISMATCHES FOUND")
    print("\n## All computed values")
    print(json.dumps(q, default=str))
    if fv:
        print(json.dumps(fv, default=str))


if __name__ == "__main__":
    main()
