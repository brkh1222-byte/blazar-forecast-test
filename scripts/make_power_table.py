"""Rows of Table 2 of the paper (exploratory power check P1). Regenerate with:
    python scripts/make_power_table.py
Input:  results/referee_checks.json (from scripts/referee_checks.py)
Output: paper/table2_rows.tex (read by paper.tex with \\input)

Each cell is the smallest and largest value over the rules R1-R4 of the fraction of 100
simulated samples for which the N1 test gives p < 0.05.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P1 = json.loads((ROOT / "results/referee_checks.json").read_text())["P1_power"]
LABEL = {"ideal": "Exact", "realistic": "Imperfect"}


def cell(d):
    lo, hi = min(d.values()), max(d.values())
    return f"{lo:.2f}" if lo == hi else f"{lo:.2f}--{hi:.2f}"


rows = []
for scen in ("ideal", "realistic"):
    for n in (30, 15, 7):
        cells = [cell(P1[f"{scen} | periodic {n}/30 | a={a}"]) for a in (0.5, 1.0, 2.0)]
        rows.append(f"{LABEL[scen]} & {n} & " + " & ".join(cells) + r" \\")
# the closing \hline is written here because LaTeX does not accept \hline directly after \input
(ROOT / "paper/table2_rows.tex").write_text("\n".join(rows) + "\n\\hline\n")
print("\n".join(rows))
