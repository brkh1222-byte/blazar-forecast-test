# paper/notes.md — results in bullets, and the source of every number in paper.tex

Written 2026-11-25 (session 2); second pass and new entries 2026-11-29 (session 3). Each number
in `paper/paper.tex` was checked against the file named here: the session-2 entries were
re-checked on 2026-11-29 by recomputing them from the result files (all agree; one wording was
corrected, see "Changes of 2026-11-29"), and the session-3 entries were checked on the same day. `results/null_calibration.json` collects most of them in one place
(regenerate with `scripts/make_null_calibration.py`). If a result file changes, re-check this list.

## Results in bullets

- The rule printed in Peñil et al. (2026) Sec. 8.1 cannot produce a miss (R0: 56 of 56 evaluable).
- No chance baseline for the forecast hit rate exists in their paper (gate T1.1, `notes/penil2026_rules.md`).
- None of four rules fixed in advance reproduces their 59 verdicts: best κ = 0.34 (R3). No primary rule.
- Chance hit rate (N1) is 42–79% depending on the rule; observed rates are 2–6 points higher; p = 0.17–0.36.
- Red-noise null (N2): p = 0.12–0.98. Smallest p of 20 pre-specified N1 tests: 0.055.
- Power at half the flux scatter: 89–100% **only if all 30 sources are periodic and exactly in phase**.
  Exploratory (2026-11-29): with 7 of 30 periodic it is 12–39% (10–28% with imperfect forecasts), and
  at most 60% (41%) even at a = 2. The pooled null does not exclude a periodic minority.
- False-positive rate 1–7%. Negative control p = 0.76–0.93.
- Extra exploratory checks (end date, day of month, R3 threshold, leave-one-source-out, seeds, truncated
  forecasts dropped, censoring in N2, clustering by source): no change of conclusion; one of 20 extra
  N1 cells has p < 0.05 (R2, day 28: p = 0.024).
- Exploratory X1 (R3 AND R4): κ = 0.47, chance rate 29% (N1), observed 29%; published 32% is consistent.
- Exploratory checks: κ of R3 not inflated by selection; N1 is lenient for R4; fitted forecasts on red
  noise gain 0–3 points over random-phase forecasts.
- Part C: 13 forecasts registered; first scoring 2027-01-28, last 2030-01-15; nothing scored yet.
- Integrity: `src/match.py` hash mismatch explained exactly (X1 added); re-run byte-identical.

## Number audit

Abbreviations: NC = `results/null_calibration.json`; N1 = `results/partB_n1.csv`; N2 =
`results/partB_n2.csv`; Q0 = `results/q0_kappa.csv`; QV = `results/q0_verdicts.csv`; PW =
`results/power.csv`; NEG = `results/negative_control.csv`; X1 = `results/exploratory_X1.json`;
REV = `results/review_partB.json`; A7 = `data/penil_tableA7.csv`; T3 =
`data/penil_table3_predictions.csv`; DL = `results/download_log.csv`.

### From Peñil et al. (2026) (arXiv:2606.15676v1 LaTeX source, read 2026-11-25)

| Number in paper | Value | Source |
|---|---|---|
| forecasts, supported, sources | 59, 19 (32%), 30 | their Sec. 8.2; A7 (59 rows, sum of `supported` = 19, 30 names) |
| not supported | 40 | 59 − 19 |
| data length | 17.3 yr | their Sec. 2 |
| window, N_min, tolerance | W = 0.20T, 2, max(60 d, 0.20T) | their Sec. 8.1 (quoted in `notes/penil2026_rules.md`) |
| "some … are consistent with the new observations" | quote | their abstract |
| new forecasts: 8 sources, 13 source–method pairs, 5 with SSA | 8, 13, 5 | their Table 3; T3 (13 rows; 5 `ssa_r`) |
| PG 1553+113: 3 of 3 supported | 3/3 | A7 |

### Data and design

| Number in paper | Value | Source |
|---|---|---|
| cut date | MJD 61000 = 2025-11-21 | `src/config.py` (`PARTB_END_MJD`); date by astropy `Time(61000, format='mjd')` |
| pre-test end | MJD 59065 = 2020-08-04, first 12 yr | `src/config.py`; astropy |
| grid | 211 bins of 30 d | amendment 1 item 3; `src/partb_data.py` `GRID.size` |
| undetected-bin fraction | 0%–46%, median 9% | DL: 1 − n_detected/211 → min 0.000, median 0.092, max 0.464 |
| sources with ≥2 / 1 forecasts | 21 / 9 | QV: forecasts per source = {1: 9, 2: 14, 3: 6, 4: 1} |
| period range | 1.4–5.7 yr | QV `period_d` min 517.7 d, max 2081.9 d |
| N1 draws; N2 simulations | 10,000; 1,000 per source per model | `results/partB_summary.json` |
| power check | 100 samples, 1,000 N1 draws, a = 0.25, 0.5, 1, 2 | `scripts/run_partB.py`; PW |
| N1 tests in robustness grid | 20 | N1: rows with rule ≠ R0 (4 primary + 8 W + 4 N_min + 4 period) |
| threshold for a primary rule | κ ≥ 0.7 | `preregistration/predictions_2026.md` §3 |

### Main results (Table 1, Sec. 5.1–5.3, abstract, conclusions)

