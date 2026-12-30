# STATUS (kept current by the piloting agent)

Last update: 2026-11-30, end of session 3 (second part). Branch `research-plan` (pushed). `main` is untouched.

## Where this project is (plain-language summary, 2026-11-30)

**About 90% of the way to a submittable Part B paper; about 65% of the whole project.**
Everything an agent can do without the researcher's decisions is done. The remaining 10% of the
paper is the researcher's own part: reading and checking it, and the choices listed below.
Part C (the test of the new forecasts) cannot finish before 2030 because it waits for future
Fermi data; its code is ready.

**Finished**
- The check that the original authors did not already do this work (they did not), now also
  against the published journal version: the rule and both tables are the same as on arXiv.
- The main analysis (Part B). Result: the published rule cannot be reproduced, and under every
  rule we tried the forecasts succeed about as often as chance.
- **The main caveat:** this is a result about the 30 sources taken together. If only a few of them
  (say 7) were truly periodic, our test would usually not notice. The paper says so.
- An independent re-run that gives exactly the same numbers, and many extra checks; none
  overturns a result.
- Two versions of the paper, both compiled: the full one (`paper/paper.pdf`, 8 pages) and a short
  one for RNAAS (`paper/rnaas.pdf`, 3 pages).
- Every reference checked against its original record, and every statement the paper attributes
  to another paper checked in that paper's own text (three sentences were corrected).
- A script that re-derives the headline numbers of both versions from the result files; it runs
  with the tests.
- For Part C: the registered test, and a ready-to-register proposal for a second, much more
  sensitive test (in simulations it finds a moderate signal 76% of the time instead of 0–36%).
- The journals' and arXiv's rules on AI use, read from their official pages, with a suggested
  AI-use statement; keywords; the data-availability text.

**Not finished, and why**
- The matching rule of the original authors is still unknown. Only they can tell us (email not sent).
- The journal PDF of Peñil et al. could not be downloaded by a script; the journal web page was
  read through an automated reader instead. A two-minute look by eye is still worth it.
- The Open Journal of Astrophysics author page and its fees could not be read.

**Update 2026-12-30:** the paper was shortened from 9 pages to 5 (see `paper/notes.md`, "Changes of 2026-12-30"). Items 6
(AI statement) and 7 (Zenodo placeholder) below are done in the text; the author still has to confirm the disclosure.

## The only things left are the researcher's

Each line gives the exact command or place.

1. **Read the paper and make it yours.** `open paper/paper.pdf paper/rnaas.pdf`. The AAS rule is
   that AI-drafted text must be read, verified and edited by the author. Points worth your
   attention are listed in `paper/notes.md` ("Changes of 2026-11-29", "Do the cited papers say…").
2. **Commit amendment 2** (the paper refers to it), after reading it:
   ```
   cd ~/Desktop/blazar-forecast-test
   open preregistration/2026-11-25_amendment_2.md      # read; delete the "Not yet reviewed" sentence at the top
   git add preregistration/2026-11-25_amendment_2.md
   git commit -m "Amendment 2: hash mismatch, commit record, Part C clarifications"
   git push origin research-plan
   ```
3. **Additional Part C test: yes or no, before 2027-01-28.** Read
   `preregistration/2026-11-29_amendment_3_DRAFT.md` (§2 is the test, §4 its limits, §5 the exact
   commands for yes and for no). If yes, also add to Section 6 of `paper/paper.tex`, after the
   sentence ending "is not over-read.":
   > On [DATE], before any forecast could be scored, we registered an additional test that uses
   > the whole light curve of each source after the forecast was made: the rank correlation
   > between the flux and a cosine template that peaks at the forecast time, pooled over the eight
   > sources and compared with randomly shifted templates. In simulations it keeps its nominal
   > false-positive rate and detects a sinusoid of half the flux scatter in 76\% of samples,
   > against at most 36\% for the registered test. Both tests will be reported.
4. **Email to the authors: send or not.** Text: `notes/email_penil_draft.md` (not sent; it was
   edited on 2026-11-29 by someone other than this agent and that edit is not committed). Check
   the corresponding author's address on the MNRAS page first. If they answer with their rule,
   it goes into `src/match.py` as a new rule with a new amendment.
5. **Venue** (comparison with fees in `paper/notes.md`, "Venue"): RNAAS (free, not peer reviewed,
   use `paper/rnaas.tex`) or a refereed journal (use `paper/paper.tex`; AJ/ApJ about US$1,425).
6. **AI statement.** (Author block done on 30 Nov: Berkh Jadamba, Independent researcher. The full paper's subtitle was changed the same day, at the author's request, to "Chance Baselines for 59 Published Forecasts and a Registered Test of 13 New Ones"; the title no longer names Peñil et al.) Replace
   `[AI-USE STATEMENT — TBD]` in the chosen .tex file. A suggested statement and the rules it
   must satisfy are in `paper/notes.md`, "Submission material". Confirm the model name used in
   session 1.
7. **Zenodo DOI.** Steps in `paper/notes.md`, "Zenodo archive" (merge to `main`, switch the
   repository on at zenodo.org, publish a GitHub release, paste the DOI into both .tex files;
   decide whether to upload `data/lcr/`).
