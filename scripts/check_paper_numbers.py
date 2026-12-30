"""Re-derive the headline numbers of both paper versions from results/ and data/.

    python scripts/check_paper_numbers.py        (a second or two; also run by the test suite)

For each number the script computes the value from the result files, formats it the way the paper
prints it, and checks that this exact text occurs in the named part of paper/paper.tex and of
paper/rnaas.tex. It fails (exit code 1) if a derived value is not found, so a result file and the
text cannot drift apart silently. It checks the headline numbers only; the full ledger of every
number in the paper is paper/notes.md.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
CAND = ["R1_interior_max", "R2_local_max", "R3_high_state", "R4_cycle_max"]


def pct(x):
    return f"{round(100 * x):d}"


def derive():
    """All headline numbers, as the strings printed in the papers."""
    a7 = pd.read_csv(ROOT / "data/penil_tableA7.csv")
    t3 = pd.read_csv(ROOT / "data/penil_table3_predictions.csv")
    q0 = pd.read_csv(R / "q0_kappa.csv").set_index("rule")
    n1 = pd.read_csv(R / "partB_n1.csv")
    prim = n1[n1.cell == "primary-grid"].set_index("rule").loc[CAND]
    grid20 = n1[n1.rule != "R0_as_printed"]
    n2 = pd.read_csv(R / "partB_n2.csv")
    n2 = n2[n2.rule.isin(CAND)]
    pw = pd.read_csv(R / "power.csv")
    x1 = json.loads((R / "exploratory_X1.json").read_text())
    rc = json.loads((R / "referee_checks.json").read_text())["P1_power"]
    half = pw[pw.amplitude_sd == 0.5].power
    real7 = rc["realistic | periodic 7/30 | a=0.5"].values()
    real7_2 = rc["realistic | periodic 7/30 | a=2.0"].values()
    excess = prim.H_obs - prim.H_null_mean
    pg = a7[a7.source == "PG 1553+113"].supported
    d = dict(
        n_forecasts=str(len(a7)), n_supported=str(int(a7.supported.sum())),
        pct_supported=pct(a7.supported.mean()), n_sources=str(a7.source.nunique()),
        n_misses=str(int((1 - a7.supported).sum())),
        kappa_best=f"{q0.loc[CAND, 'kappa'].max():.2f}",
        chance_lo=pct(prim.H_null_mean.min()), chance_hi=pct(prim.H_null_mean.max()),
        excess_lo=pct(excess.min()), excess_hi=pct(excess.max()),
        pn1_lo=f"{prim.p_N1.min():.2f}", pn1_hi=f"{prim.p_N1.max():.2f}",
        pn2_lo=f"{n2.p_N2.min():.2f}", pn2_hi=f"{n2.p_N2.max():.2f}",
        p20_min=f"{grid20.p_N1.min():.3f}", n_grid=str(len(grid20)),
        power_lo=pct(half.min()), power_hi=pct(half.max()),
        real7_lo=pct(min(real7)), real7_hi=pct(max(real7)), real7_a2_hi=pct(max(real7_2)),
        x1_kappa=f"{x1['kappa']:.2f}", x1_chance=pct(x1["N1_mean"]),
        n_new=str(len(t3)), n_final=str(t3.source.nunique()),
        pg_hits=str(int(pg.sum())), pg_n=str(len(pg)),
    )
    assert d["pg_hits"] == d["pg_n"] == "3"
    return d


def part(tex, start, end):
    return tex[tex.index(start):tex.index(end)]


def checks(d):
    """(file, part, label, regular expression built from the derived values)."""
    num = dict(d)
    full, rn = "paper.tex", "rnaas.tex"
    both_abs = [
        ("19 of 59 (32%)", rf"{num['n_supported']} of {num['n_forecasts']} \({num['pct_supported']}\\%\)"),
        ("30 sources", rf"same {num['n_sources']} sources"),
        ("best kappa", rf"\\kappa\s*=\s*{num['kappa_best']}"),
        ("chance rates", rf"{num['chance_lo']}\\%--{num['chance_hi']}\\%"),
        ("excess in points", rf"{num['excess_lo']}--{num['excess_hi']} (percentage )?points"),
        ("N1 p range", rf"p\s*=\s*{num['pn1_lo']}\$--{num['pn1_hi']}"),
        ("N2 p range", rf"p\s*=\s*{num['pn2_lo']}\$--{num['pn2_hi']}"),
        ("power, all periodic", rf"{num['power_lo']}\\%--{num['power_hi']}\\%"),
        ("power, 7 periodic, imperfect", rf"{num['real7_lo']}\\%--{num['real7_hi']}\\%"),
    ]
    out = [(rn, "abstract", lab, pat) for lab, pat in both_abs]
    out += [
        (full, "abstract", "19 hits in 59 (32%)", rf"{num['n_supported']} hits in {num['n_forecasts']} forecasts \({num['pct_supported']}\\%\)"),
        (full, "abstract", "30 blazars", rf"for {num['n_sources']} blazars"),
        (full, "abstract", "best kappa", rf"\\kappa\s*=\s*{num['kappa_best']}"),
        (full, "abstract", "chance rates", rf"{num['chance_lo']}\\% to {num['chance_hi']}\\%"),
        (full, "abstract", "excess in points", rf"{num['excess_lo']} to {num['excess_hi']} percentage points"),
        (full, "abstract", "N1 p range", rf"p\s*=\s*{num['pn1_lo']}\$--{num['pn1_hi']}"),
        (full, "abstract", "N2 p range", rf"p\s*=\s*{num['pn2_lo']}\$--{num['pn2_hi']}"),
        (full, "abstract", "power, all periodic", rf"{num['power_lo']}\\%--{num['power_hi']}\\%"),
        (full, "abstract", "power, 7 periodic, imperfect", rf"{num['real7_lo']}\\%--{num['real7_hi']}\\%"),
        (full, "body", "40 misses", rf"lists {num['n_misses']} misses"),
        (full, "body", "smallest of 20 N1 p", rf"all {num['n_grid']} planned N1 tests, \$p\$ ranged from {num['p20_min']}"),
        (full, "body", "7 periodic, a = 2", rf"at most {num['real7_a2_hi']}\\%"),
        (full, "body", "X1 kappa", rf"\\kappa\s*=\s*{num['x1_kappa']}"),
        (full, "body", "X1 chance rate", rf"chance rate is {num['x1_chance']}\\%"),
        (full, "body", "8 sources, 13 new forecasts", rf"registered a test of the first predicted peak in all {num['n_new']} cases"),
        (full, "conclusions", "chance range", rf"{num['chance_lo']}\\% to {num['chance_hi']}\\%"),
        (full, "conclusions", "32% hit rate", rf"A {num['pct_supported']}\\% hit rate"),
        (full, "conclusions", "13 new forecasts", rf"the {num['n_new']} new forecasts"),
        (rn, "conclusions", "32% hit rate", rf"A {num['pct_supported']}\\% hit rate"),
        (rn, "conclusions", "chance range", rf"{num['chance_lo']}\\%--{num['chance_hi']}\\%"),
        (rn, "conclusions", "X1 chance", rf"{num['x1_chance']}\\% under the best-agreeing rule"),
        (rn, "conclusions", "PG 1553+113 three of three", r"three of three forecasts"),
        (rn, "conclusions", "eight final candidates", r"eight final candidates"),
        (rn, "conclusions", "13 new forecasts", rf"the {num['n_new']} new forecasts"),
    ]
    assert num["n_final"] == "8" and num["pg_n"] == "3"
    return out


def main(verbose=True):
    d = derive()
    tex = {f: (ROOT / "paper" / f).read_text() for f in ("paper.tex", "rnaas.tex")}
    parts = {
        ("paper.tex", "abstract"): part(tex["paper.tex"], r"\begin{abstract}", r"\end{abstract}"),
        ("paper.tex", "body"): part(tex["paper.tex"], r"\section{Introduction}", r"\section{Conclusions}"),
        ("paper.tex", "conclusions"): part(tex["paper.tex"], r"\section{Conclusions}", r"\begin{acknowledgments}"),
        ("rnaas.tex", "abstract"): part(tex["rnaas.tex"], r"\begin{abstract}", r"\end{abstract}"),
        ("rnaas.tex", "conclusions"): part(tex["rnaas.tex"], r"\section{What this does and does not show}",
                                           r"\begin{acknowledgments}"),
    }
    bad = []
    for f, p, lab, pat in checks(d):
        ok = re.search(pat, parts[(f, p)]) is not None
        if verbose:
            print(f"{'ok  ' if ok else 'FAIL'} {f:10s} {p:12s} {lab:32s} /{pat}/")
        if not ok:
            bad.append((f, p, lab, pat))
    if verbose:
        print(f"{len(bad)} failures; derived values: {d}")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