| Number in paper | Value | Source |
|---|---|---|
| evaluable forecasts | 56 of 59 | Q0 `evaluable` |
| the 3 non-evaluable are published misses | S4 1030+41 2023-04; TXS 1530−131 2022-08-29 and 2025-06 | REV `C_not_evaluable` |
| R0 hits | 56/56 | Q0 |
| κ for R1–R4 | 0.23, 0.10, 0.34, 0.23 | Q0: 0.2260, 0.1044, 0.3441, 0.2310 |
| R3 agreement | 40 of 59 | Q0 `agreement` 0.6780 × 59 |
| R3: 14 of 19 published hits, 14 of 40 published misses | 14, 14 | REV `A_rule_selection.confusion_R3` |
| hits/evaluable R1–R4 | 41, 47, 28, 27 of 56 | Q0; N1 primary-grid |
| H_obs R1–R4 | 0.73, 0.84, 0.50, 0.48 | N1 primary-grid: 0.7321, 0.8393, 0.5000, 0.4821 |
| N1 mean ± sd R1–R4 | 0.71±0.06, 0.79±0.06, 0.47±0.04, 0.42±0.07 | N1: 0.7090±0.0598, 0.7877±0.0573, 0.4730±0.0450, 0.4180±0.0681 |
| "42%–79%" chance rates | 0.418–0.788 | same |
| excess in points | 2, 5, 3, 6 | H_obs − N1 mean: 0.023, 0.052, 0.027, 0.064 |
| excess in null sd | 0.4–0.9 | 0.39, 0.90, 0.60, 0.94 |
| p_N1 R1–R4 | 0.36, 0.19, 0.32, 0.17 | N1: 0.3579, 0.1921, 0.3151, 0.1664 |
| N2 PL mean (p) R1–R4 | 0.72 (0.46), 0.77 (0.13), 0.54 (0.75), 0.39 (0.12) | N2: 0.7151 (0.4565), 0.7711 (0.1319), 0.5423 (0.7542), 0.3935 (0.1159) |
| N2 BPL mean (p) R1–R4 | 0.71 (0.41), 0.78 (0.18), 0.61 (0.98), 0.41 (0.18) | N2: 0.7110 (0.4126), 0.7783 (0.1828), 0.6143 (0.9750), 0.4141 (0.1798) |
| "p = 0.12–0.98" (abstract), "p ≥ 0.12 against red noise" | min 0.1159, max 0.9750 | N2, R1–R4, both models |
| smallest / largest p of 20 N1 tests | 0.055 (R1, W = 0.10T) / 0.66 | N1: 0.0551 / 0.6628; NC `n1_robustness` |
| power a = 0.25, R1–R4 | 0.61, 0.62, 0.42, 0.90 | PW |
| power a = 0.5, R1–R4 | 0.96, 0.94, 0.89, 1.00 ("89%–100%") | PW |
| power a ≥ 1 | 1.00 for all | PW |
| false-positive rate (a = 0) | 0.07, 0.01, 0.01, 0.05 ("1%–7%") | PW |
| negative control p (shift 1) | 0.93, 0.80, 0.84, 0.76 | NEG: 0.9256, 0.7973, 0.8350, 0.7640 |

### Exploratory (Sec. 5.4 and X1 row of Table 1)

| Number in paper | Value | Source |
|---|---|---|
| X1 κ, hits, H_obs | 0.47, 16/56, 0.29 | X1: 0.4736, 16, 56, 0.2857 |
| X1 N1 mean ± sd, p | 0.29±0.06, 0.53 | X1: 0.2895, 0.0579, 0.5261 |
| X1 N2 PL / BPL mean (p) | 0.28 (0.51) / 0.34 (0.85) | X1: 0.2794 (0.5065) / 0.3412 (0.8482) |
| published 19/59 against X1 nulls | p = 0.27, 0.21, 0.57 | X1 `p_N1_authors`, `p_N2PL_authors`, `p_N2BPL_authors`: 0.2739, 0.2068, 0.5694 |
| X1 is the best pair | pairs: 0.31, 0.44, 0.26, 0.38, 0.23, 0.47 | REV `all_combo_kappas` |
| triple R1&R3&R4 | κ = 0.54 | REV `all_combo_kappas`: 0.5413 |
| triple differs from X1 only for one source (2 forecasts) | TXS 1452+516 | QV (rows where R3 & R4 = 1 and R1 = 0) |
| leave-one-source-out κ, combination family | 0.47 | REV `AND-combinations.kappa_leave_one_source_out` 0.4736 |
| R3 best in every fold | 30 of 30 | REV `R1-R4.loso_rule_counts` |
| bootstrap 95% interval of κ(R3) | 0.09–0.60 | REV `R1-R4.kappa_bootstrap_95`: 0.086, 0.604 |
| permutation: max κ ≥ 0.34 | 0.8% of shuffles | REV `R1-R4.perm_p_value` 0.0082 (4,000 shuffles) |
| negative control, 29 shifts: median p R1–R3 | 0.54, 0.45, 0.46 | REV `B_…`: 0.537, 0.446, 0.461 |
| … shifts with p < 0.05, R1–R3 | 2, 1, 0 ("at most 2") | REV: 0.069, 0.034, 0.000 × 29 |
| … R4 median p; shifts with p < 0.05; mean excess | 0.31; 3 of 29; 4 points | REV: 0.310; 0.103 × 29; 0.0407 |
| fitted forecasts, fixed T, minus random-phase | within 1 point | REV `D….difference_fixed_T_minus_real`: +0.000, −0.010, −0.003, −0.009 |
| fitted forecasts, best T, minus random-phase | 1–3 points | REV `D….difference_best_T_minus_real`: +0.018, +0.021, +0.034, +0.013 |

### Exploratory checks added in session 3 (Sec. 5.4, Table 2, abstract, Sec. 7, conclusion 4)