8. **Two quick looks by eye:** the journal PDF of Peñil et al. (Sec. 8.1, Table A7, Table 3) at
   `https://doi.org/10.1093/mnras/stag1141`; and, for arXiv, whether you need an endorser for astro-ph.
9. After any edit: `cd paper && tectonic paper.tex && tectonic rnaas.tex`, then
   `.venv/bin/python -m pytest -q` (34 tests; one of them checks the paper's headline numbers).
10. Merge when satisfied: `git checkout main && git merge research-plan && git push origin main`.

## How to resume
1. `git checkout research-plan`; read this file.
2. Environment: `.venv/` (git-ignored). Recreate with
   `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt`;
   tests: `.venv/bin/python -m pytest -q` (34 pass, about 1 minute).
3. Never `git add` anything under `preregistration/` (the researcher commits those).
4. Never download LCR data for a Part C source before its scoring date
   (`python src/score_preregistered.py --schedule`). The cache holds nothing after MJD 60998.

## What the second part of session 3 did (2026-11-29 and 2026-11-30)
- **References.** Timmer & König (1995) verified from the scanned article on ADS (A&A 300,
  707–710). All 14 references now rest on a primary record.
- **Attributed claims.** The arXiv sources of Rico et al. (2025), Peñil et al. (2025a, 2025c,
  2026), Vaughan et al. (2016), Emmanoulopoulos et al. (2013), Vaughan (2010) and Abdollahi et al.
  (2023) were read. Three sentences said more than their sources and were corrected: the first
  sentence of the Introduction (two of the three cited searches are largely negative), the
  Vaughan et al. sentence ("easily imitates" → "can produce … by chance"), and the LCR settings
  (Peñil et al. do not state the flux type; "TS ≥ 4" is our reading of their "2σ"). Table in
  `paper/notes.md`.
- **Published version.** arXiv has only v1. The MNRAS page, read through an automated reader,
  gives the same Sec. 8.1 rule, the same 59 rows of Table A7 (compared by script) and the same
  Table 3. Nothing changes; no sensitivity run was needed.
- **Final candidates.** The paper now explains why the eight final candidates are not tested
  separately (they were selected partly on forecast agreement; 7 of their 8 forecasts are marked
  supported, which cannot be tested fairly with these data).
- **Part C, additional test (proposal only).** `src/score_preregistered.py` has a second test
  behind `--dry-run-additional` and `--score-additional`; the registered commands are unchanged.
  Dry run on simulated data (`results/partC_additional_dryrun.json`, 1,000 samples per
  false-positive rate, 400 per power): false-positive rate 4.4–5.8%, also when the forecasts are
  fitted to the red noise itself; power 76% / 99% / 100% at a = 0.5 / 1 / 2 (registered
  one-per-source test: 0–36% / 6–69% / 16–91%); with imperfect forecasts 57% / 85% / 97%. The same
  run confirms that the registered test of all 13 forecasts has a false-positive rate of about
  10% for R1 and R4. Draft amendment: `preregistration/2026-11-29_amendment_3_DRAFT.md` (untracked).
- **Policies.** AAS Journals author guidelines on AI (posted 9 September 2026), arXiv moderation
  policy and (second-hand) the OJAp rule were read; summary, suggested AI-use statement and
  author-contribution wording in `paper/notes.md`. UAT keywords checked against the official list.
- **RNAAS version.** `paper/rnaas.tex`: about 980 words plus a 142-word abstract, one figure.
- **Number check.** `scripts/check_paper_numbers.py` (38 checks, both versions) is part of the
  test suite. Figure 1 regenerated from its script: the PNG is identical byte for byte; the PDF
  differs only in its embedded creation date, so the committed PDF was kept.
- `PROPOSAL.md` carries a dated note that it is no longer the current plan.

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
- The published MNRAS version of Peñil et al. was compared only for Sec. 8.1 and the two tables, and only through an automated reader of the web page.
- `data/candidates.csv` (T1.2) was never built; not needed for v2.
- The LCR name of PKS 0215+015 is unverified (cannot check before its scoring date).
- No N2 variant re-runs the SSA / phase-folding forecast methods on simulations (only a sinusoid proxy).
- `src/config.py` still carries the wrong date comment for MJD 61000 (left so its hash matches).
- PROPOSAL.md still describes the old plan, timeline and author line; it was not edited.

## Next technical steps (no researcher input needed)
- On or after 2027-01-28: `python src/score_preregistered.py --score` (scores only what is due).
- If the authors state their rule: implement it in `src/match.py` as a new rule, record it in an
  amendment, and re-run `scripts/run_partB.py`.

## Handover note (2026-11-30, end of session 3)

Nothing is running and nothing is half-finished. All work is committed and pushed on
`research-plan`, except three files that are deliberately not committed: the two drafts under
`preregistration/` (only the researcher commits there) and `notes/email_penil_draft.md`, which was
changed on 2026-11-29 23:17 by someone other than this agent and was left as found. The next step
is the researcher's (list at the top). Standing rules: quality over speed; no pre-registration
file or amendment is committed by an agent; no emails sent; no Part C light curve is downloaded
before its scoring date; `main` is not touched.
