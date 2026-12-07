# Reply to Dr Bryan's comments of 16 November 2026 on the proposal defence slides

Prepared 7 December 2026. Deck: https://claude.ai/artifact/PNQnHfZgoEkA8Cq8LQFLxA
(the original link, https://claude.ai/artifact/4RuYVim5WsRqG5aQLYJGas, now shows the same slides).
The proposal document was revised in the same pass, so the slides and Table 1.1 agree.

## Summary

| # | Slide | Comment | What was changed | Where |
|---|---|---|---|---|
| 1 | 5 (RO3) | "How do you evaluate on RO3. It is not very clear on that. I am unsure if that is needed as an RO." | RO3 is now a dataset objective: it constructs a 7-day smartwatch beat-interval dataset from post-stroke survivors and evaluates it. Slide 5 states why it is an objective | Slides 5, 12, 13, 17; proposal Table 1.1 and Section 3.5 |
| 2 | 5 (RO3) | "If you feel it is necessary maybe you can clarify why. If you evaluate must ensure the benchmarking model." | The reason and the benchmarks are now stated (see below) | Slide 17 ("Judged against"); slide 13 (RO3 row); proposal Section 3.5 |
| 3 | 5 (RO4) | "Too long. I recommend reducing it to one simple sentence." | RO4 is one sentence. Parts (a) and (b) are kept as the two parts of the method, not in the objective | Slide 5; proposal Table 1.1 and Section 1.3 |
| 4 | 5 | "Another thing I can think of is dataset building using watches can be a RO" | Adopted as the new RO3 (same change as comment 1) | As comment 1 |
| 5 | 19 | "Highlight/bold the results that you want to concentrate." | The two results are in red: AUROC of 0.995 or higher on every device, and recall falling to 45% on MIMIC-III. One caveat bullet moved to the notes. Slide 20 treated the same way (60.9% against 8.8%; 78.5% against 60.0%) | Slides 19, 20 |
| 6 | 22, 23 | "Slide 22 and 23 can merge and make it concise." | Merged into one slide, "Risks, Ethics and Data Access" (five principal risks, the fallback, three lines on ethics, data access and reproducibility). The full tables are kept as backup slides C4 and C5 | Slide 22; Appendix C4, C5 |

The main talk is now 24 slides (was 25).

## Objective wording, old and new (for confirmation)

| | Before | After |
|---|---|---|
| RQ3 | Can a 7-day smartwatch protocol in post-stroke survivors yield enough analysable and stable data to compute a per-day ESVEA classification? | Can a 7-day smartwatch protocol in post-stroke survivors produce a beat-interval dataset with enough analysable and stable data to compute a per-day ESVEA classification? |
| RO3 | To evaluate the deployability of a 7-day smartwatch protocol in post-stroke survivors by analysing data yield, threshold computability and day-to-day stability against pre-specified progression criteria. | To construct a 7-day smartwatch beat-interval dataset from post-stroke survivors and evaluate its data yield, threshold computability and day-to-day stability against pre-specified progression criteria. |
| RO4 | To evaluate and validate the substitution of a smartwatch-derived ectopy estimate for the ECG-derived count: (a) ESVEA reclassification under simulated device losses, and (b) agreement with score-based selections in post-stroke survivors. | To evaluate and validate the substitution of a smartwatch-derived ectopy estimate for the ECG-derived count in ESVEA classification and patient selection. |

RQ4, H1, H2 and H3 are unchanged. The cohort, sample size (recruit about 40, analyse at least 34), protocol and schedule are unchanged.

## Why RO3 is kept as an objective

To our knowledge, no available dataset holds device-reported beat intervals with per-beat quality flags from post-stroke survivors (Pulsewatch holds raw PPG from a different device). The second part of RO4 (agreement with clinical risk scores) cannot be run without this dataset, and the first part takes its coverage pattern from it.

## How RO3 is evaluated

The cohort has no concurrent ECG, so accuracy cannot be scored in RO3. The dataset is evaluated in three ways:

1. judged against pre-specified traffic-light progression criteria: the proportion of participants with at least 3 valid days, red at 50% or below, amber 51 to 74%, green 75% or above (Lewis et al., 2021); and
2. described beside published figures: watch worn on 21.2 of 30 days after stroke (Ding et al., 2023), 71.5% analysable smartwatch PPG over 24 hours (Merschel & Reinhardt, 2022), and ESVEA in 25.3% of a stroke cohort (Haeusler et al., 2025; plausibility check only).

3. used to benchmark models: the frozen RO2 estimator is run on the dataset beside published models re-implemented for RO2 (the Poincaré rule, Han et al., 2020; GRU-D, Che et al., 2018; a transformer, Hu et al., 2022) and a delete-and-scale estimator using a percent-deviation filter (Karlsson et al., 2012). The models are compared on the share of days with a reportable estimate, day-to-day stability (ICC(2,1)) and agreement in ESVEA class (Cohen's κ).

This compares reliability, not accuracy. Results reported in other papers on other cohorts are quoted as context only, because their data and task differ. Accuracy benchmarking remains in RO2 (classical, rule-based and sequence baselines, with ablations) and in the first part of RO4 (against ECG labels).

## One point to confirm

Benchmark models in RO3 can be compared on reliability only, because the cohort has no reference count. Please confirm this is the comparison intended in comment 2.

## Also stated, for transparency

A de-identified release of the dataset with a data descriptor will be sought, subject to ethics approval and participant consent. It is not promised in the proposal.