RX = `results/robustness_extra.json` / `.csv` (`scripts/robustness_extra.py`, run 2026-11-28);
RC = `results/referee_checks.json` (`scripts/referee_checks.py`, run 2026-11-29, 566 s, seed 20261129).

| Number in paper | Value | Source |
|---|---|---|
| Table 2 (all 18 cells) | min–max over R1–R4 | RC `P1_power`; rows written by `scripts/make_power_table.py` → `paper/table2_rows.tex` |
| 7 periodic, exact: a = 0.5 / a = 2 | 12%–39% / 31%–60% | RC `ideal \| periodic 7/30`: 0.16/0.32/0.12/0.39; 0.52/0.57/0.31/0.60 |
| 7 periodic, imperfect: a = 0.5 / a = 2 (abstract "10%–28%"; "at most 41%") | 10%–28% / 28%–41% | RC `realistic \| periodic 7/30`: 0.10/0.22/0.10/0.28; 0.31/0.40/0.28/0.41 |
| 15 periodic, imperfect: a = 0.5 / a = 2 | 19%–48% / 67%–82% | RC: 0.29/0.33/0.19/0.48; 0.67/0.77/0.72/0.82 |
| "fewer than two thirds" (7 periodic, exact, a = 2) | max 0.60 | RC |
| sanity: 30 periodic, exact, a = 0.5 | 0.88/0.92/0.90/1.00 | RC; registered run (other seed, PW) 0.96/0.94/0.89/1.00 |
| imperfect-forecast settings | period error 5% r.m.s., phase error 0.1T r.m.s. | `scripts/referee_checks.py` (P1) |
| Peñil et al. retain eight final candidates | 8 | their Table 3; T3 (8 sources) |
| binomial standard error "up to 5 points" | sqrt(0.25/100) = 0.05 | arithmetic |
| extra N1 tests | 20 | RX `ABC_summary.n_cells` (8 end date + 8 day + 4 R3) |
| their p range; largest κ | 0.024–0.86; 0.43 | RX `ABC_summary`: 0.0242, 0.8554, 0.4265 (R3, end MJD 60800) |
| R2, day 28 | p = 0.024, 50 of 56 hits | RX csv row `B_day_of_month / day 28 / R2` |
| R1, day 28 | p = 0.86 | RX csv: 0.855 |
| leave one source out, p range R1–R4 | 0.21–0.46, 0.07–0.25, 0.18–0.38, 0.10–0.29 | RX `D_leave_one_source_out`: 0.212–0.459, 0.069–0.255, 0.178–0.378, 0.105–0.294 |
| seeds: change of p "less than 0.015" | max 0.014 | RX `E_seed` against N1: R1 0.344–0.358 vs 0.358; R2 0.189–0.202 vs 0.192; R3 0.308–0.319 vs 0.315; R4 0.159–0.173 vs 0.166 |
| R4 against the 29 control pairings | control excess mean 4 points, s.d. 6; 11 of 29 at least as large | RX `F_negative_control_calibration.R4`: 0.0407, 0.0604, 11 (empirical p 0.40) |
| forecasts with window past the last bin; left | 11; 48 forecasts, 45 evaluable | RC `P3_drop_truncated` (first case): 59 − 48 |
| … p_N1 R1–R4; best κ | 0.27, 0.26, 0.19, 0.18; 0.41 (R3) | RC: 0.269, 0.261, 0.193, 0.179; 0.409 |
| forecasts with ±0.5T inside data | 36 (23 dropped); p = 0.28, 0.63, 0.38, 0.53 | RC `P3` (second case): 0.285, 0.634, 0.381, 0.527 |
| R4 in that subset | 14 of 34 hits (41%), N1 mean 41% | RC: 0.4118, 0.4099 |
| N2 with faintest bins censored: change of null mean | +0.2 to +0.5 points | RC `P4`: 0.7103→0.7144, 0.7693→0.7723, 0.5327→0.5347, 0.3920→0.3974 |
| … p_N2 R1–R4 (faintest censored / real pattern) | 0.46, 0.15, 0.70, 0.09 / 0.43, 0.17, 0.73, 0.12 | RC `P4` (300 simulations per source) |
| R3 against BPL, lower tail | 0.50 vs 0.61; p = 0.052 | N2; RX `G_two_sided_N2."BPL \| R3"`: p_lower 0.0519 (two-sided 0.104) |
| all-or-none fraction, R1–R4 (21 sources with ≥ 2 forecasts) | 62%, 67%, 62%, 52% | RC `P2_source_clustering`: 0.619, 0.667, 0.619, 0.524 |
| … N1 expectation; p | 54%, 64%, 61%, 49%; 0.26–0.48 | RC: 0.545, 0.639, 0.612, 0.493; 0.255, 0.434, 0.479, 0.424 |
| published verdicts: all-or-none sources | 13 of 21 (3 all, 10 none); 15 supported of 50 forecasts | RC `P2….published_verdicts` |
| … permutation mean; fraction ≥ 13 | 10.4; 13% | RC: 10.39; 0.126 (10,000 permutations; **not** a red-noise calibration, said so in the text) |
| fitted forecasts, fixed T: "between 0 and −1 point" | +0.000, −0.010, −0.003, −0.009 | REV (wording corrected: −0.0105 is not "within 1 point") |

### Part C (Sec. 6)

