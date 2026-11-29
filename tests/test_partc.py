"""Part C scoring code: windows, the Poisson-binomial test, and the blinding guard.
No test here touches the network or real light curves."""
import itertools

import numpy as np
import pandas as pd
import pytest

import score_preregistered as sp


def test_thirteen_forecasts_and_five_primary():
    fc = sp.build_forecasts()
    assert len(fc) == 13 and fc.id.is_unique
    assert set(fc[fc.primary].id) == {
        "S4 1144+40 | ssa_r", "PG 1553+113 | phase_folding", "OJ 014 | ssa_r",
        "TXS 0518+211 | ssa_r", "PKS 0215+015 | phase_folding"}
    assert (fc.method == "phase_folding").sum() == 8


@pytest.mark.parametrize("fid,lo,hi", [
    # window dates printed in preregistration/predictions_2026.md Sec. 5 (within one day: rounding)
    ("S5 1044+71 | ssa_r", "2025-08-01", "2026-10-27"),
    ("S3 0458-02 | phase_folding", "2025-12-27", "2027-08-03"),
    ("PG 1553+113 | phase_folding", "2027-01-13", "2027-11-15"),
    ("PKS 0215+015 | phase_folding", "2028-06-19", "2029-10-14"),
])
def test_windows_match_preregistration(fid, lo, hi):
    f = sp.build_forecasts().set_index("id").loc[fid]
    assert abs((pd.Timestamp(f.win_lo_date) - pd.Timestamp(lo)).days) <= 1
    assert abs((pd.Timestamp(f.win_hi_date) - pd.Timestamp(hi)).days) <= 1
    assert pd.Timestamp(f.score_date) >= pd.Timestamp(hi) + pd.DateOffset(months=3)


def test_poisson_binomial_against_brute_force():
    p = [0.1, 0.45, 0.7, 0.3]
    for k in range(6):
        brute = sum(np.prod([pi if b else 1 - pi for pi, b in zip(p, bits)])
                    for bits in itertools.product([0, 1], repeat=4) if sum(bits) >= k)
        assert sp.poisson_binomial_sf(p, k) == pytest.approx(brute)
    assert sp.poisson_binomial_sf(p, 0) == pytest.approx(1.0)


def test_score_refuses_forecasts_that_are_not_due(monkeypatch, tmp_path, capsys):
    """Before the first scoring date nothing may be fetched."""
    import lcr

    def boom(*a, **k):
        raise AssertionError("fetch must not be called before the scoring date")

    monkeypatch.setattr(lcr, "fetch", boom)
    monkeypatch.setattr(sp, "ROOT", tmp_path)
    (tmp_path / "results").mkdir()
    monkeypatch.setattr(sp, "build_forecasts", lambda: _fc)
    sp.run_score(today="2027-01-27")            # one day before the earliest scoring date
    assert "not due" in capsys.readouterr().out
    assert not (tmp_path / "results/partC_scores.csv").exists()


_fc = sp.build_forecasts()


def test_dry_run_detects_strong_signal_and_not_noise(tmp_path):
    out = sp.run_dry(n_rep=12, n_draws=200, amplitudes=(0.0, 2.0), out=tmp_path / "dry.json")
    fs = out["frac_significant"]
    assert fs["2.0"]["all_13"]["R4_cycle_max"]["frac_p_below_0p05"] >= 0.75
    assert fs["0.0"]["all_13"]["R4_cycle_max"]["frac_p_below_0p05"] <= 0.34


# ----------------------------------------------------------------------------------------------
# Additional test proposed in amendment 3 (draft). Simulated data only.
def _grid():
    return np.arange(sp.GRID0, 62500.0, 30.0)


