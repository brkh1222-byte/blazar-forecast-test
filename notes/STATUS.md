# STATUS (kept current by the piloting agent)

Last update: 2026-11-29, end of session 3. Branch `research-plan` (pushed). `main` is untouched.

## Where this project is (plain-language summary, 2026-11-29)

**Roughly 85% of the way to a submittable Part B paper; about 60% of the whole project.**
Part C (the test of the new forecasts) cannot finish before 2030 because it waits for future
Fermi data; its code is ready. What is left for the paper is mostly the researcher's part:
reading and editing it, and the decisions listed below.

**Finished**
- The check that the original authors did not already do this work (they did not).
- The main analysis (Part B). Result: the published rule cannot be reproduced, and under every
  rule we tried the forecasts succeed about as often as chance.
- An independent re-run that gives exactly the same numbers, and the explanation of the one
  file whose fingerprint did not match (it only gained an extra exploratory rule).
- Extra checks of the analysis, including the ones a sceptical referee would ask for. None
  overturns a result, but one changes how the result must be worded (next point).
- **The main caveat, found in session 3:** our "chance is enough" result is about the 30 sources
  taken together. If only a few of them (say 7) were truly periodic, our test would usually not
  notice. The paper now says this in the abstract, the limitations and the conclusions.
- Code to score the new forecasts, tested on made-up data only.
- A full paper draft that now compiles to a 7-page PDF (`paper/paper.pdf`), with a list of where
  every number comes from (checked twice) and references checked against Crossref and arXiv.

**Not finished**
- One reference (Timmer & König 1995) could not be read from the ADS page by a script; it is
  confirmed only through other sources. Open the ADS record once in a browser.
- The published MNRAS text of Peñil et al. was not compared with the arXiv version we read.
- The matching rule of the original authors is still unknown (only they can tell us).

**Needs the researcher**
1. Read and commit `preregistration/2026-11-25_amendment_2.md` (still an untracked draft; the
   paper points to it).
2. Decide whether to register a stronger Part C test before 2027-01-28 (the registered one
   has very little power).
3. Decide whether to send the email to the original authors (`notes/email_penil_draft.md`).
4. Choose the venue (short RNAAS note or full paper), the author list and the AI-use statement,
   and check the current AAS and arXiv rules on AI use.
5. Read the paper (`paper/paper.pdf`) and edit it.

## How to resume
1. `git checkout research-plan`; read this file.
2. Environment: `.venv/` (git-ignored). Recreate with
   `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt`;
   tests: `.venv/bin/python -m pytest -q` (27 pass, about 1 minute).
3. Never `git add` anything under `preregistration/` (the researcher commits those).
4. Never download LCR data for a Part C source before its scoring date
   (`python src/score_preregistered.py --schedule`). The cache holds nothing after MJD 60998.

## Waiting for the researcher
1. **Read and commit `preregistration/2026-11-25_amendment_2.md`** (untracked draft). The paper
   and notes refer to it.
2. **Part C power** (amendment 2 §7): the registered primary test of 5 forecasts can almost never
   reject. Decide before 2027-01-28 whether to register an additional, more powerful test.
3. **Email to the authors** (`notes/email_penil_draft.md`): not sent. Their rule would close T2.2.
4. **Venue and authorship**: the draft is roughly 4,000 words on 7 pages (RNAAS allows 1,500
   words); `[AUTHORS — TBD]`, `[AFFILIATION — TBD]`, `[AI-USE STATEMENT — TBD]`. The current AAS
   and arXiv policies on generative AI have not been checked by the agent.
5. **Read and edit the paper.** In particular: is the new wording of the power caveat (abstract,
   Sec. 7, conclusion 4) what you want to say? Are the claims attributed to Rico et al. (2025)
   and Peñil et al. (2025a, 2025c) right (the agent verified the references, not their content)?
6. Open the ADS record of Timmer & König (1995A&A...300..707T) once to confirm the reference.
7. Before submission: UAT keyword numbers, a Zenodo DOI for the repository.
8. Merge `research-plan` into `main` when satisfied.

## What session 3 did (2026-11-28 and 2026-11-29)
- The previous pilot was stopped on 2026-11-28 in the middle of `scripts/referee_checks.py`
  (only "simulated" in its log, no JSON). On 2026-11-29 the script was reviewed (no error
  found) and run to completion (566 s): `results/referee_checks.json`, `.log`.
- `src/score_preregistered.py`: `PREREG_DATE` is now 2026-11-24, the date of the public commit
  `6d53da4` (was 2026-11-22, the date written in the plan). The primary set of five forecasts is
  the same for both dates, so `results/partC_dryrun.json` is unaffected and was not re-run;
  `--schedule` and the 27 tests were re-run and pass.
- **Result that changes a claim: power for a periodic minority** (exploratory). The registered
  power check (89–100% at half the flux scatter) made all 30 sources periodic and exactly in
  phase. With 7 of 30 periodic the power is 12–39% at a = 0.5 and 31–60% at a = 2; with a 5%
  period error and a 0.1 T phase error, 10–28% and 28–41%. With 15 of 30 and imperfect forecasts:
  19–48% and 67–82%. The paper no longer says "the test can detect periodic signals" without
  this qualification.