| Number in paper | Value | Source |
|---|---|---|
| public registration date | 2026-11-24 | `git log`: commit 6d53da4, 2026-11-24 15:17 +0800 |
| clarifications | no date given in the paper | `preregistration/2026-11-25_amendment_2.md` §6. The paper now says the amendment's commit date is the date from which they count (**the amendment is still an untracked draft**; the researcher must commit it before submission and before 2027-01-28) |
| windows open at registration; closed before it; earliest primary window | 8; 2 (closed 2026-10-27); 2026-12-31 | `--schedule` (run 2026-11-29): `win_lo_date` ≤ 2026-11-24 for 8 rows; amendment 2 §8 |
| S5 1044+71 Part B data cover the first 3–4 months of its windows | windows open 2025-07-31 and 2025-08-31; last bin centre MJD 60998 (2025-11-19, bin ends about 2025-12-04) | `--schedule`; DL `t_last` |
| primary set / all | 5 / 13 | `python src/score_preregistered.py --schedule`; predictions_2026.md §5 |
| first and last scoring dates | 2027-01-28 (two forecasts); 2030-01-15 | `--schedule` |
| dry-run numbers | see below | `results/partC_dryrun.json` |

Dry run (`results/partC_dryrun.json`, simulated light curves only, 100 samples per amplitude, 1,000 N1 draws;
values are fractions of samples with p < 0.05 for R1/R2/R3/R4; also in `results/partC_dryrun.log`):

| Amplitude (flux s.d.) | primary 5 | all 13 | one per source (8) |
|---|---|---|---|
| 0 (false-positive rate) | 0.01/0.00/0.00/0.03 | 0.10/0.04/0.02/0.15 | 0.07/0.00/0.00/0.07 |
| 0.5 | 0.00/0.00/0.00/0.06 | 0.24/0.14/0.11/0.46 | 0.16/0.00/0.02/0.32 |
| 1.0 | 0.03/0.00/0.00/0.20 | 0.43/0.32/0.17/0.80 | 0.28/0.15/0.04/0.68 |
| 2.0 | 0.16/0.02/0.00/0.28 | 0.80/0.77/0.53/0.98 | 0.66/0.69/0.12/0.93 |

| Number in paper | Value | Source |
|---|---|---|
| primary set, a = 2: "at most 28%"; R2 and R3 "at most 2%" | 0.16/0.02/0.00/0.28 | table above |
| all 13, a = 2: "53%–98%" | 0.80/0.77/0.53/0.98 | table above |
| all 13 false-positive rate "2%–15%" | 0.10/0.04/0.02/0.15 | table above (100 samples: standard error about 0.02–0.04) |
| one per source false-positive rate "0%–7%" | 0.07/0.00/0.00/0.07 | table above |
| "40%–80%" single-forecast chance | approximate range of N1 means in Table 1 (0.42–0.79) | N1 |


### Limitations (Sec. 7)

| Statement | Source |
|---|---|
| hash mismatch, exact reconstruction, byte-identical re-run | `preregistration/2026-11-25_amendment_2.md` §1; `results/sensitivity_fingerprinted_match/` |
| plan and results in the same public commit | `git log --stat 6d53da4` |
| short low-precision run before the full run (inferred) | file creation times, amendment 2 §1 |
| bending power-law fit on a bound for 4 of 30 sources | `results/psd_fits.csv`, model BPL: log f_b at its lower bound for 3 sources, β = 6 for 1 |
| effect-size and grid deviations | `preregistration/2026-11-22_amendment_1.md` items 3 and 5 |
| "a periodic minority could be missed": fewer than two thirds; at most 41% | RC `P1_power` (see the session-3 table above) |
| power 42%–90% at a quarter of the flux scatter | PW |
| eleven windows cut by the end date; R2 from p = 0.19 to 0.02 with day 28 | RC `P3`; RX (0.024) |
| arXiv v1 source read in full; published MNRAS page compared for Sec. 8.1, Table A7 and Table 3 (identical) | see "Published version of Peñil et al. (2026)" below |
| the eight final candidates: 5 have forecasts in Table A7, 8 forecasts, 7 supported; our rules 6–8 of 8 | A7 and T3 (PG 1553+113 3/3, S5 1044+71 1/1, OJ 014 1/1, S4 1144+40 2/2, 87GB 164812.2+524023 0/1); QV: R1 6, R2 8, R3 7, R4 7 of 8. Descriptive counts only, no p-value, because the subset was selected on these outcomes |
| "agreement with the forecasts was one of the reasons given for the choice" | Peñil et al. Sec. 9: the final sample is defined "after considering the results of" the periodicity and prediction sections; the two best candidates "also show overall consistency with published peak-time forecasts" |
| "we have not contacted the authors" | true on 2026-11-29 (`notes/email_penil_draft.md` not sent) |

## References (checked 2026-11-25; all re-checked 2026-11-29)

All 14 entries of `refs.bib` are now verified against a primary record (13 by DOI, Timmer & König from the ADS scan).

On 2026-11-29 every DOI was queried again on the Crossref API (title, journal, volume, first page,
year and author list compared with `refs.bib`), and the five arXiv numbers on the arXiv API.

