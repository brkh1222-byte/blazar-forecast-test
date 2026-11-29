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
| arXiv v1 read, published MNRAS text not compared | `notes/penil2026_rules.md` |
| "we have not contacted the authors" | true on 2026-11-29 (`notes/email_penil_draft.md` not sent) |

## References (checked 2026-11-25; all re-checked 2026-11-29)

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
| timmer95 | No DOI exists. A&A 300, 707 (1995), "On generating power law noise". **Still not read from ADS itself:** on 2026-11-29 the ADS abstract page (1995A&A...300..707T) returned an empty page to a script (it needs JavaScript or an API token) and the scanned-article page gave nothing. Independent support: the documentation of the CRAN packages RobPer (`TK95`) and astrochron (`pwrLaw`) cites "Timmer, J. and König, M. (1995) On Generating Power Law Noise. Astronomy and Astrophysics, 300, 707–710" (web search, 2026-11-29), and session 1 found it in the Crossref reference lists of emmanoulopoulos13 and vaughan16. The researcher should open the ADS record once in a browser before submission. |
| numpy | Crossref doi:10.1038/s41586-020-2649-2: Nature 585, 357–362, 2020; Harris, Millman, van der Walt, … |
| scipy | Crossref doi:10.1038/s41592-019-0686-2: Nature Methods 17, 261–272, 2020; Virtanen, Gommers, Oliphant, … |
| matplotlib | Crossref doi:10.1109/MCSE.2007.55: Comput. Sci. Eng. 9 (3), 90–95, 2007; Hunter. |
| pandas | Crossref doi:10.25080/Majora-92bf1922-00a: Proc. 9th Python in Science Conf., 56–61, 2010; McKinney. |
| (code only) North, Curtis & Sham 2002 | Crossref doi:10.1086/341527: Am. J. Hum. Genet. 71, 439–441 (checked 2026-11-25). Cited in `src/nulls.py`, not in the paper. |

Not verified: whether each cited paper says what the sentence citing it claims was checked only for
penil26 (read in source) and for the standard methods papers from general knowledge. The
researcher should confirm (a) the claims attributed to rico25 and penil25c (that they contain the
forecasts tested), which rest on Peñil et al.'s own description, and (b) that penil25a, cited only
as an example of reported periodicity candidates, fits that sentence (its title and abstract were
not read beyond the Crossref/arXiv metadata).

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

## Open items in the draft

- `[AUTHORS — TBD]`, `[AFFILIATION — TBD]`, `[AI-USE STATEMENT — TBD]`.
- Venue: the draft is roughly 4,000 words (crude count of the body text) on 7 pages; RNAAS allows 1,500 words.
- The amendment that Sec. 6 and Sec. 7 refer to is not committed yet.
- UAT keyword numbers and the Zenodo DOI are unchecked/missing.