- Other exploratory checks, none of which changes a conclusion
  (`results/robustness_extra.json`, `results/referee_checks.json`): end date, day of month and
  R3 threshold (20 N1 cells, p = 0.024–0.86; one below 0.05: R2 with day 28; largest κ 0.43);
  leave one source out (p = 0.07–0.46); five other seeds (p changes by < 0.015); R4 measured
  against the 29 control pairings (11 of 29 at least as large) and without truncated forecasts
  (excess gone, p = 0.53); N2 with the faintest bins censored (p = 0.09–0.70); source-level
  clustering (none beyond chance; p = 0.26–0.48 against N1).
- Referee-style read of the paper: the changes are listed in `paper/notes.md`, "Changes of
  2026-11-29". No pre-registered number changed.
- Second pass on every number (all agree with the result files; one wording corrected) and on
  every reference (13 DOIs on Crossref, 5 arXiv numbers; Timmer & König still not machine-read
  from ADS).
- The paper compiles with tectonic 0.17.0 (`cd paper && tectonic paper.tex`): 7 pages, no
  errors, undefined references or overfull boxes. `paper/paper.pdf` is committed.
- `preregistration/2026-11-25_amendment_2.md` (untracked draft): a paragraph with the outcome
  of the referee checks was added to §8. Not committed (only the researcher commits it).

## What session 2 established
- **The brief was out of date about git.** All of session 1 (including `preregistration/`) had
  been committed by the researcher on 2026-11-24 15:17 +0800 (`6d53da4`) and pushed to `main`.
- **`src/match.py` hash mismatch: solved exactly.** Removing the X1 additions from the current
  file reproduces the fingerprinted SHA-256. Re-running Part B with that file gives byte-identical
  outputs (`results/sensitivity_fingerprinted_match/`). Details and the time line: amendment 2 §1.
- **Things amendment 2 also records:** plan and results share one public commit (§2); MJD 61000
  is 2025-11-21, not 11-24 (§3); the triple R1&R3&R4 has κ = 0.54, above X1 (§4); a probable
  `--quick` run preceded the full run (§1).
- **Gate T1.1 re-done from the arXiv LaTeX source:** no chance baseline in Peñil et al. Tables
  in `data/` match the source exactly.
- **Part B numbers stand:** best κ = 0.34 (R3), no primary rule; N1 p = 0.36, 0.19, 0.32, 0.17;
  N2 p = 0.12–0.98; power 89–100% at half the flux scatter.
- **Review (exploratory, `results/review_partB.json`):** κ of R3 is not inflated by selection
  (bootstrap 0.09–0.60); N1 is lenient for R4 (negative control over 29 shifts: median p 0.31);
  forecasts fitted to red noise gain 0–3 points over random-phase ones; 4 of 30 bending
  power-law fits sit on a bound. No bug was found that changes a Part B number.
- **Part C:** `src/score_preregistered.py` written, tested, dry-run on simulated data only.
  First scoring 2027-01-28 (S5 1044+71 SSA-R, TXS 0518+211 phase folding); last 2030-01-15.
- **References:** 8 of 9 verified on Crossref; Timmer & König (1995) has no DOI and was not
  machine-checked (see session 3).
- **Paper:** `paper/paper.tex` is a full draft; `paper/notes.md` lists each number with its source.

## Known weaknesses / not done
- The pooled test has little power against a periodic minority (see session 3); this is a limit
  of the design, stated in the paper, not something more runs can fix.
- No test of single sources or of the eight final candidates of Peñil et al. was made. It was
  left out on purpose: those candidates were chosen partly because their forecasts agreed, so a
  hit rate for them would be biased upward.
- The power simulations use sinusoids only (no quasi-periodic or flare-like signals).
- The published MNRAS version of Peñil et al. was not compared with arXiv v1.
- `data/candidates.csv` (T1.2) was never built; not needed for v2.
- The LCR name of PKS 0215+015 is unverified (cannot check before its scoring date).
- No N2 variant re-runs the SSA / phase-folding forecast methods on simulations (only a sinusoid proxy).
- `src/config.py` still carries the wrong date comment for MJD 61000 (left so its hash matches).
- PROPOSAL.md still describes the old plan, timeline and author line; it was not edited.

## Next technical steps (no researcher input needed)
- On or after 2027-01-28: `python src/score_preregistered.py --score` (scores only what is due).
- If the authors state their rule: implement it in `src/match.py` as a new rule, record it in an
  amendment, and re-run `scripts/run_partB.py`.

## Handover note (2026-11-29, end of session 3)

Nothing is running and nothing is half-finished. The working tree is clean except for
`preregistration/2026-11-25_amendment_2.md`, which is an untracked draft that only the researcher
may commit. All session-3 work is committed and pushed on `research-plan`. The next step is the
researcher's (list above). Standing rules: quality over speed; no pre-registration file or
amendment is committed by an agent; no emails sent; no Part C light curve is downloaded before
its scoring date; `main` is not touched.