| Key | Check |
|---|---|
| penil26 | Crossref doi:10.1093/mnras/stag1141: MNRAS 550 (3), stag1141, 2026; 6 authors match. arXiv:2606.15676 (API) matches title and authors. |
| rico25 | Crossref doi:10.1051/0004-6361/202452495: A&A 697, A35, 2025; 7 authors match. arXiv:2412.05812 matches (journal ref A&A 697, A35). |
| penil25c | Crossref doi:10.1093/mnras/staf1598: MNRAS 543 (3), 2880–2901, 2025; 6 authors match. arXiv:2509.14013 matches. Printed as "Peñil et al. 2025b" by the bibliography style. |
| penil25a | Crossref doi:10.1093/mnras/staf1108: MNRAS 541 (4), 2955–2977, 2025; 8 authors match. arXiv:2211.01894 matches. Cited once, in the first sentence of the Introduction ("e.g."). |
| abdollahi23 | Crossref doi:10.3847/1538-4365/acbb6a: ApJS 265 (2), 31, 2023; "The Fermi-LAT Lightcurve Repository"; first author Abdollahi. arXiv:2301.01607 matches. |
| vaughan16 | Crossref doi:10.1093/mnras/stw1412: MNRAS 461, 3145–3152, 2016; 8 authors match. |
| emmanoulopoulos13 | Crossref doi:10.1093/mnras/stt764: MNRAS 433, 907–927, 2013; 3 authors match. |
| vaughan10 | Crossref doi:10.1111/j.1365-2966.2009.15868.x: MNRAS 402, 307–320 (online 2009, volume year 2010). |
| cohen60 | Crossref doi:10.1177/001316446002000104: Educ. Psychol. Meas. 20, 37–46, 1960. |
| timmer95 | No DOI exists. **Verified from the primary record on 2026-11-29 (second attempt):** the scanned article was downloaded from ADS (`https://articles.adsabs.harvard.edu/pdf/1995A&A...300..707T`, 4 pages) and its first page was rendered and read: "Astron. Astrophys. 300, 707–710 (1995)", Research Note, "On generating power law noise", J. Timmer and M. König, received 12 December 1994, accepted 26 January 1995. The bibcode 1995A&A...300..707T is stamped on the page. The scan has no text layer, so this was read from the page image, not extracted as text. `refs.bib` agrees. |
| numpy | Crossref doi:10.1038/s41586-020-2649-2: Nature 585, 357–362, 2020; Harris, Millman, van der Walt, … |
| scipy | Crossref doi:10.1038/s41592-019-0686-2: Nature Methods 17, 261–272, 2020; Virtanen, Gommers, Oliphant, … |
| matplotlib | Crossref doi:10.1109/MCSE.2007.55: Comput. Sci. Eng. 9 (3), 90–95, 2007; Hunter. |
| pandas | Crossref doi:10.25080/Majora-92bf1922-00a: Proc. 9th Python in Science Conf., 56–61, 2010; McKinney. |
| (code only) North, Curtis & Sham 2002 | Crossref doi:10.1086/341527: Am. J. Hum. Genet. 71, 439–441 (checked 2026-11-25). Cited in `src/nulls.py`, not in the paper. |

## Do the cited papers say what the paper attributes to them? (checked 2026-11-29)

Each source was read directly: the arXiv LaTeX source for the eight papers that have one
(downloaded from arxiv.org/e-print on 2026-11-29 and kept outside the repository), the ADS scan
for Timmer & König. Cohen (1960) and the four software papers were not opened; they are cited only
as the standard reference for a named statistic or package.

| Sentence in the paper | Source text | Verdict |
|---|---|---|
| Intro: "about fifty jetted active galaxies, most of them blazars, with hints of periodic γ-ray emission on time scales of years" (rico25, penil25a, penil25c) | Peñil et al. 2026 Sec. 1: "we analyze 52 jetted AGN exhibiting periodicity hints at a local significance level of ≥2σ, as reported in" these three papers; 19 BL Lacs and 28 FSRQs of the 52. Rico et al.: "46 blazars as potential candidates", periods searched 1–6 yr. | **Text changed.** The old sentence ("several dozen blazars have been reported to brighten every one to five years") said more than the sources: two of the three papers are largely negative. |
| Intro: one search "finds no evidence for periodic signals" (penil25c) | Abstract: "we do not find any evidence for periodic signals in the 1492 jetted AGN γ-ray light curves"; Sec. 5: ten blazars with ≥2σ hints, "≈0σ post-trials". | OK (new sentence) |
| Intro: another finds "only a hint in PG 1553+113, with the other sources consistent with random variability" (penil25a) | Abstract: "a hint of periodicity in PG 1553+113 with a global significance of ≈1.8σ. For the remaining sources … statistically consistent with arising from stochastic variability." 24 blazars. | OK (new sentence) |
| Intro: red noise "can produce a few apparent cycles of a period by chance" (vaughan16) | Abstract: "From a few thousand simulations of steep spectrum ('red noise') stochastic processes, we find many simulations that display few-cycle periodicity". Sec. 4: such candidates arise at "∼1–2 per 1,000 simulations". | **Text softened** from "easily imitates two or three cycles". |
| Intro: the 59 peak times were "forecast from the first 12 yr (rico25, penil25c)" | Peñil et al. 2026 Sec. 8.1: "We first reassess the peak-time predictions of [Rico et al.] and [Peñil et al. 2025c] using the newly available ∼6 yr of monitoring beyond the original ∼12 yr dataset." Rico et al. Sec. 4.3: SSA-R forecasts for 28 candidates, "next four emission cycles", from data 2008–2021. Peñil et al. 2025c Sec. 5.2: sine-fit and phase-folding predictions for its ten ≥2σ blazars, 12 yr of data. | OK. Both papers do contain forecasts. |
| Intro: "forecast agreement is used as supporting evidence for their final candidates" | Peñil et al. 2026 Sec. 9, quoted in the limitations table above. | OK |
| Intro and Sec. 2: quotes and settings of Sec. 8.1; "some [predictions] are consistent with the new observations" | Their abstract: "we assess predictions from previous studies … and find that some are consistent with the new observations". Sec. 8.1 as quoted in `notes/penil2026_rules.md`. | OK |
| Sec. 5.4: Peñil et al. "retain only eight sources as final candidates (their Table 3)" | Abstract: "Only eight sources retain hints of periodic behavior at the ≥2σ local test statistics"; the candidates table has 8 rows. | OK |
| Sec. 3: LCR settings "described by Peñil et al.": 30-day bins, fixed photon index, TS ≥ 4, photon flux | Their Sec. 2: "we select 30-day binned LCs … we adopt a fixed photon spectral index and require a minimum detection significance of 2σ in each time bin." The flux type is not stated anywhere in the source. | **Text changed**: the paper now says the flux type is our choice and that TS ≥ 4 is our reading of "2σ". |
| Sec. 3: LCR citation (abdollahi23) | Abstract: LCR light curves "binned on timescales of 3 days, 7 days, and 30 days … generated through full likelihood analyses"; Sec. 3: results saved "for both the fixed and free photon index analyses", "user-selectable detection threshold". | OK |
| Sec. 4.2: the method of emmanoulopoulos13 "starts from Timmer & König (1995) noise and returns a series with a chosen power spectrum and a chosen flux distribution" | Sec. 1: "a simple method which combines the routine of TK95 and the iterative amplitude adjusted Fourier transform algorithm"; abstract: light curves "which match both the PSD and the PDF". | OK |
| Sec. 4.2: timmer95 | Abstract of the scan: an algorithm that randomises "both the phase and the amplitude of the Fourier transform" to produce (1/f)^β noise. | OK |
| Sec. 4.2: "maximizing the Whittle likelihood (vaughan10)" | Sec. 3: periodogram likelihood "sometimes known as the Whittle likelihood method"; used there for fitting power spectra. Vaughan uses it in a Bayesian analysis; we take the maximum only. | OK as a reference for the likelihood. |
| Sec. 4.1: Cohen's κ (cohen60) | not opened; standard reference (title "A Coefficient of Agreement for Nominal Scales"). | not checked beyond the title |

