"""Tests of the scoring script (after review ANS-296).  Writes out/tests/*.csv, out/tests/*.txt and prints a
summary; exits non-zero if an expectation fails.

usage: python3 run_tests.py DATA_DIR OUTPUTS_DIR
  DATA_DIR    : folder with m1_scores.csv and m1_final.csv (2017-2025)
  OUTPUTS_DIR : folder with cycles_year.csv, weights_year.csv, final_year.csv, leave_one_out.csv
"""
import os
import subprocess
import sys

D, O = sys.argv[1], sys.argv[2]
T = "out/tests"
os.makedirs(T, exist_ok=True)
FROZEN = "frozen_prereg.json"
fails = []


def run(name, args):
    r = subprocess.run([sys.executable, "score_prereg.py", FROZEN] + args, capture_output=True, text=True)
    txt = r.stdout + (("\nSTDERR:\n" + r.stderr) if r.stderr else "")
    open(f"{T}/{name}.txt", "w").write(txt)
    return r.returncode, txt


def expect(name, cond, what):
    print(f"{'ok  ' if cond else 'FAIL'} {name}: {what}")
    if not cond:
        fails.append(name)


def write_scores(name, rows, year=2099):
    with open(f"{T}/{name}.csv", "w") as f:
        f.write("year,order,act,judge,score\n")
        for j, row in enumerate(rows):
            for k, v in enumerate(row):
                f.write(f"{year},{k + 1},A{k + 1},J{j + 1},{v}\n")
    return f"{T}/{name}.csv"


def write_final(name, votes, year=2099):
    """votes: dict running position -> list of judge indices voting for it"""
    with open(f"{T}/{name}_final.csv", "w") as f:
        f.write("year,final_order,act,judge,vote\n")
        voters = sorted({j for js in votes.values() for j in js} | set(range(9)))
        for i, (pos, js) in enumerate(sorted(votes.items())):
            for j in voters:
                f.write(f"{year},{i + 1},A{pos},J{j + 1},{int(j in js)}\n")
    return f"{T}/{name}_final.csv"


# 1. the nine past contests against the data outputs (13 values each)
for y in range(2017, 2026):
    rc, txt = run(f"past_{y}", [f"{D}/m1_scores.csv", str(y), f"{D}/m1_final.csv", "--check-against", O])
    n_match = txt.count(": match")
    expect(f"past_{y}", rc == 0 and n_match == 13 and "MISMATCH" not in txt, f"{n_match} of 13 match")

# 2. reviewer's counterexample: positions 3-5 equal totals with cyclic majorities (3,3,3)
A = [95, 94, 92, 91, 90, 85, 84, 83, 82, 81]
B = [95, 94, 90, 92, 91, 85, 84, 83, 82, 81]
C = [95, 94, 91, 90, 92, 85, 84, 83, 82, 81]
f = write_scores("tie_cycle", [A, B, C] * 3)
rc, txt = run("tie_cycle", [f, "2099"])
voids = [l.split("|")[1].strip() for l in txt.splitlines() if "| VOID |" in l]
# the three possible advancing sets {1,2,x}, x = 3, 4, 5, are images of one another under the cyclic symmetry of
# the rows, so W of the finalists, the radius and the leave-one-out count are the same for all three (not VOID);
# the running positions of the finalists and the order inside the tied group are not
expect("tie_cycle", rc == 0 and "advancing set not fixed" in txt
       and {"early_finalists", "mean_finalist_position", "reversed_pairs"} <= set(voids),
       f"VOID: {voids}")
# the same with published finalists 1, 2, 4: finalist quantities defined, Q13 depends on the order of 3-5
fz = write_final("tie_cycle_pub", {1: [0, 1, 2, 3, 4], 2: [5, 6], 4: [7, 8]})
rc, txt = run("tie_cycle_published", [f, "2099", fz])
voids = [l.split("|")[1].strip() for l in txt.splitlines() if "| VOID |" in l]
expect("tie_cycle_published", rc == 0 and "early_finalists" not in voids, f"VOID: {voids}")