def test_template_rho_follows_the_forecast_phase():
    g, T, t0 = _grid(), 1100.0, 61600.0
    rng = np.random.default_rng(0)
    flux = np.cos(2 * np.pi * (g - t0) / T) + 0.05 * rng.normal(size=g.size)
    det = np.ones(g.size, bool)
    n, rho, null = sp.template_rho(g, flux, det, [t0], T)
    assert n == int((g > sp.PARTB_END_MJD).sum()) and rho > 0.9
    assert abs(null.mean()) < 0.02 and null.size == 1100          # one full period of shifts
    assert sp.template_rho(g, flux, det, [t0 + T / 2], T)[1] < -0.9    # forecast half a period off
    # only data after MJD 61000 are used: changing earlier fluxes changes nothing
    flux2 = flux.copy()
    flux2[g <= sp.PARTB_END_MJD] = 99.0
    assert sp.template_rho(g, flux2, det, [t0], T)[1] == pytest.approx(rho)


def test_template_rho_needs_enough_bins():
    g = _grid()
    det = np.zeros(g.size, bool)
    det[-(sp.ADD_MIN_BINS - 1):] = True
    assert sp.template_rho(g, np.ones(g.size), det, [61600.0], 1100.0)[1] is None
    assert sp.pooled_template_test([(3, None, None)], np.random.default_rng(0))["n_sources"] == 0


def test_pooled_template_test_is_calibrated_for_random_phases_and_detects_a_signal():
    g, T = _grid(), 1100.0
    rng = np.random.default_rng(1)
    det = np.ones(g.size, bool)
    p_null, p_sig = [], []
    for _ in range(300):
        per0, per1 = [], []
        for _ in range(8):
            t0 = 61300.0 + rng.uniform(0, T)
            noise = np.cumsum(rng.normal(size=g.size))                 # a random walk: strongly red
            per0.append(sp.template_rho(g, noise, det, [t0], T, step=10.0))
            sig = rng.normal(size=g.size) + 1.0 * np.cos(2 * np.pi * (g - t0) / T)
            per1.append(sp.template_rho(g, sig, det, [t0], T, step=10.0))
        p_null.append(sp.pooled_template_test(per0, rng, 500)["p_value"])
        p_sig.append(sp.pooled_template_test(per1, rng, 500)["p_value"])
    assert np.mean(np.array(p_null) < 0.05) < 0.10          # nominal 0.05; 300 samples
    assert np.mean(np.array(p_sig) < 0.05) > 0.9


def test_additional_scoring_is_refused_until_the_amendment_is_committed(monkeypatch, tmp_path):
    import lcr

    def boom(*a, **k):
        raise AssertionError("fetch must not be called")

    monkeypatch.setattr(lcr, "fetch", boom)
    monkeypatch.setattr(sp, "AMENDMENT3", tmp_path / "missing_amendment.md")
    with pytest.raises(SystemExit):
        sp.run_score_additional(today="2031-01-01")


def test_additional_scoring_respects_the_scoring_dates(monkeypatch, tmp_path, capsys):
    import lcr

    def boom(*a, **k):
        raise AssertionError("fetch must not be called before the scoring date")

    am = tmp_path / "amendment.md"
    am.write_text("stand-in for the committed amendment (test only)")
    monkeypatch.setattr(lcr, "fetch", boom)
    monkeypatch.setattr(sp, "AMENDMENT3", am)
    monkeypatch.setattr(sp, "ROOT", tmp_path)
    (tmp_path / "results").mkdir()
    monkeypatch.setattr(sp, "build_forecasts", lambda: _fc)
    sp.run_score_additional(today="2027-01-27")
    assert "not due" in capsys.readouterr().out
    assert not (tmp_path / "results/partC_additional_summary.json").exists()


def test_the_registered_test_does_not_use_the_additional_code():
    import inspect

    for fn in (sp.run_score, sp.run_dry, sp.combine, sp.score_one, sp.build_forecasts):
        src = inspect.getsource(fn)
        assert "template_rho" not in src and "pooled_template_test" not in src
    assert not sp.AMENDMENT3.exists() or "DRAFT" not in sp.AMENDMENT3.name
    assert sp.N1_DRAWS == 10_000 and sp.SEED == 20261125 and str(sp.PREREG_DATE.date()) == "2026-11-24"