## Published version of Peñil et al. (2026) (checked 2026-11-29)

- **arXiv:** only v1 exists (arXiv API and abs page, 2026-11-29: "[v1] 14 Jun 2026", no later version,
  no journal reference on the abs page).
- **Journal:** MNRAS 550 (3), stag1141, open access (CC BY), published 2026-06-16 online
  (Crossref). The publisher's site refuses scripted downloads (HTTP 403 for the page and the PDF),
  so the PDF was **not** obtained. The HTML page
  (`https://academic.oup.com/mnras/article/550/3/stag1141/8709282`) was read through the
  WebFetch tool, which passes the page text to a small language model and returns its answers.
  This is an automated reading, not a direct one, and is weaker evidence than the arXiv source.
- **Table A7:** the reader returned all 59 rows (source, epoch, supported). Compared by script with
  `data/penil_tableA7.csv`: identical, in the same order, 19 supported.
- **Table 3:** the 8 rows returned (periods, significances, both forecast columns) equal
  `data/penil_table3_predictions.csv` (13 forecasts; compared by eye, row by row).
- **Sec. 8.1 rule:** same window (W = 0.20T), N_min = 2, observed peak = "the maximum flux within
  the window", tolerance max(60 d, 0.20T); the reader reported no flux threshold, no "high
  state" definition, no per-source T, no end date, and no chance baseline in Sec. 8. Same counts:
  19/59, 7/15/8 sources.
- **Consequence:** nothing changes. No sensitivity run was needed. The paper now says the published
  version agrees for these parts and says how it was read.
- **Left for the researcher:** open the journal PDF once and confirm Sec. 8.1 and the two tables by
  eye (2 minutes); the full text of the journal version was not compared with v1.

## Changes of 2026-11-29 (session 3: referee-style read)

- **Power claim qualified** (abstract, Sec. 4.3, 5.3, 5.4, 7, conclusions 3–4). The old text said the
  test "can detect periodic signals" (89–100% at a = 0.5). That holds only if all 30 sources are
  periodic and exactly in phase. With 7 of 30 periodic the power is 12–39% (10–28% with imperfect
  forecasts). The paper now says a periodic minority is not excluded.
- New exploratory paragraphs and Table 2 in Sec. 5.4 (see the session-3 table above).
- R4: the paper now also gives its excess against the 29 control pairings and without truncated forecasts.
- Sec. 6: no date is claimed for the uncommitted amendment; the S5 1044+71 overlap and the two
  windows that closed before registration are stated.
- Sec. 7: new items (arXiv v1 only; sinusoids only; end date an assumption; many exploratory analyses);
  "agrees only moderately" changed to "only weakly (κ = 0.34)".
- "differences within one percentage point" corrected to "between 0 and −1 percentage point".
- First sentence of the Introduction reworded so that it claims only what the cited titles support.
- Software now cited (numpy, scipy, pandas, matplotlib).
- No pre-registered number changed.

## Compilation (2026-11-29)

`cd paper && tectonic paper.tex` (tectonic 0.17.0 from Homebrew, AASTeX 6.31 from its bundle) compiles
without errors, undefined references or overfull boxes; 7 pages. Table 2 is a plain `table`
placed at the end of Sec. 5.4: as a `deluxetable` inside the two-column text it overflowed the
column and gave "float is stuck" warnings. The abstract is about 245 words (AAS limit 250).

## Submission material (prepared 2026-11-29; every item needs the researcher's approval)

### What the journals and arXiv require about AI use (official pages read on 2026-11-29)