# 3. reviewer's counterexample: Q17 = 0 (identical third and fourth score vectors)
f = write_scores("q17_zero", [[99, 98, 97, 97, 96, 95, 94, 93, 92, 91]] * 9)
rc, txt = run("q17_zero", [f, "2099"])
expect("q17_zero", rc == 0 and '"sets_delta1": 0' in txt and "| sets_delta1 | 0 |" in txt,
       "sets_delta1 = 0, scored in category '0-1'")

# 4. reviewer's counterexample: identical rows 99..90, published finalists at positions 4, 5, 6 -> radius 99
f = write_scores("radius_none", [[99, 98, 97, 96, 95, 94, 93, 92, 91, 90]] * 9)
fz = write_final("radius_none", {4: [0, 1, 2], 5: [3, 4, 5], 6: [6, 7, 8]})
rc, txt = run("radius_none", [f, "2099", fz])
expect("radius_none", rc == 0 and "| radius | 99 |" in txt and '"radius_exact": ""' in txt,
       "radius recorded as 99 (no tie on the simplex)")
expect("radius_none_places", "places 4;5;6" in txt, "actual first-round places 4, 5, 6 kept")

# 5. reviewer's counterexample: votes (3,3,3), place 3 announced as winner
rows = [[99, 97, 95, 93, 92, 91, 90, 89, 88, 87]] * 9
f = write_scores("vote_override", rows)
fz = write_final("vote_override", {1: [0, 1, 2], 2: [3, 4, 5], 3: [6, 7, 8]})
rc, txt = run("vote_override", [f, "2099", fz, "--winner", "3"])
expect("vote_override", rc == 0 and "| winner_place | 3 |" in txt and "| winner_is_first | 0 |" in txt
       and "| vote_margin | 0 |" in txt, "winner place 3, margin 0")
rc, txt = run("vote_no_override", [f, "2099", fz])
expect("vote_no_override", rc == 0 and "| winner_place | 1 |" in txt, "without override the rule gives place 1")

# 6. eight voters, unanimous: (U) VOID, no error (margin 8)
fz = f"{T}/eight_voters_final.csv"
with open(fz, "w") as g:
    g.write("year,final_order,act,judge,vote\n")
    for i, pos in enumerate((1, 2, 3)):
        for j in range(8):
            g.write(f"2099,{i + 1},A{pos},J{j + 1},{int(pos == 1)}\n")
rc, txt = run("eight_voters", [f, "2099", fz])
expect("eight_voters", rc == 0 and "U VOID" in txt and "| vote_margin | 8 |" in txt, "(U) VOID, (E) scored")

# 7. every judge ties every act: W undefined -> VOID, totals finite
f = write_scores("w_degenerate", [[90] * 10] * 9)
rc, txt = run("w_degenerate", [f, "2099"])
expect("w_degenerate", rc == 0 and "| W_all | VOID |" in txt and "nan" not in txt.split("## Totals")[1].split("##")[0],
       "W VOID, no NaN in totals")

# 8. input checks
rowsf = open(write_scores("missing_cell", rows)).read().splitlines()
open(f"{T}/missing_cell.csv", "w").write("\n".join(rowsf[:-1]) + "\n")
rc, txt = run("missing_cell", [f"{T}/missing_cell.csv", "2099"])
expect("missing_cell", rc == 2 and "missing score cells" in txt, "stops with an input error")
open(f"{T}/duplicate_cell.csv", "w").write("\n".join(rowsf + [rowsf[-1]]) + "\n")
rc, txt = run("duplicate_cell", [f"{T}/duplicate_cell.csv", "2099"])
expect("duplicate_cell", rc == 2 and "duplicated" in txt, "stops with an input error")
fz = write_final("two_votes", {1: [0, 1, 2, 3], 2: [3, 4, 5], 3: [6, 7, 8]})
rc, txt = run("two_votes", [write_scores("two_votes", rows), "2099", fz])
expect("two_votes", rc == 0 and "| winner_is_first | VOID |" in txt, "a voter with two votes: final quantities VOID")

print("all tests passed" if not fails else f"FAILED: {fails}")
sys.exit(1 if fails else 0)
