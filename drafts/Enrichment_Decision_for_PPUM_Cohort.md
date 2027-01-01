# Enrichment: should the PPUM cohort focus on patients likely to have ESVEA?

**Status:** draft for supervisor and clinician review, 2 January 2027. Not yet applied to `proposal/source/content.txt`.
**Companion to:** `drafts/Cohort_Eligibility_and_Risk_Score_Rule.md`, which holds the full criteria.
**Evidence:** found through Consensus. Papers were read as abstracts and selected passages, not all in full. Check the full text before citing a paper in the thesis.

---

## 1. Answer in brief

**Do not enrich the main PPUM cohort. Recruit consecutive patients. If more ESVEA cases are wanted, recruit more patients.**

1. The cohort tests whether the watch works after stroke. That result does not depend on how many patients have ESVEA.
2. The gain is small. Limiting the cohort to age 60 or over adds an estimated 2 to 3 ESVEA cases among 34.
3. The cost is real. It removes about 41% of eligible patients and makes the comparison with risk scores (RO4b) unfair.
4. Analysing 44 consecutive patients instead of 34 gives about the same number of ESVEA cases without that bias.

The focus on high ectopy belongs in RO1 and RO2, where the beats are labelled (Section 7).

---

## 2. Background: what enrichment is

Enrichment means using a patient characteristic to choose participants who are more likely to show the thing being studied. Three types are described for clinical trials (Viele & Girard, 2021):

| Type | Who is chosen | Example for this study |
|---|---|---|
| **Prognostic** | People at high risk of the event | Patients likely to have ESVEA |
| **Predictive** | People more likely to benefit from a treatment | Not applicable, as no treatment is tested |
| **Practical** | People who can be measured reliably | Patients able to wear and charge the watch |

**The question here is about prognostic enrichment.** The cohort already uses a mild form of practical enrichment, because participants must be able to wear the watch (criterion I6).

### When prognostic enrichment is a good choice

It was developed for trials whose statistical power depends on the number of events. Choosing high-risk patients can then reduce the sample size (Viele & Girard, 2021). Even a marker with modest accuracy can help in some settings (Kerr et al., 2017).

Five points should be weighed before using it: sample size, time to enrol, cost, generalisability and ethics (Kerr et al., 2017).

---

## 3. Does the PPUM cohort need enrichment?

Each part of the study was tested with one question: **would more ESVEA cases improve this result?**

| Part | What it measures | Does it need more ESVEA cases? |
|---|---|---|
| **RO3, main result** | Share of participants with at least 3 valid days | **No.** It depends on wear and signal quality |
| **RO3, stability** | Day-to-day stability of the daily count | **Partly.** A wider range of counts helps, but low counts are needed too |
| **RO3, ESVEA proportion** | How common ESVEA is, as a plausibility check | **No. Enrichment would spoil it**, because the proportion would be raised by design |
| **RO4b** | Agreement between watch-based and score-based selection | **Yes, but** enriching by age or score biases the comparison (Section 5) |
| **Accuracy of the count** | Error against labelled beats | **Not measured at PPUM**, which has no reference count. It is measured in RO2 |

**Patients without ESVEA are still informative.** The thesis estimates a daily count, not only a yes or no class. In MonDAFIS, 98.1% of patients had at least one premature atrial beat in 24 hours, with a median of 50 (Thießen et al., 2026). A patient with 50 beats per day tests whether the estimator stays low when it should.

---

## 4. Ways to enrich, and what each would cost

| Option | Evidence that it finds more ESVEA | Problem for this study | Decision |
|---|---|---|---|
| **Age 60 or over** | Patients with ESVEA were older: 72.3 against 63.9 years (Haeusler et al., 2025) and 75.2 against 71.5 years (Wasser et al., 2025) | Removes about 41% of eligible patients; weakens the age-based scores in RO4b | Not used |
| **High risk score** | Median CHA₂DS₂-VASc was 5 with ESVEA and 4 without, with overlapping ranges (Haeusler et al., 2025) | The scores are the comparators in RO4b, so they cannot also select the patients | Not used |
| **Enlarged left atrium or high natriuretic peptide** | Both were associated with AF (Weber-Krüger et al., 2026); a link with ESVEA was not checked | RO4b also tests whether ESVEA is related to these markers, so selecting on them would distort that result. Many patients may have no result | Not used |
| **Stroke with no cause found** | Slightly commoner with ESVEA: 64% against 58% (Wasser et al., 2025) | The difference is too small to be useful, and it excludes most other ischaemic strokes | Not used |
| **High ectopy on an existing Holter** | The most direct method | The watch is meant to help where Holter is scarce; only patients who already had a Holter could join | Not used for entry; record the count if available |
| **Recruit more consecutive patients** | The number of cases rises with the sample | More recruitment time and watches | **Preferred** |

