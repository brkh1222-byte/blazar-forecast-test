"""Part C: score the pre-registered Table 3 forecasts of Peñil et al. (2026).

Implements preregistration/predictions_2026.md, Sections 5 and 6, with the
clarifications listed in preregistration/2026-11-25_amendment_2.md.

What the pre-registration fixes
-------------------------------
* 13 forecasts: the first predicted peak of each (source, method) row of Table 3.
* Window = predicted month (day 15) +/- 0.20 T, T = the Table 3 period.
* Each forecast is scored ONCE, when LCR data reach 3 months past its window end.
* Rule: the Part B primary rule. Part B found none (no candidate reached
  kappa >= 0.7), so all of R1-R4 are scored and no single headline p-value is claimed.
* p_i, the chance probability of forecast i, comes from the N1 null (random common
  phase shift, 10,000 draws) on that source's own light curve.
* Test: total hits against the Poisson-binomial distribution of the p_i, one-sided,
  for the primary set (5 windows that opened after the pre-registration), the full
  set (13) and a one-forecast-per-source set (phase folding, 8).

Blinding
--------
`--score` refuses to touch a forecast before its scoring date, and downloads are
truncated at that date by `lcr.fetch` before anything is saved. `--dry-run` uses
simulated light curves only and never imports the download code.

Usage
-----
    python src/score_preregistered.py --schedule      # dates only, no data
    python src/score_preregistered.py --dry-run       # simulated data only
    python src/score_preregistered.py --score         # real data; only forecasts that are due

An ADDITIONAL test (a graded template-correlation test) is implemented at the end of this file
behind the flags --dry-run-additional and --score-additional. It is a proposal
(preregistration/2026-11-29_amendment_3_DRAFT.md) and is not used by the three commands above.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import DAYS_PER_YEAR, LCR_START_MJD, PRETEST_END_MJD  # noqa: E402
from match import RULES, MatchSettings, score_source  # noqa: E402
from nulls import n1_random_phase_fast  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = RULES[1:]                       # R1..R4 (Part B found no primary rule)
PREREG_DATE = pd.Timestamp("2026-11-24")     # public commit of predictions_2026.md (6d53da4); the file says 2026-11-22
N1_DRAWS = 10_000
SEED = 20261125
MJD0 = pd.Timestamp("1858-11-17")
GRID0 = LCR_START_MJD + 16.0                 # first bin centre of the regular 30-day grid (as Part B)
PARTB_END_MJD = 61000.0                      # data the Table 3 forecasts were made from

# LCR source names. The first five were used in Part B or checked in PROPOSAL.md Sec. 5.
# PKS 0215+015 has NOT been checked against the LCR (no Part C source is downloaded
# before its scoring date); if the name is wrong, `--score` stops with a clear error.
LCR_NAME = {
    "PG 1553+113": "4FGL J1555.7+1111",
    "S5 1044+71": "4FGL J1048.4+7143",
    "OJ 014": "4FGL J0811.4+0146",
    "S4 1144+40": "4FGL J1146.9+3958",
    "87GB 164812.2+524023": "4FGL J1649.4+5235",
    "S3 0458-02": "4FGL J0501.2-0158",
    "TXS 0518+211": "4FGL J0521.7+2112",
    "PKS 0215+015": "4FGL J0217.8+0144",
}


def to_mjd(ts):
    return (pd.Timestamp(ts) - MJD0) / pd.Timedelta(days=1)


def from_mjd(mjd):
    return MJD0 + pd.Timedelta(days=float(mjd))


def build_forecasts(csv=ROOT / "data/penil_table3_predictions.csv"):
    """The 13 pre-registered forecasts with windows and scoring dates."""
    tab = pd.read_csv(csv)
    rows = []
    for _, r in tab.iterrows():
        T = float(r.period_yr) * DAYS_PER_YEAR
        t_pred = to_mjd(f"{r.predicted_peak_1}-15")
        lo, hi = t_pred - 0.20 * T, t_pred + 0.20 * T
        score_date = (from_mjd(hi) + pd.DateOffset(months=3)).normalize() + pd.Timedelta(days=1)
        rows.append(dict(source=r.source, method=r.method, predicted=r.predicted_peak_1, period_d=T,
                         t_pred=t_pred, win_lo=lo, win_hi=hi,
                         win_lo_date=str(from_mjd(lo).date()), win_hi_date=str(from_mjd(hi).date()),
                         score_date=str(score_date.date()), score_mjd=float(to_mjd(score_date)),
                         primary=bool(from_mjd(lo) > PREREG_DATE)))
    out = pd.DataFrame(rows).sort_values(["win_lo", "source"]).reset_index(drop=True)
    out["id"] = out.source + " | " + out.method
    return out


def poisson_binomial_sf(p, k):
    """P(K >= k) for K = sum of independent Bernoulli(p_i). Exact, by convolution."""
    pmf = np.array([1.0])
    for pi in np.asarray(p, float):
        pmf = np.convolve(pmf, [1.0 - pi, pi])
    return float(pmf[int(k):].sum()) if k <= len(pmf) - 1 else 0.0


def regular_grid(t, flux, detected, end_mjd):
    """Place a light curve on the regular 30-day grid used in Part B (amendment 1, item 3)."""
    grid = np.arange(GRID0, end_mjd + 0.1, 30.0)
    out = np.full(grid.size, np.nan)
    k = np.rint((np.asarray(t, float) - GRID0) / 30.0).astype(int)
    ok = (k >= 0) & (k < grid.size) & np.asarray(detected, bool)
    out[k[ok]] = np.asarray(flux, float)[ok]
    return grid, out, np.isfinite(out)


def score_one(grid, flux, det, t_pred, period, rng, n_draws=N1_DRAWS, ref_end=PRETEST_END_MJD):
    """Score one forecast with every candidate rule; chance probability from N1.

    The R3 reference level (median, std) uses detected bins with centre < ref_end.
    Returns {rule: dict(evaluable, hit, p_chance, null_evaluable_frac)}.
    p_chance = P(hit | evaluable) over the N1 draws, matching the Part B statistic
    H = hits / evaluable. A forecast that is not evaluable does not enter the test.
    """
    pre = det & (grid < ref_end)
    ref = (float(np.median(flux[pre])), float(np.std(flux[pre]))) if pre.sum() >= 2 else None
    src = dict(t=grid, flux=flux, detected=det, t_preds=np.array([t_pred]), period=period, ref_level=ref)
    res = {}
    for rule in CANDIDATES:
        e, h, _ = score_source(grid, flux, det, [t_pred], period, rule, MatchSettings(), ref)
        ev, hit = n1_random_phase_fast([src], rule, n_draws, rng)
        n_ev = int(ev.sum())
        res[rule] = dict(evaluable=int(e), hit=int(h),
                         p_chance=float(hit.sum() / n_ev) if n_ev else float("nan"),
                         null_evaluable_frac=n_ev / n_draws)
    return res


def combine(scores, forecasts):
    """Poisson-binomial tests for the three pre-registered sets.

    scores : {forecast id: {rule: dict(evaluable, hit, p_chance)}}
    """
    sets = {"primary_5": forecasts[forecasts.primary].id,
            "all_13": forecasts.id,
            "one_per_source_phase_folding": forecasts[forecasts.method == "phase_folding"].id}
    out = {}
    for sname, ids in sets.items():
        out[sname] = {}
        for rule in CANDIDATES:
            rows = [scores[i][rule] for i in ids if i in scores]
            ev = [r for r in rows if r["evaluable"] and np.isfinite(r["p_chance"])]
            hits = sum(r["hit"] for r in ev)
            p = [r["p_chance"] for r in ev]
            out[sname][rule] = dict(n_planned=len(ids), n_scored=len(rows), n_evaluable=len(ev),
                                    hits=int(hits), expected_hits=float(np.sum(p)),
                                    p_value=poisson_binomial_sf(p, hits) if ev else float("nan"),
                                    complete=len(rows) == len(ids))
    return out


# --------------------------------------------------------------------------- real scoring
def run_score(today=None):
    from lcr import fetch                     # imported here so --dry-run never loads it

    today = pd.Timestamp.now(tz="UTC").tz_localize(None).normalize() if today is None else pd.Timestamp(today)
    fc = build_forecasts()
    out_csv = ROOT / "results/partC_scores.csv"
    done = pd.read_csv(out_csv) if out_csv.exists() else pd.DataFrame(columns=["id"])
    rng = np.random.default_rng(SEED)
    new = []
    for _, f in fc.iterrows():
        if f.id in set(done.id):
            continue                                              # scored once, never again
        if today < pd.Timestamp(f.score_date):
            print(f"not due   {f.id:45s} scoring date {f.score_date}")
            continue
        lc = fetch(LCR_NAME[f.source], f.score_mjd, ROOT / "data/lcr")
        if lc["t"].size == 0:
            raise SystemExit(f"LCR returned no data for {f.source} ({LCR_NAME[f.source]}): check the name")
        if lc["t"].max() < f.score_mjd - 45.0:
            print(f"data short {f.id:45s} last bin MJD {lc['t'].max():.0f} < {f.score_mjd:.0f}; try later")
            Path(ROOT / "data/lcr" / f"{LCR_NAME[f.source].replace(' ', '_')}_end{f.score_mjd:.0f}.json").unlink()
            continue
        grid, flux, det = regular_grid(lc["t"], lc["flux"], lc["detected"], f.score_mjd)
        for ref_name, ref_end in (("pretest_59065", PRETEST_END_MJD), ("forecast_data_61000", PARTB_END_MJD)):
            for rule, r in score_one(grid, flux, det, f.t_pred, f.period_d, rng, ref_end=ref_end).items():
                if ref_name != "pretest_59065" and rule != "R3_high_state":
                    continue                                      # the reference level only matters for R3
                new.append(dict(id=f.id, source=f.source, method=f.method, rule=rule, ref_level=ref_name,
                                scored_on=str(today.date()), data_end_mjd=f.score_mjd, **r))
        print(f"scored    {f.id}")
    if new:
        done = pd.concat([done, pd.DataFrame(new)], ignore_index=True)
        done.to_csv(out_csv, index=False)
    if len(done):
        main = done[done.ref_level == "pretest_59065"]
        scores = {i: {r.rule: dict(evaluable=r.evaluable, hit=r.hit, p_chance=r.p_chance)
                      for r in g.itertuples()} for i, g in main.groupby("id")}
        summ = combine(scores, fc)
        (ROOT / "results/partC_summary.json").write_text(json.dumps(summ, indent=2))
        print(json.dumps(summ, indent=2))


# --------------------------------------------------------------------------- dry run
def simulate_lc(grid, rng, beta=1.2, sigma_ln=0.6, gap_frac=0.1):
    """Red-noise light curve with lognormal fluxes and random non-detections (no real data)."""
    from simulate import emmanoulopoulos, lognormal_sampler, psd_power_law

    flux = emmanoulopoulos(grid.size, 30.0, lambda f: psd_power_law(f, beta),
                           lognormal_sampler(0.0, sigma_ln), rng)
    det = rng.random(grid.size) > gap_frac
    return flux, det


def run_dry(n_rep=200, n_draws=1000, amplitudes=(0.0, 0.5, 1.0, 2.0), out=None):
    """End-to-end check on SIMULATED light curves only.

    For each amplitude a, n_rep fake "skies" are made: every source gets a red-noise
    light curve (one per source, shared by its forecasts, as in reality) plus a sinusoid
    of period T and amplitude a x (flux s.d.), peaking at that source's first forecast.
    a = 0 measures the false-positive rate of the Poisson-binomial test; a > 0 its power.
    """
    fc = build_forecasts()
    rng = np.random.default_rng(SEED + 1)
    res = {}
    example = None
    for a in amplitudes:
        pv = {s: {r: [] for r in CANDIDATES} for s in ("primary_5", "all_13", "one_per_source_phase_folding")}
        for rep in range(n_rep):
            scores, lcs = {}, {}
            for _, f in fc.iterrows():
                grid = np.arange(GRID0, f.score_mjd + 0.1, 30.0)
                if f.source not in lcs:
                    gfull = np.arange(GRID0, fc.score_mjd.max() + 0.1, 30.0)
                    fl, det = simulate_lc(gfull, rng)
                    t0 = fc[fc.source == f.source].t_pred.iloc[0]
                    fl = fl + a * np.std(fl) * np.cos(2 * np.pi * (gfull - t0) / f.period_d)
                    lcs[f.source] = (fl, det)
                fl, det = (x[:grid.size] for x in lcs[f.source])
                fl = np.where(det, fl, np.nan)
                scores[f.id] = score_one(grid, fl, det, f.t_pred, f.period_d, rng, n_draws=n_draws)
            summ = combine(scores, fc)
            if example is None:
                example = dict(amplitude=a, scores=scores, summary=summ)
            for s in pv:
                for r in CANDIDATES:
                    pv[s][r].append(summ[s][r]["p_value"])
        res[str(a)] = {s: {r: dict(frac_p_below_0p05=float(np.mean(np.array(v) < 0.05)),
                                   median_p=float(np.median(v))) for r, v in d.items()}
                       for s, d in pv.items()}
        print(f"amplitude {a}: " + "; ".join(
            f"{s} " + "/".join(f"{res[str(a)][s][r]['frac_p_below_0p05']:.2f}" for r in CANDIDATES)
            for s in pv), flush=True)
    payload = dict(note="SIMULATED DATA ONLY. No LCR data were downloaded or read.",
                   n_rep=n_rep, n1_draws=n_draws, rules=list(CANDIDATES),
                   frac_significant=res, example_first_replicate=example)
    out = ROOT / "results/partC_dryrun.json" if out is None else Path(out)
    out.write_text(json.dumps(payload, indent=2, default=float))
    return payload


# --------------------------------------------------------------------------- additional test (amendment 3)
# PROPOSED in preregistration/2026-11-29_amendment_3_DRAFT.md. It is NOT part of the registered
# analysis until the researcher commits that amendment under the name AMENDMENT3 below. Nothing in
# this block is used by --schedule, --dry-run or --score: the registered test above is unchanged.
#
# Idea. The registered test turns each forecast into hit or miss. With 5-13 forecasts and chance
# probabilities of 40-80% that throws away most of the information. The additional test keeps the
# whole post-forecast light curve of each source and asks a graded question: is the source brighter
# near the forecast peak and fainter half a period away? For each source it computes the Spearman
# correlation rho between the detected fluxes after MJD 61000 and a cosine "template" of period T
# that peaks at the forecast time (after a straight line in time has been removed from both, so that
# a slow trend cannot count as agreement). The pooled statistic is Q = sum_s sqrt(n_s) rho_s. Its null is the
# same randomised-forecast null as N1: every source's template is shifted by an independent random
# offset delta ~ U(-T/2, T/2). No noise model is needed, and the number of bins does not depend on
# the offset, so no forecast drops out under the null.
AMENDMENT3 = ROOT / "preregistration/2026-11-29_amendment_3.md"   # must exist (committed) before real scoring
ADD_MIN_BINS = 6            # a source needs this many detected bins after MJD 61000
ADD_DRAWS = 10_000
ADD_SEED = 20261129
ADD_METHOD = "phase_folding"  # one forecast per source: the phase-folding row (all 8 sources have one)
ADD_DETREND = True            # remove a straight line in time from the flux ranks and the template (chosen from the dry run)


def template_rho(grid, flux, det, t_preds, period, start_mjd=PARTB_END_MJD, step=1.0, detrend=False):
    """Spearman correlation between post-forecast fluxes and the forecast cosine template.

    Uses detected bins with centre > start_mjd. `t_preds` may hold several forecast times of the
    same source (they are shifted together); the result is then the mean correlation.
    detrend=True removes a straight line in time from the flux ranks and from the template first.
    The proposed test uses detrend=ADD_DETREND (True); the dry run reports both versions.
    Returns (n_bins, rho_observed, rho_null) where rho_null[j] is the value for the template
    shifted by deltas[j] = -T/2 + j*step, covering one full period. None if fewer than
    ADD_MIN_BINS bins.
    """
    from scipy.stats import rankdata

    use = np.asarray(det, bool) & (np.asarray(grid, float) > start_mjd)
    n = int(use.sum())
    if n < ADD_MIN_BINS:
        return n, None, None
    t = np.asarray(grid, float)[use]
    r = rankdata(np.asarray(flux, float)[use])
    if detrend:
        B = np.linalg.qr(np.column_stack([np.ones(n), t - t.mean()]))[0]      # orthonormal basis of {1, t}
        proj = lambda x: x - B @ (B.T @ x)
    else:
        proj = lambda x: x - x.mean(axis=0)
    r = proj(r)
    r = r / np.sqrt((r ** 2).sum())
    deltas = np.concatenate([[0.0], np.arange(-period / 2, period / 2, step)])   # element 0 = no shift
    rho = np.zeros(deltas.size)
    for tp in np.atleast_1d(t_preds):
        c = np.cos(2 * np.pi * (t[:, None] - float(tp) - deltas[None, :]) / period)
        c = proj(c)
        norm = np.sqrt((c ** 2).sum(axis=0))
        rho += (r @ c) / np.where(norm > 1e-9, norm, np.inf)
    rho /= np.atleast_1d(t_preds).size
    return n, float(rho[0]), rho[1:]


def pooled_template_test(per_source, rng, n_draws=ADD_DRAWS):
    """Pooled test of Q = sum_s sqrt(n_s) rho_s against independent random shifts per source.

    per_source : list of (n_bins, rho_observed, rho_null) for the evaluable sources.
    One-sided p = (1 + #{Q_null >= Q_obs}) / (1 + n_draws).
    """
    per_source = [x for x in per_source if x[1] is not None]
    if not per_source:
        return dict(n_sources=0, Q_obs=float("nan"), p_value=float("nan"))
    q_obs = sum(np.sqrt(n) * rho for n, rho, _ in per_source)
    q_null = np.zeros(n_draws)
    for n, _, null in per_source:
        q_null += np.sqrt(n) * null[rng.integers(0, null.size, n_draws)]
    return dict(n_sources=len(per_source), Q_obs=float(q_obs), Q_null_mean=float(q_null.mean()),
                Q_null_sd=float(q_null.std()),
                p_value=float((1 + np.sum(q_null >= q_obs)) / (1 + n_draws)))


def run_score_additional(today=None):
    """Real-data scoring of the additional test. Refuses to run unless amendment 3 is committed
    under its final name, and never touches a source before its registered scoring date."""
    if not AMENDMENT3.exists():
        raise SystemExit(f"The additional test is not registered: {AMENDMENT3.name} does not exist. "
                         "Only the researcher can register it (see the DRAFT file).")
    from lcr import fetch

    today = pd.Timestamp.now(tz="UTC").tz_localize(None).normalize() if today is None else pd.Timestamp(today)
    fc = build_forecasts()
    fc = fc[fc.method == ADD_METHOD]
    out_json = ROOT / "results/partC_additional_scores.json"
    done = json.loads(out_json.read_text()) if out_json.exists() else {}
    for _, f in fc.iterrows():
        if f.source in done:
            continue                                              # scored once, never again
        if today < pd.Timestamp(f.score_date):
            print(f"not due   {f.source:25s} scoring date {f.score_date}")
            continue
        lc = fetch(LCR_NAME[f.source], f.score_mjd, ROOT / "data/lcr")
        if lc["t"].size == 0 or lc["t"].max() < f.score_mjd - 45.0:
            print(f"data short {f.source}; try later")
            continue
        grid, flux, det = regular_grid(lc["t"], lc["flux"], lc["detected"], f.score_mjd)
        n, rho, null = template_rho(grid, flux, det, [f.t_pred], f.period_d, detrend=ADD_DETREND)
        done[f.source] = dict(scored_on=str(today.date()), data_end_mjd=f.score_mjd, n_bins=n, rho=rho,
                              rho_null=None if null is None else [float(x) for x in null])
        print(f"scored    {f.source}: n = {n}, rho = {rho}")
    out_json.write_text(json.dumps(done))
    if len(done) == len(fc):                                      # pooled result only when all are in
        per = [(d["n_bins"], d["rho"], None if d["rho_null"] is None else np.array(d["rho_null"]))
               for d in done.values()]
        summ = pooled_template_test(per, np.random.default_rng(ADD_SEED))
        (ROOT / "results/partC_additional_summary.json").write_text(json.dumps(summ, indent=2))
        print(json.dumps(summ, indent=2))
    else:
        print(f"{len(done)} of {len(fc)} sources scored; the pooled test is computed only when all are in.")


def _fit_sinusoid_peak(t, y, period):
    """Least-squares sinusoid of a fixed period; returns (time of one maximum, residual sum of squares)."""
    w = 2 * np.pi / period
    A = np.column_stack([np.cos(w * t), np.sin(w * t), np.ones(t.size)])
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    rss = float(((y - A @ coef) ** 2).sum())
    return float(np.arctan2(coef[1], coef[0]) / w), rss


def run_dry_additional(n_rep=1000, n_rep_power=400, n_draws=1000, out=None, quick=False):
    """Calibration and power of the additional test and of the registered test, SIMULATED DATA ONLY.

    n_rep samples are used for every false-positive rate (a = 0) and n_rep_power for every power.

    Scenario A ("Table 3 geometry", as amendment 2 Sec. 7): red-noise light curves (power-law
        slope 1.2, lognormal fluxes, 10% of bins undetected); a sinusoid of amplitude a x flux s.d.
        peaks at each source's first forecast. a = 0 gives the false-positive rate.
    Scenario B ("imperfect forecasts"): as A, but the true period is T(1 + N(0, 0.05)) and the true
        phase is off by N(0, 0.1 T) at MJD 61000.
    Scenario C ("forecasts fitted to the noise", a = 0 only): each forecast is made FROM the
        simulated light curve, by fitting a sinusoid to the bins up to MJD 61000 and taking its
        first maximum after that date. This is the hard case for any randomised-forecast null,
        because red noise has memory. Run for slopes 1.2 and 1.8, with the period fixed at T or
        chosen as the best fit within +/-20%.
    """
    from simulate import emmanoulopoulos, lognormal_sampler, psd_power_law

    fc = build_forecasts()
    rng = np.random.default_rng(ADD_SEED + 1)
    pf = fc[fc.method == ADD_METHOD]
    gfull = np.arange(GRID0, fc.score_mjd.max() + 2 * 6.5 * DAYS_PER_YEAR, 30.0)   # long enough for scenario C
    train = gfull <= PARTB_END_MJD
    sets = ("primary_5", "all_13", "one_per_source_phase_folding")
    res = {}

    def sim(beta):
        fl = emmanoulopoulos(gfull.size, 30.0, lambda f: psd_power_law(f, beta), lognormal_sampler(0.0, 0.6), rng)
        return fl, rng.random(gfull.size) > 0.1

    def frac(v):
        v = np.asarray(v, float)
        return dict(frac_p_below_0p05=float(np.mean(v < 0.05)), median_p=float(np.median(v)), n=int(v.size))

    # ---------------- scenarios A and B
    for scen in ("A_table3_geometry", "B_imperfect_forecasts"):
        for a in ((0.0, 0.5, 1.0, 2.0) if scen[0] == "A" else (0.5, 1.0, 2.0)):
            reg = {s: {r: [] for r in CANDIDATES} for s in sets}
            add = {"one_per_source_phase_folding": [], "all_13_common_shift": [],
                   "one_per_source_phase_folding_detrended": []}
            for rep in range(n_rep_power if a > 0 else n_rep):
                scores, lcs, per1, per2, per3 = {}, {}, [], [], []
                for src, g in fc.groupby("source", sort=False):
                    fl, det = sim(1.2)
                    T, t0 = float(g.period_d.iloc[0]), float(g.t_pred.iloc[0])
                    if scen[0] == "B":
                        T_true = T * (1 + rng.normal(0, 0.05))
                        n_back = np.ceil((t0 - PARTB_END_MJD) / T)
                        t_peak = t0 - n_back * T + rng.normal(0, 0.1 * T)
                    else:
                        T_true, t_peak = T, t0
                    fl = fl + a * np.std(fl) * np.cos(2 * np.pi * (gfull - t_peak) / T_true)
                    flm = np.where(det, fl, np.nan)
                    for _, f in g.iterrows():
                        k = int(np.sum(gfull <= f.score_mjd + 0.1))
                        scores[f.id] = score_one(gfull[:k], flm[:k], det[:k], f.t_pred, f.period_d, rng,
                                                 n_draws=n_draws)
                    f1 = g[g.method == ADD_METHOD].iloc[0]
                    k = int(np.sum(gfull <= f1.score_mjd + 0.1))
                    per1.append(template_rho(gfull[:k], flm[:k], det[:k], [f1.t_pred], T))
                    per3.append(template_rho(gfull[:k], flm[:k], det[:k], [f1.t_pred], T, detrend=True))
                    k = int(np.sum(gfull <= g.score_mjd.max() + 0.1))
                    per2.append(template_rho(gfull[:k], flm[:k], det[:k], g.t_pred.to_numpy(), T))
                summ = combine(scores, fc)
                for s in sets:
                    for r in CANDIDATES:
                        reg[s][r].append(summ[s][r]["p_value"])
                add["one_per_source_phase_folding"].append(pooled_template_test(per1, rng, n_draws)["p_value"])
                add["all_13_common_shift"].append(pooled_template_test(per2, rng, n_draws)["p_value"])
                add["one_per_source_phase_folding_detrended"].append(pooled_template_test(per3, rng, n_draws)["p_value"])
            res[f"{scen} | a={a}"] = dict(registered={s: {r: frac(v) for r, v in d.items()} for s, d in reg.items()},
                                          additional={k: frac(v) for k, v in add.items()})
            print(f"{scen} a={a}: registered one-per-source " +
                  "/".join(f"{res[f'{scen} | a={a}']['registered']['one_per_source_phase_folding'][r]['frac_p_below_0p05']:.3f}"
                           for r in CANDIDATES) +
                  f"; all 13 " + "/".join(f"{res[f'{scen} | a={a}']['registered']['all_13'][r]['frac_p_below_0p05']:.3f}"
                                           for r in CANDIDATES) +
                  f"; additional {res[f'{scen} | a={a}']['additional']['one_per_source_phase_folding']['frac_p_below_0p05']:.3f}"
                  f" (13: {res[f'{scen} | a={a}']['additional']['all_13_common_shift']['frac_p_below_0p05']:.3f};"
                  f" detrended: {res[f'{scen} | a={a}']['additional']['one_per_source_phase_folding_detrended']['frac_p_below_0p05']:.3f})",
                  flush=True)
            if quick:
                break

    # ---------------- scenario C: forecasts fitted to the noise itself (a = 0)
    for beta in (1.2, 1.8):
        for period_choice in ("fixed_T", "best_T_within_20pct"):
            reg = {r: [] for r in CANDIDATES}
            add, add_d = [], []
            for rep in range(n_rep):
                scores, per, per_d, rows = {}, [], [], []
                for _, f in pf.iterrows():
                    fl, det = sim(beta)
                    flm = np.where(det, fl, np.nan)
                    tt, yy = gfull[train & det], fl[train & det]
                    if period_choice == "fixed_T":
                        T = float(f.period_d)
                        peak, _ = _fit_sinusoid_peak(tt, yy, T)
                    else:
                        cand = np.linspace(0.8, 1.2, 21) * float(f.period_d)
                        fits = [_fit_sinusoid_peak(tt, yy, c) for c in cand]
                        j = int(np.argmin([x[1] for x in fits]))
                        T, peak = float(cand[j]), fits[j][0]
                    t_pred = peak + np.ceil((PARTB_END_MJD - peak) / T) * T          # first maximum after MJD 61000
                    end = t_pred + 0.20 * T + 91.0                                    # window end + 3 months
                    k = int(np.sum(gfull <= end + 0.1))
                    fid = f"{f.source} | fitted"
                    scores[fid] = score_one(gfull[:k], flm[:k], det[:k], t_pred, T, rng, n_draws=n_draws)
                    rows.append(fid)
                    per.append(template_rho(gfull[:k], flm[:k], det[:k], [t_pred], T))
                    per_d.append(template_rho(gfull[:k], flm[:k], det[:k], [t_pred], T, detrend=True))
                for r in CANDIDATES:
                    ev = [scores[i][r] for i in rows if scores[i][r]["evaluable"] and np.isfinite(scores[i][r]["p_chance"])]
                    reg[r].append(poisson_binomial_sf([x["p_chance"] for x in ev], sum(x["hit"] for x in ev)) if ev else np.nan)
                add.append(pooled_template_test(per, rng, n_draws)["p_value"])
                add_d.append(pooled_template_test(per_d, rng, n_draws)["p_value"])
            key = f"C_fitted_forecasts | beta={beta} | {period_choice} | a=0.0"
            res[key] = dict(registered={"one_per_source": {r: frac(v) for r, v in reg.items()}},
                            additional={"one_per_source": frac(add), "one_per_source_detrended": frac(add_d)})
            print(f"{key}: registered " + "/".join(f"{res[key]['registered']['one_per_source'][r]['frac_p_below_0p05']:.3f}"
                                                   for r in CANDIDATES) +
                  f"; additional {res[key]['additional']['one_per_source']['frac_p_below_0p05']:.3f}"
                  f" (detrended {res[key]['additional']['one_per_source_detrended']['frac_p_below_0p05']:.3f})", flush=True)
            if quick:
                break
        if quick:
            break
    payload = dict(note="SIMULATED DATA ONLY. No LCR data were downloaded or read. Dry run for the additional "
                        "Part C test proposed in preregistration/2026-11-29_amendment_3_DRAFT.md.",
                   n_rep=n_rep, n_rep_power=n_rep_power, n_draws=n_draws, seed=ADD_SEED + 1, rules=list(CANDIDATES), results=res)
    out = ROOT / "results/partC_additional_dryrun.json" if out is None else Path(out)
    out.write_text(json.dumps(payload, indent=2, default=float))
    return payload


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--schedule", action="store_true")
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--score", action="store_true")
    g.add_argument("--dry-run-additional", action="store_true",
                   help="simulated data only: calibration and power of the additional test of amendment 3 (draft)")
    g.add_argument("--score-additional", action="store_true",
                   help="real data; refuses to run unless amendment 3 has been committed by the researcher")
    ap.add_argument("--n-rep", type=int, default=None)
    a = ap.parse_args()
    if a.schedule:
        cols = ["source", "method", "predicted", "win_lo_date", "win_hi_date", "score_date", "primary"]
        print(build_forecasts()[cols].to_string(index=False))
    elif a.dry_run:
        run_dry(n_rep=200 if a.n_rep is None else a.n_rep)
    elif a.dry_run_additional:
        run_dry_additional(n_rep=1000 if a.n_rep is None else a.n_rep)        # power cells use 400 samples
    elif a.score_additional:
        run_score_additional()
    else:
        run_score()
