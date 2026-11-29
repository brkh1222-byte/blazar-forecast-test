# DRAFT email to the Peñil et al. group — NOT SENT

> Status: draft only. Nobody has been contacted. The researcher decides whether, when and in
> what words to send it. Revised 2026-11-29: numbers updated to the final Part B results (chance rates 42-79%, 29% for the
> post hoc rule); shortened.
> Check before sending: the corresponding author's current address on the MNRAS paper
> (doi:10.1093/mnras/stag1141); whether to attach the draft note; the sender block.

**To:** Dr. Pablo Peñil (corresponding author)
**Subject:** Question about the forecast check in Sec. 8.1 of your 2026 MNRAS paper (stag1141)

Dear Dr. Peñil,

I am an independent researcher, and I am writing about your paper "Gamma-ray periodicity in
jetted AGNs: revisiting periodicity candidates with >17 years of Fermi-LAT data" (MNRAS 550,
stag1141; arXiv:2606.15676). I have been comparing the forecast result of Section 8 (19 of 59
predicted high states supported) with what randomly shifted forecasts and red-noise simulations
would give, and I would like to reproduce your scoring exactly before I draw any conclusion.

From Section 8.1 I understand that
- the window is [t_pred − W, t_pred + W] with W = 0.20 T;
- the observed peak is the maximum flux in that window, at t_obs;
- a forecast is compatible if |t_obs − t_pred| ≤ max(60 d, 0.20 T).

Read literally, every evaluable forecast would be compatible, because t_obs always lies inside
the window. Since 40 of the 59 forecasts are marked as not supported, I must be missing a step.
I tried four simple readings on Light Curve Repository data (maximum not at the window edge; a
local maximum; a flux threshold; the maximum of the whole cycle within the tolerance). The best
of them agrees with Table A7 only weakly (Cohen's κ = 0.34), so I cannot reproduce your verdicts.
Could you tell me:

1. What additional condition decides that a forecast is not supported? (For example a flux
   threshold that defines a "high state", or a search window wider than 0.20 T.)
2. The period T and the reference epoch used for each source in Table A7, in particular for the
   sources with a single forecast.
3. The end date of the light curves used for Table A7, and whether they are the public LCR
   light curves (30-day bins, fixed index, TS ≥ 4) without further processing.
4. Whether you would be willing to share the script, or the list of t_obs values, used for
   Section 8.1.

The reason I ask is that the chance hit rate depends strongly on the exact rule: 42% to 79% for
the four rules I tried, and 29% for a combination that agrees better with your table. Without
your rule I cannot say what the chance rate is for your 32%, and I do not want to publish a
comparison that tests my reading instead of your method.

I have a draft note and the code, and I would be glad to send you both before I post anything.
I have also written down in advance how I will score the new forecasts of your Table 3 as the
data arrive, and I am happy to share that plan too. I will of course acknowledge your help.

Thank you for your time.

Best regards,
[YOUR NAME]
Independent researcher
[YOUR EMAIL]

[Optional last line, if you want to disclose it here as the paper will: "The analysis code and
the draft were prepared with an AI assistant (Claude) under my direction, and I am responsible
for their content."]