### What a large trial did

Find-AF 2 is the closest example of using ESVEA to direct monitoring. It recorded a 24-hour Holter in patients aged 60 or over, and ESVEA decided how intensively patients in the intervention group were monitored. **It did not exclude patients without ESVEA.** They made up 78% of the 5,227 patients enrolled (Wasser et al., 2025). The trial separated the groups after enrolment rather than selecting one of them.

The trial did limit age to 60 or over, and its authors state that this limits generalisability (Wasser et al., 2025).

---

## 5. What enrichment would do to the numbers

### 5.1 Number of ESVEA cases

| Design | Analysed | Expected with ESVEA | Likely range | Eligible Malaysian patients kept |
|---|---:|---:|---:|---:|
| **Consecutive, 18 or over (current plan)** | 34 | 8.9 | 4 to 14 | 100% |
| Age 60 or over | 34 | 11.4 | 6 to 17 | 59% |
| **Consecutive, 18 or over, larger sample** | 44 | 11.5 | 6 to 17 | 100% |

*Estimates. They use the MonDAFIS means and standard deviations for age (Haeusler et al., 2025) and a Malaysian hospital with mean age 62.75 (SD 12.08) years (Loh et al., 2022), assume normally distributed ages, and leave out patients with AF found on monitoring. The likely range is the central 95% of a binomial distribution. ESVEA here means the full MonDAFIS definition: 480 or more beats per day, or a run of 10 to 29 seconds.*

**How to read this table:**

- **Chance matters more than the age limit.** The ranges for the first two rows overlap almost completely. An enriched sample of 34 could easily contain fewer ESVEA cases than a consecutive one.
- **Counting beats alone gives fewer cases.** With the main threshold of 480 beats per day only, 21.7% of MonDAFIS patients qualified (Haeusler et al., 2025). That is about 7 of 34, or 10 of 44.
- **The estimate for age 60 or over may be too high.** In Find-AF 2, 22% of patients aged 60 or over had ESVEA (Wasser et al., 2025). That trial used a stricter definition (an average of 30 or more beats per hour, or a run of 20 or more beats) and one day of recording, so the figures cannot be compared directly.
- **The rate at PPUM is unknown.** In a Turkish hospital with no age limit, 12 of 77 patients (15.6%) had ESVEA under a definition close to that of Find-AF 2 (Eravci et al., 2026).

### 5.2 Number of patients to recruit

- **Larger sample:** analysing 44 would need about 52 recruited, if the same share is lost as in the current plan (40 recruited to analyse 34). That is 12 more.
- **Age limit:** screening would need to reach about 1.7 times as many patients, because only about 59% would qualify. A published example of enrichment with a modest marker also needed 1.7 times the screening (Collins et al., 2026).

### 5.3 Effect on RO4b

Age is an important part of scores such as AS5F. If everyone is older, age separates patients less well, and the scores look worse for a reason unrelated to their true value.

| Cohort | How well age alone separates ESVEA from no ESVEA (AUC) |
|---|---:|
| 18 or over | 0.69 |
| 50 or over | 0.66 |
| 60 or over | 0.61 |

*Simulated from the MonDAFIS means and standard deviations for age. An AUC of 0.5 is no better than chance.*

An age limit would therefore weaken the risk scores before they are compared with the watch, and would favour the watch unfairly.

---

## 6. Evidence that selected samples mislead

| Finding | Source |
|---|---|
| If enrichment is not accounted for, estimates of sensitivity, specificity and AUC may be substantially biased. Correcting for it changes their precision | Pinsky and Gallas (2012) |
| Across 6,909 accuracy studies, a higher share of affected patients went with higher sensitivity and lower specificity | Murad et al. (2023) |
| Studies that did not enrol consecutive patients reported better accuracy (relative diagnostic odds ratio 1.5; 95% confidence interval 1.0 to 2.1) | Rutjes et al. (2006) |
| Excluding otherwise eligible patients may reduce how widely results apply | Collins et al. (2026) |