**AAS Journals** — "Author Guidelines for Use of AI and LLMs in Manuscript Preparation",
`https://journals.aas.org/author-llm-guidelines` (posted 9 September 2026):
- AI cannot be an author: it "cannot take responsibility for the scientific content of an article".
- Disclosure is required at submission, whether or not AI was used; the statement names the tool
  and what it was used for, and is placed "at the end of the article". The page points to the
  GAIDeT taxonomy for listing delegated tasks. Undisclosed use is treated as "fraudulent
  misrepresentation".
- "Authors are responsible for the accuracy and nature of the content that they submit."
- Drafting text with an LLM is allowed only under supervision: LLMs "may not be used to generate
  any portion of a manuscript unsupervised"; authors must read, verify and edit all generated text.
- References: every reference must be checked to exist and be relevant; fictitious references are
  "regarded as a serious professional breach".
- Figures of research data: the authors must check them against the data and provide the data.
- The page makes no recommendation about AI for data analysis or for writing code.

**arXiv** — moderation policy, `https://info.arxiv.org/help/moderation/index.html`, section
"Policy for authors' use of generative AI language tools":
- authors must report "any significant use of sophisticated tools", including "text-to-text
  generative AI", "consistent with subject standards for methodology";
- "generative AI language tools should not be listed as an author";
- signing authors "take full responsibility for all its contents, irrespective of how the contents
  were generated".
- Not checked: the arXiv endorsement rules for a first submission to astro-ph (the page was not
  read). A first-time submitter without an institutional record normally needs an endorser.

**The Open Journal of Astrophysics** — its "For Authors" page could not be read by the tool
(empty page). From the managing editor's post of 18 May 2026 (`https://telescoper.blog/?p=84162`),
which quotes the new section: no blanket ban; use "must [be declared] in the acknowledgments
section"; if GenAI is used for calculation, analysis or data visualization the paper "must include
an account of what steps you have taken to test and validate these methods"; papers with
hallucinated references or embedded prompts "will not be accepted". **Secondary source; read the
journal's own page before submitting.**

**What this means for this paper (plain statement).** In this project the AI did not only edit:
it wrote the code, ran the analysis, made the figure and drafted the whole text in unattended
sessions. Under the AAS rule this is acceptable only if the author(s) then read, verify and edit
all of it, and say so. The statement below must not be used until that has actually been done.
An editor may still object to this degree of AI involvement; asking the editor before submitting
is an option the researcher may want to take.

### Suggested AI-use statement (for the researcher to edit and approve; NOT in the .tex files)

> **Use of generative AI.** Generative AI was used extensively in this work, and we describe it
> in full. An AI assistant (Claude, Anthropic; model "Claude Fable 5.2", and for the first
> session "[MODEL OF SESSION 1 — CONFIRM]") wrote the analysis code and its tests, wrote the
> analysis plan and its amendments from the author's instructions, ran the analysis and the
> simulations, produced Figure 1 from the result files, searched for and checked the references,
> and wrote the first draft of this text, in sessions between 2026 November 22 and 29, parts of
> them unattended. [NAME(S)] defined the question, directed the work, [read and checked the code
> and the analysis plan, re-ran the analysis, compared every number in the text with the result
> files, opened every reference, and read and edited the whole text — DELETE WHATEVER WAS NOT
> DONE]. The methods are validated in the paper itself by tests on simulated data (power and
> false-positive rates), a negative control, an independent re-run that reproduces the results
> byte for byte, and an automated check of the reported numbers against the result files; all of
> these are in the public repository. The AI tool is not an author and bears no responsibility
> for the results. The author(s) take full responsibility for the content of this paper.

Notes on this text: (1) the session-1 model name in the old draft ("Claude Opus 5.5") was never
verified; confirm it or write "an earlier Claude model". (2) Every claim about what the human
author(s) did must be true when the paper is submitted. (3) For AAS journals put it at the end of
the article (the `acknowledgments` block, where the placeholder is); for OJAp it must be in the
acknowledgments; for RNAAS the same text can be shortened to its first two and last two sentences.

### Suggested author-contribution wording

> [NAME] conceived the study, directed the analysis and takes responsibility for its content.
> [MENTOR NAME, if a co-author] advised on [SCOPE] and reviewed the manuscript. Code, analysis and
> the first draft were produced with an AI assistant as described in the statement on the use of
> generative AI.

Authorship is the researcher's decision. A co-author must have made a real contribution and must
agree to be listed; the AI is not listed.

### Keywords

Checked on 2026-11-29 against the official UAT list (`UAT_list.json` in
github.com/astrothesaurus/UAT, 2,411 concepts): Blazars (164), Gamma-ray sources (633), Time series
analysis (1916), Period search (1955), Red noise (1956), Supermassive black holes (1663). The first
four numbers of the old draft were right; Period search and Red noise were added. Other fitting
concepts if wanted: Active galactic nuclei (16), Astrostatistics (1882), Light curves (918).

### Zenodo archive and the data-availability sentence

Both .tex files carry `[ZENODO DOI --- TBD]`. To fill it:
1. Merge `research-plan` into `main` when the paper is final (`git checkout main && git merge research-plan && git push origin main`).
2. Log in at zenodo.org with the GitHub account → menu **GitHub** → switch on
   `brkh1222-byte/blazar-forecast-test`.
3. On GitHub: **Releases → Draft a new release**, tag `v1.0-partB`, target `main`, **Publish**
   (or `gh release create v1.0-partB --target main --title "Part B paper" --notes "Version used for the paper"`).
4. Zenodo makes the archive within minutes; copy the DOI from the Zenodo record (use the
   version DOI, not the "all versions" one) into both .tex files in place of `[ZENODO DOI --- TBD]`.