**Limit of this evidence:** the first three sources concern accuracy studies, and the PPUM cohort does not measure accuracy. They support the general principle and would apply directly if the data were later used in an accuracy study. The reasons specific to this cohort are in Sections 3 and 5.

---

## 7. Where the focus on high ectopy belongs

The idea of focusing on high ectopy is sound. It fits the parts of the thesis that have labelled beats.

| Part | How high ectopy is already covered |
|---|---|
| **RO1** | Tests whether the loss of premature beats after filtering changes with ectopy burden (H1) |
| **RO2** | Reports the calibration of the daily count across burden levels |
| **RO4a** | Simulates watch data losses and checks how often ESVEA status changes |

**Recommendation:** report RO2 results separately for patients below and above 480 beats per day. This shows how the estimator performs in ESVEA without selecting patients at PPUM.

**The labelled data already contain enough cases to do this.** The proposal's preliminary analysis (Section 4.2) found 67 of 298 Icentia11k patients (22.5%) at or above 480 beats per day. That is more ESVEA-level patients than any PPUM design in Section 5 could provide. Icentia11k is not a stroke cohort, so this covers the performance of the count, not its use after stroke.

---

## 8. Decision and rules

1. **Recruit consecutive eligible patients** aged 18 or over, without selecting by age, score, stroke cause or known ectopy.
2. **Analyse at least 34, and aim for 44 if PPUM can recruit about 52.** The minimum stays at 34, because it comes from the main feasibility result.
3. **Fix the target before recruitment starts.** Do not continue recruiting only because few ESVEA cases have appeared.
4. **Record** age, risk-score components, stroke cause and any existing Holter count, so that results can be described by group.
5. **Describe** results for under 60 and 60 or over, without testing for differences.
6. **Report the number of ESVEA cases with its confidence interval**, and state that RO4b rests on few cases.

### If supervisors still prefer enrichment

Keep the consecutive cohort intact and add a separate group:

1. Complete the consecutive cohort of at least 34 first.
2. Then recruit an additional group aged 60 or over, labelled as enriched from the start.
3. Leave the additional group out of the main RO3 result and out of any estimate of how common ESVEA is.
4. Report RO4b for the consecutive cohort first, and the combined group only as an extra analysis.
5. Describe the additional group in the ethics application and the protocol.

**Expect little from it.** Ten additional patients aged 60 or over would give about 3.3 ESVEA cases, against about 2.6 from ten more consecutive patients. This is why more consecutive patients are preferred.

---

## 9. Likely questions at the defence

| Question | Answer |
|---|---|
| Why not choose patients likely to have ESVEA? | This cohort tests whether the watch works in ordinary post-stroke patients. That does not need more ESVEA cases, and selection would bias the comparison with risk scores |
| Will there be enough ESVEA cases? | About 7 to 9 of 34 are expected, depending on the definition. This is enough to describe, not to prove, so RO4b is descriptive |
| Are patients without ESVEA wasted? | No. Each gives a daily count and wear data, and shows whether the method wrongly reports high ectopy |
| How do you know it works in high ectopy? | That is tested in RO2 on labelled beats. In the preliminary sample, 67 of 298 patients were at or above 480 beats per day |
| What if very few cases appear? | The main result is unaffected. The number is reported with its confidence interval, and RO4b is limited accordingly |

## 10. Text ready for the proposal

> Participants are recruited consecutively rather than enriched for a high probability of ESVEA. Enrichment can improve efficiency when statistical power depends on the number of events (Viele & Girard, 2021), but the primary outcome of RO3 is the proportion of participants with at least three valid days, which does not depend on ESVEA status. Selection by age or clinical risk score would also raise the observed ESVEA proportion by design and weaken the age-based scores that serve as comparators in RO4b. Estimates from enriched samples may be substantially biased if the selection is not accounted for (Pinsky & Gallas, 2012). Performance at high ectopy burden is therefore examined in RO2, where beat labels are available.

## 11. Points to confirm

1. **Whether PPUM can recruit about 52 patients** within the study period, and how many watches are available.
2. **Whether supervisors accept few ESVEA cases** in RO4b as a stated limitation.
3. **Whether to add the split at 480 beats per day to the RO2 analysis plan**, which now refers to burden levels without naming this cut-off.

---

## 12. References

Each entry links to its Consensus record.

- Collins, J. E., Smith, K. C., Selzer, F., Katz, J. N., & Losina, E. (2026). Evaluating the utility of prognostic enrichment in clinical trials: Applications to clinical trial design in osteoarthritis. *Osteoarthritis and Cartilage, 34*(5), 753–760. https://doi.org/10.1016/j.joca.2026.02.005 [Consensus](https://consensus.app/papers/details/w:fd3a24e1-d34d-46c3-9629-3ddd494f1b28/?utm_source=claude_desktop)
- Eravci, O., Yasar, S., & Gormel, S. (2026). Atrial fibrillation detection and supraventricular ectopy on Holter monitoring during inpatient stroke evaluation. *Azerbaijan Journal of Cardiovascular Surgery, 7*(3), 79. https://doi.org/10.5455/azjcvs.2026.11.018 [Consensus](https://consensus.app/papers/details/w:0381c42b-76d1-405e-97fa-aa92a1fb6be7/?utm_source=claude_desktop)
- Haeusler, K. G., Tütüncü, S., Fiessler, C., Jawad-Ul-Qamar, M., Kunze, C., Schurig, J., Dietzel, J., Krämer, M., Petzold, G. C., Royl, G., Helberg, T., Thomalla, G., Nabavi, D. G., Röther, J., Laufs, U., Veltkamp, R., Heuschmann, P. U., Kirchhof, P., Olma, M. C., & Endres, M. (2025). Excessive supraventricular ectopic activity in patients with acute ischemic stroke is associated with atrial fibrillation detection within 24 months after stroke: A predefined analysis of the MonDAFIS study. *Journal of the American Heart Association, 14*(2). https://doi.org/10.1161/jaha.123.034512 [Consensus](https://consensus.app/papers/details/w:05c003b9-a1b2-4862-9a0b-ac1719a5fb67/?utm_source=claude_desktop)
- Kerr, K. F., Roth, J., Zhu, K., Thiessen-Philbrook, H., Meisner, A., Wilson, F. P., Coca, S., & Parikh, C. R. (2017). Evaluating biomarkers for prognostic enrichment of clinical trials. *Clinical Trials, 14*(6), 629–638. https://doi.org/10.1177/1740774517723588 [Consensus](https://consensus.app/papers/details/w:b4248fc2-85ca-477b-9af9-b11444278e2f/?utm_source=claude_desktop)
- Loh, H. C., Ganasegeran, K., Lim, Y. F., & Looi, I. (2022). Comparison among demographics, risk factors, clinical manifestations, and outcomes of stroke subtypes: Findings from a Malaysian stroke-ready hospital. *Neurology Asia, 27*(1), 25–34. https://doi.org/10.54029/2022kdt [Consensus](https://consensus.app/papers/details/w:30fe4e23-43e3-4367-90af-853846f44a68/?utm_source=claude_desktop)
- Murad, M. H., Lin, L., Chu, H., Hasan, B., Alsibai, R. A., Abbas, A. S., Mustafa, R. A., & Wang, Z. (2023). The association of sensitivity and specificity with disease prevalence: Analysis of 6909 studies of diagnostic test accuracy. *Canadian Medical Association Journal, 195*(27), E925–E931. https://doi.org/10.1503/cmaj.221802 [Consensus](https://consensus.app/papers/details/w:d750133c-221b-4e71-9513-08c5bf97f9e3/?utm_source=claude_desktop)
- Pinsky, P. F., & Gallas, B. (2012). Enriched designs for assessing discriminatory performance: Analysis of bias and variance. *Statistics in Medicine, 31*(6), 501–515. https://doi.org/10.1002/sim.4432 [Consensus](https://consensus.app/papers/details/w:224c21f2-4dde-4333-80f6-0a3ab07cee9b/?utm_source=claude_desktop)
- Rutjes, A. W. S., Reitsma, J. B., Di Nisio, M., Smidt, N., van Rijn, J. C., & Bossuyt, P. M. M. (2006). Evidence of bias and variation in diagnostic accuracy studies. *Canadian Medical Association Journal, 174*(4), 469–476. https://doi.org/10.1503/cmaj.050090 [Consensus](https://consensus.app/papers/details/w:f9f797fa-cf32-49cd-8251-e155d494b07d/?utm_source=claude_desktop)
- Thießen, N., Olma, M. C., Tütüncü, S., Jawad-Ul-Qamar, M., Kunze, C., Thomalla, G., Nabavi, D. G., Röther, J., Laufs, U., Veltkamp, R., Heuschmann, P. U., Kirchhof, P., Endres, M., Haeusler, K. G., & Schnabel, R. B. (2026). Holter-ECG findings after acute ischemic stroke and TIA: A systematic analysis of the MonDAFIS randomized trial. *Scientific Reports, 16*(1), Article 16812. https://doi.org/10.1038/s41598-026-54603-z [Consensus](https://consensus.app/papers/details/w:0e9662ef-0be5-4c83-b88a-ecc4a21e333c/?utm_source=claude_desktop)
- Viele, K., & Girard, T. D. (2021). Risk, results, and costs: Optimizing clinical trial efficiency through prognostic enrichment. *American Journal of Respiratory and Critical Care Medicine, 203*(6), 671–672. https://doi.org/10.1164/rccm.202009-3649ed [Consensus](https://consensus.app/papers/details/w:54bdfc47-eb96-49f9-9c5d-6be1e053be0a/?utm_source=claude_desktop)
- Wasser, K., Uhe, T., Schäbitz, W.-R., Köhrmann, M., Dichgans, M., Brachmann, J., Laufs, U., Gelbrich, G., Petroff, D., Prettin, C., Michalski, D., Pelz, J., Kraft, A., Etgen, T., Soda, H., Bethke, F., Schellinger, P. D., Althaus, K., Hamann, G. F., . . . Hlavac, O. (2025). Baseline characteristics of patients with acute ischaemic stroke included in the randomised controlled Find-AF 2 trial. *Neurological Research and Practice, 7*(1). https://doi.org/10.1186/s42466-025-00399-8 [Consensus](https://consensus.app/papers/details/w:8230d023-f35d-444f-b125-222f65252d6c/?utm_source=claude_desktop)
- Weber-Krüger, M., Zapf, A., Protsenko, E., Liman, J., Hamann, G. F., Kermer, P., Wasser, K., Uphaus, T., Gröschel, S., Gröschel, K., & Wachter, R. (2026). Evaluation of predictors indicating paroxysmal atrial fibrillation in patients with acute ischemic strokes: The Find-AF randomised trial. *Neurological Research and Practice, 8*(1). https://doi.org/10.1186/s42466-026-00471-x [Consensus](https://consensus.app/papers/details/w:e59c76c2-0053-42ef-95c7-1afd7e9ea8d3/?utm_source=claude_desktop)