5. **Light curves.** `data/lcr/` is not in git, so the release will not contain the light curves,
   and the LCR may reprocess them later. Either upload a zip of `data/lcr/` to the same Zenodo
   record (it holds only public LCR data up to MJD 61000; five of the files are Part C sources,
   also only up to MJD 61000), or delete the words "with the light curves as downloaded" in
   `paper.tex`. Uploading is the better choice for reproducibility. Decision for the researcher.

### Venue: which version goes where

| | `paper/paper.tex` (full) | `paper/rnaas.tex` (short) |
|---|---|---|
| Length | about 4,750 words of body text, 1 figure, 2 tables, 8 pages | about 980 words of body text + 142-word abstract, 1 figure, no table, 3 pages |
| Fits | AJ or ApJ (AASTeX 6.31 two-column, as it is); OJAp | RNAAS (limit: 1,500 words, an abstract, one figure or table) |
| Review | peer review | "moderated but not edited", not peer reviewed |
| Cost (official AAS page, 2026 rates) | AJ/ApJ: about 14 text quanta (350 words each) + 3 for the figure and tables = about 17 quanta → Tier 1 (≤ 30 quanta): **US$1,425**. The page describes no waiver. | **no charge** |
| OJAp | arXiv overlay: the paper must be on arXiv (astro-ph) first. Cost: **not established** — a search result quotes the journal's page as "not free, but … relatively inexpensive", while DOAJ lists no charges; check the journal's page. | — |

Assessment (the choice is the researcher's):
- **RNAAS fits best if there is no funding.** Its stated scope includes "null results" and
  "comments and clarifications", it is free, fast and indexed by ADS. It is not peer reviewed,
  which matters for how the result will be received.
- **The full paper is the better scientific record** (it carries the limitations, the exploratory
  checks and the Part C plan). It can be posted on arXiv alongside an RNAAS note, or sent to OJAp
  or AJ. All of these routes need arXiv access or a fee.
- The short version cannot hold Table 1, the Part C dry run or most of the limitations; it points
  to the repository for them.
- For MNRAS (where the original paper appeared) the text would have to be moved to the MNRAS
  class; not prepared.

## Changes of 2026-12-18 (plain-language abstract; background section)

- Abstract of `paper.tex` rewritten in plain language, without colons; every number is unchanged
  and `scripts/check_paper_numbers.py` still passes (38 checks). It is now about 345 words, above the
  AAS limit of 250: shorten it before submitting to an AAS journal (a preprint has no such limit).
- New Section 1.1, "Background from first principles" (11 short paragraphs); the old Introduction
  is now Section 1.2. It adds no result and no new reference. Numbers in it come from the paper
  body (12 yr, 17.3 yr, the +-0.20 T window covering 40% of a cycle, p < 0.05) or are textbook facts
  stated without a citation, for the author to check: SMBH masses of millions to billions of solar
  masses; Fermi-LAT observing since 2008 and scanning the whole sky about every three hours; LAT
  photons (100 MeV and up in the LCR) carry tens of millions of times the energy of a visible photon;
  blazars are the most numerous known class of extragalactic gamma-ray sources.
- AI-use statement (both versions): "It wrote and debugged the analysis scripts, edited." became
  "It wrote and debugged the analysis scripts."
- `paper.tex` now compiles to 9 pages (was 8); `rnaas.tex` is unchanged at 3 pages.

## Open items in the draft

- `[AUTHORS — TBD]`, `[AFFILIATION — TBD]`, `[AI-USE STATEMENT — TBD]`.
- `[ZENODO DOI --- TBD]` in both versions (see "Zenodo archive" above).
- Venue: two versions are ready, `paper.tex` (full) and `rnaas.tex` (short); see "Venue" above.
- The amendment that Sec. 6 and Sec. 7 refer to (amendment 2) is not committed yet.
- If the researcher registers the additional Part C test (amendment 3 draft), add one sentence to
  Sec. 6 of `paper.tex`; a suggested sentence is in `notes/STATUS.md`.

## Changes of 2026-12-30 (short version)

- `paper.tex` rewritten in the shorter, plainer style of the author's bh-outburst-decay v3 and gaia-dr4-periodic-quasars v4:
  9 pages to 5. No analysis changed. Every number was already in the long version (git 6d30022), except the worked
  example in Sec. 2 (0.20 x 1000 d = 200 d). The five data rows of Table 1 are identical. All citations are kept.
- The abstract, the opening of the Introduction and "Why I chose this method" follow the author's PDF of 2026-12-30.
- The full text of the exploratory checks moved to `notes/additional_checks.md`, which the paper cites.
  Section numbers in the audit above refer to the long version.
- `scripts/check_paper_numbers.py` follows the new wording; it still derives the values from `results/`.
- Both .tex files: the Zenodo placeholder was removed, and the AI statement was replaced by the author's disclosure of
  2026-12-30, shortened. The author confirms it before release.
- Before release: commit amendment 2 (cited twice) and `notes/additional_checks.md` (cited once).

## Added 2026-12-30: the additional Part C test (amendment 3)
| Number in Section 6 | Value | Source |
|---|---|---|
| Detection, wave of half the scatter, additional test | 76% | `results/partC_additional_dryrun.json`, case A, a = 0.5, detrended: 0.7575 |
| False-alarm rate | 4%-6% | same file, a = 0, five cases: 0.044-0.058 |
| Registered test, one forecast per source, same samples | at most 36% | same file, a = 0.5: R4 0.3575 |
| Registered test, all 13, R4; its false-alarm rate | 54%; about 10% | same file: 0.5425; 0.105 |