### Consensus searches

- Enriched designs and accuracy: [View these results in Consensus](https://consensus.app/quick/?q=enriched+designs+diagnostic+accuracy+studies+spectrum+bias+prevalence+effect+on+sensitivity+specificity&utm_source=claude_desktop)
- Predictors of ESVEA after stroke: [View these results in Consensus](https://consensus.app/quick/?q=predictors+of+excessive+supraventricular+ectopic+activity+after+ischaemic+stroke%3A+age%2C+left+atrial+size%2C+NT-proBNP%2C+hypertension&utm_source=claude_desktop)
- Prognostic enrichment: [View these results in Consensus](https://consensus.app/quick/?q=prognostic+enrichment+strategy+clinical+trial+patient+selection+advantages+limitations+generalisability+recruitment+screening&utm_source=claude_desktop)
- Find-AF 2: [View these results in Consensus](https://consensus.app/quick/?q=Find-AF+2+trial+design+intensive+rhythm+monitoring+stroke+patients+60+years+ESVEA+high+risk+intensified+monitoring+rationale&utm_source=claude_desktop)
- Enriched designs: Pinsky and Gallas: [View these results in Consensus](https://consensus.app/quick/?q=Enriched+designs+for+assessing+discriminatory+performance%3A+analysis+of+bias+and+variance+Pinsky+Gallas&utm_source=claude_desktop)
