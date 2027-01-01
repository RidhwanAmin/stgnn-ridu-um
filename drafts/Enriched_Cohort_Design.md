# Enriched cohort design for the PPUM study (RO3 and RO4b)

**Status:** draft for supervisor and clinician review, 2 January 2027. Not yet applied to `proposal/source/content.txt`.
**Changes to the earlier criteria:** age rises from 18 to 60 (I3) and a new criterion, I7, is added. All other criteria in `drafts/Cohort_Eligibility_and_Risk_Score_Rule.md` stay the same.
**Evidence:** found through Consensus and read as abstracts and selected passages. Check the full text before citing a paper in the thesis.

---

## 1. The cohort in one sentence

> Adults **aged 60 or over**, discharged home and within 90 days of an ischaemic stroke or TIA, with no known AF, whose **routine hospital records already show extra atrial beats or an enlarged left atrium**.

The atria are the two upper chambers of the heart, where these extra beats begin. The cohort selects patients whose atrium already shows signs of trouble, because they are more likely to have ESVEA.

| Feature | Design |
|---|---|
| Type | Single enriched cohort, prospective and observational |
| Entry | Two gates: age 60 or over, then at least one atrial sign (Route A, B or C) |
| Size | Recruit about 40 to analyse at least 34 |
| Mix | At least 20 of the 40 through Route A or C, which both show the extra beats directly |
| Measurement | Garmin watch for 7 days at home, with no concurrent ECG |
| Expected ESVEA | About **16 of 34**, against about 7 of 34 without enrichment (Section 5) |

---

## 2. How a patient enters the cohort

| Step | Question | If yes | If no |
|---|---|---|---|
| **1** | Ischaemic stroke or TIA, home within 90 days, no known AF, and all other criteria met? | Go to 2 | Not eligible |
| **2** | **Gate 1:** aged 60 or over? | Go to 3 | Not eligible |
| **3** | Is there a routine Holter or telemetry report with at least 20 hours analysed? | Go to 4 | Go to 5 |
| **4** | **Route A:** 120 or more premature atrial beats per 24 hours, or a run of 20 or more beats? | **Enrol through Route A** | **Not eligible**, even if Route B or C is met |
| **5** | **Route C:** at least one premature atrial beat on a routine 12-lead ECG? | **Enrol through Route C** | Go to 6 |
| **6** | **Route B:** enlarged left atrium on the routine echocardiogram? | **Enrol through Route B** | Not eligible |

Every patient who passes step 1 is entered in a screening log, including those not enrolled.

---

## 3. Gate 1: age 60 or over

ESVEA becomes more common with age. In Find-AF 2, all patients had an ischaemic stroke and were aged 60 or over (Wasser et al., 2025):

| Age | Patients | With ESVEA | Share |
|---|---:|---:|---:|
| 60 to 69 | 2,230 | 306 | 13.7% |
| 70 to 74 | 1,112 | 253 | 22.8% |
| 75 or over | 1,885 | 593 | 31.5% |

*Percentages calculated from the published counts.*

**Why 60:**

1. **It is a published risk boundary.** An expert consensus classes stroke patients under 60 as low risk for undetected AF (cited in Weber-Krüger et al., 2026).
2. **The evidence for the next gate starts at 60.** Find-AF randomised, which tested ectopy and left atrial size, included only patients aged 60 or over.
3. **Enough patients remain.** About 59% of ischaemic stroke patients at a Malaysian hospital would qualify (estimated from Loh et al., 2022).

**Why not 75:** the ESVEA rate is higher, but only about 16% of the same Malaysian patients would qualify (estimate). Gate 2 raises the rate with less loss.

---

## 4. Gate 2: at least one atrial sign (I7)

| Route | Criterion | Where it is found | Why it points to ESVEA |
|---|---|---|---|
| **A. Ectopy already seen** | **120 or more** premature atrial beats per 24 hours, **or** a run of **20 or more** beats | Routine Holter or telemetry report | The most direct sign. Ectopy also separated patients with and without AF best (AUC 0.75) in Find-AF randomised (Weber-Krüger et al., 2026) |
| **B. Enlarged left atrium** | Left atrial volume index **above 35 mL/m²**, or diameter **45 mm or more** if the index is not reported | Routine echocardiogram | A larger left atrium was linked to more premature atrial beats in 1,148 adults (Heckbert et al., 2021) |
| **C. Extra atrial beat on the ECG** | **One or more** premature atrial beats on any 12-lead ECG from the index admission up to enrolment, confirmed by a clinician | Routine 12-lead ECG, which the national guideline requires for every stroke or TIA patient (Malaysian Society of Neurosciences, 2020) | An ECG lasts only about 10 seconds, so catching a beat by chance suggests that they are frequent (Section 4.1) |

### 4.1 Why each cut-off

| Cut-off | Reason |
|---|---|
| **120 beats per day** | Below 120 is the published low-risk range (Weber-Krüger et al., 2026). **480 is not used for entry**, because one day of recording is unreliable: a single day found only 44.6% of people who had ESVEA on any of 14 days (Måneheim et al., 2023). Using 480 would miss patients whose high days were not recorded, and would select patients on the same value the study estimates |
| **Run of 20 or more beats** | The high-risk value in the same consensus (Weber-Krüger et al., 2026) |
| **Volume index above 35 mL/m²** | Used in ischaemic stroke patients, where it was linked to later AF (Schroeder et al., 2025) |
| **Diameter 45 mm or more** | The high-risk value in the consensus (Weber-Krüger et al., 2026) |
| **One beat on a 12-lead ECG** | At 480 beats per day, a beat occurs about every 3 minutes, so a 10-second ECG would catch one only about 5% of the time. At 50 beats per day it is about 0.6%. In my simulation, about 90% of patients with a beat on the ECG had 480 or more per day at that time. In a meta-analysis, this finding was also linked to later AF (risk ratio 3.71; Berry-Noronha et al., 2023) |

**A normal ECG does not rule out ESVEA.** In the simulation, one ECG caught only about 11% to 30% of patients with 480 or more beats per day. An ECG with no extra beat therefore never excludes a patient; the next step is checked instead. The ARCADIA authors also state that a beat on a 12-lead ECG "likely indicates a higher burden" of premature atrial beats, but they did not measure the daily count (Elias et al., 2025). **No study was found that measured how well a beat on the ECG predicts ESVEA**, so Route C rests on this calculation and that expert view.

### 4.2 Precedent for this design

ARCADIA enrolled stroke patients without AF who had **at least one atrial sign** from a short list that included left atrial size (Kamel et al., 2024). This design uses the same "at least one" rule and adds ectopy, because ectopy is what this thesis measures.

### 4.3 Keeping the ESVEA signal clean

| Sign | Could another condition cause it? | Rule |
|---|---|---|
| **Route A: extra atrial beats** | Unlikely. It counts the atrial beats themselves | Use only beats reported as atrial or supraventricular, never the total of all extra beats |
| **Route B: enlarged left atrium** | Possibly. Other heart conditions can also enlarge it, but a larger atrium was still linked to more atrial beats after allowing for other clinical factors (Heckbert et al., 2021) | Record other heart conditions, and describe the results with and without them |
| **Route C: extra atrial beat on the ECG** | Possibly. Ventricular beats can look similar, and a short illness can cause extra beats | A clinician confirms that the beat is atrial. Do not rely on the automatic ECG reading. Defer acutely unwell patients (E6) |

| Risk in the watch count | Control |
|---|---|
| Beats from the ventricles (lower chambers) counted as atrial | Record any known ventricular count, and repeat the ESVEA analysis without participants known to have 480 or more ventricular beats per day |
| Undetected AF counted as extra beats | If AF is suspected during the watch week, assign no ESVEA class and refer for clinical review |
| Medicines that lower extra beats | Record beta-blockers and antiarrhythmic drugs |

**Limitation:** without an ECG, the watch cannot prove that an extra beat is atrial. Results are called **"watch-estimated ESVEA"**.

### 4.4 Why a low Holter count excludes the patient

Route A is the strongest evidence, because it covers a full day. If a full day of recording shows fewer than 120 beats, the chance of averaging 480 or more per day later is small, at about 1% to 8% in my simulation (Section 5). One beat on an ECG or a large atrium does not outweigh that.

---

## 5. How many ESVEA cases to expect

ESVEA here means an average of 480 or more premature atrial beats per day.

| Cohort of 34 analysed | Assumed rate | Expected cases | Likely range |
|---|---:|---:|---:|
| No enrichment, 18 or over | 22% | 7 | 3 to 12 |
| Age 60 or over only | 22% | 7 to 8 | 3 to 12 |
| Route B only | 36% | 12 | 7 to 18 |
| **Planned mix: half Route A or C, half Route B** | **48%** | **16** | **11 to 22** |
| Route A or C only | 60% | 20 | 15 to 26 |

**Where the rates come from:**

- **No enrichment:** 21.7% of MonDAFIS patients had 480 or more beats per day (Haeusler et al., 2025).
- **Age 60 or over:** 22% in Find-AF 2 (Wasser et al., 2025). Its definition was stricter, so the two 22% figures cannot be compared directly. Age alone gives no clear gain here, which is why Gate 2 is needed.
- **Route A:** simulated from the MonDAFIS median of 50 beats per day (Thießen et al., 2026) and the 22% rate, with assumed day-to-day variation. The simulation predicts that 39% of patients aged 60 or over reach 120 beats per day. The observed figure in Find-AF randomised was 41% (79 of 194).
- **Route C:** set at 60%, the same as Route A. The simulation suggests a higher rate, but the beat may have been temporary, so the lower figure is used.
- **Route B:** an assumption that an enlarged left atrium doubles the odds of ESVEA. **No study was found that measured this in stroke patients**, so this is the least certain figure.
- **Likely range:** central 95% of a binomial distribution. It does not include uncertainty in the assumed rates.

**These are planning figures, not results.** They may be too high for PPUM: Chinese participants in a US study had 31% fewer premature atrial beats per hour than White participants (Heckbert et al., 2021), and the watch itself may miss beats.

**Patients without ESVEA are still included.** About half of the cohort is expected to be below the threshold, so no separate comparison group is needed to see how the method behaves at lower counts.

---

## 6. How many patients to screen

**Malaysian practice:** the national guideline says a 72-hour Holter is required to detect intermittent AF (Malaysian Society of Neurosciences, 2020). In the National Stroke Registry, however, only **16.7%** of stroke patients had a Holter and **38.3%** had an echocardiogram (National Stroke Registry Malaysia, 2026). The rates at PPUM are not known and may be higher, because it is a teaching hospital.

| Stage | If PPUM matches the national rates | If half have a Holter and the rest an echocardiogram |
|---|---:|---:|
| Eligible stroke or TIA patients, no known AF | **about 750** | **about 400** |
| Aged 60 or over (59%) | about 445 | about 235 |
| Meets Route A, B or C | about 80 (18%) | about 80 (34%) |
| Agree to take part (50%, assumed) | **40 recruited** | **40 recruited** |
| Complete enough data to analyse (85%) | **34 analysed** | **34 analysed** |

**How the 18% and 34% were estimated:**

- **Route A:** 41% of patients with a recorded count reached 120 beats per day in Find-AF randomised (79 of 194).
- **Route B:** 23% of those measured had a left atrial diameter of 45 mm or more (32 of 141). Both figures were calculated from Weber-Krüger et al. (2026).
- **Route C:** 5% of patients without a Holter, which is an assumption. The simulation gave 3% to 8%. In ARCADIA, 85 of 1,015 patients (8%) had a premature atrial beat on the first adequate ECG after the stroke, but all had signs of atrial disease, so a lower share is expected at PPUM (Elias et al., 2025).
- **Limits:** the registry includes all types of stroke and does not report how long each Holter lasted, so the first column is approximate.

**If the national rates apply, about 60% of participants would enter through Route A or C**, so the target of 20 is realistic.

### Check PPUM records before ethics submission

Review the last 100 eligible ischaemic stroke or TIA discharges and count:

1. how many were aged 60 or over;
2. how many had a Holter or telemetry report with a premature atrial beat count;
3. how many had a premature atrial beat on any 12-lead ECG, and whether the tracings are stored;
4. how many had left atrial size reported;
5. how many of the Holter reports list atrial and ventricular beats separately;
6. how many would enter through each route.

| Result of the record check | Action |
|---|---|
| 40 recruits are achievable, with 20 through Route A or C | Use the design as written |
| 40 are achievable, but not 20 through Route A or C | Lower that target and restate the expected ESVEA cases |
| 40 are not achievable | Add **Route D: age 75 or over** with no Holter or echocardiogram result. ESVEA was found in 31.5% of this age group (Wasser et al., 2025). At the national rates, this lowers the number to screen to **about 430**, with about 14 expected ESVEA cases among 34 |

The decision is made once, before recruitment starts, and written in the protocol.

---

## 7. Full criteria for the enriched cohort

### Inclusion (all required)

| ID | Criterion | Status |
|---|---|---|
| I1 | Ischaemic stroke confirmed on brain imaging, or TIA diagnosed by a stroke physician | Unchanged |
| I2 | Any ischaemic cause; cause recorded, not used for selection | Unchanged |
| **I3** | **Aged 60 or over, with no upper limit** | **Changed from 18** |
| I4 | Discharged home and within 90 days of the event | Unchanged |
| I5 | No AF or atrial flutter in the history, on 12-lead ECG or on routine monitoring | Unchanged |
| I6 | Able to consent, and to wear and charge the watch for 7 days, with help if needed | Unchanged |
| **I7** | **Extra atrial beats or an enlarged left atrium in the routine record (Route A, B or C), following the order in Section 2** | **New** |

### Exclusion (any one)

| ID | Criterion | Status |
|---|---|---|
| E1 | Haemorrhagic stroke | Unchanged |
| E2 | Stroke mimic or cerebral venous thrombosis | Unchanged |
| E3 | Known AF or atrial flutter | Unchanged |
| E4 | Existing indication for long-term anticoagulation | Unchanged |
| E5 | Pacemaker, or implanted device that can record AF | Unchanged |
| E6 | Clinically unstable or acutely unwell; defer and rescreen | Unchanged |
| E7 | Wrist condition preventing wear on both arms | Unchanged |
| **E8** | **Routine recording of at least 20 hours with fewer than 120 premature atrial beats per 24 hours and no run of 20 or more beats** | **New** |

### Example patients

| Patient | Decision | Reason |
|---|---|---|
| 68 years, Holter 310 beats per day | Enrol, Route A | Above 120 |
| 72 years, no Holter, left atrial volume index 41 mL/m² | Enrol, Route B | Above 35 |
| 66 years, no Holter, one premature atrial beat on the admission ECG | Enrol, Route C | Beat seen directly |
| 69 years, no Holter, one premature **ventricular** beat on the ECG, normal atrium | Exclude | Not an atrial beat |
| 70 years, Holter 60 atrial and 900 ventricular beats per day | Exclude | E8: only atrial beats count |
| 77 years, Holter 40 beats per day, left atrial volume index 44 mL/m² | Exclude | E8: the direct evidence is low |
| 52 years, Holter 900 beats per day | Exclude | Under 60; entered in the screening log |
| 70 years, Holter shows AF | Exclude | E3: diagnosis already made |

---

## 8. Recruitment and data rules

1. **Screen consecutively.** Approach every patient who meets the criteria. Do not choose among them, and do not use risk scores to select, because RO4b compares them with the watch.
2. **Use only tests already done in routine care.** The study orders no ECG, Holter or echocardiogram.
3. **Use the most recent result** since the index event. If a value is missing, treat that route as not met.
4. **If several Holter reports exist,** use the longest.
5. **Protect the Route A and C target.** Once 20 participants have entered through Route B, keep the remaining places for Route A or C. Change this only under Section 6.
6. **Hide the entry route and Holter count** from the person who processes the watch data.
7. **Do not use the earlier Holter to judge watch accuracy.** It was recorded on a different day.
8. **Keep a screening log** with age, sex, stroke type, route results, risk-score components and reason for not enrolling.

---

## 9. What changes in the analysis

| Part | Effect of enrichment | Rule |
|---|---|---|
| **RO3, 3 or more valid days** | Cut-offs stay at 50% and 75%, but the result describes this higher-risk, older group | Report as feasibility in the enriched group, not in all stroke survivors |
| **RO3, daily count and stability** | Improves, because more participants have high counts | Report by entry route |
| **RO3, ESVEA proportion** | Raised by design | **Never report as how common ESVEA is after stroke** |
| **RO4b, watch against risk scores** | All participants are already high risk, so scores that rely on age will separate them less well | Report agreement only. Do not claim that the watch is better than the scores |
| **RO4b, link with left atrial size** | Distorted, because this value is used for entry | Replace the regression with a description by entry route |
| **RO1, RO2 and RO4a** | None. They use other datasets | No change |

---

## 10. Text ready for the proposal

**Eligibility (replaces the current text in Section 3.5):**

> RO3 uses an enriched cohort. Eligible participants are aged 60 years or over, have been discharged home, are within 90 days of an ischaemic stroke or TIA, have no known AF, and have at least one marker of atrial disease in their routine records: 120 or more premature atrial beats per 24 hours or a supraventricular run of 20 or more beats, at least one premature atrial beat on a routine 12-lead ECG, or a left atrial volume index above 35 mL/m² or diameter of 45 mm or more. Patients whose routine recording of at least 20 hours shows neither ectopy criterion are not eligible. Requiring at least one atrial marker follows the approach of the ARCADIA trial (Kamel et al., 2024). Eligible patients are approached consecutively, and clinical risk scores are not used for selection because they are comparators in RO4b.

**Limitation:**

> Because the cohort is enriched, the observed proportion with ESVEA does not estimate its prevalence after stroke, and the feasibility findings apply to survivors aged 60 or over with atrial markers. Estimates from enriched samples may be biased if the selection is not accounted for (Pinsky & Gallas, 2012). As no concurrent ECG is recorded, the watch count may include ventricular beats, and ESVEA is reported as watch-estimated.

**Sentences to remove from the proposal:** that eligibility is broad, and that consecutive sampling avoids enriching for high-risk patients. Both contradict this design.

## 11. Points to confirm

1. **How often PPUM stroke patients have** a Holter count, a stored 12-lead ECG and left atrial size on record. This decides whether the design is workable.
2. **Whether the ethics committee allows** records to be screened before consent.
3. **Whether cardiology and neurology agree** with the cut-offs in Section 4.
4. **Whether the title needs a qualifier.** It refers to post-stroke survivors in general, while the cohort is now a higher-risk group.

---

## 12. References

Each entry links to its Consensus record, except the Malaysian guideline and registry report, which link to their own websites. Schroeder et al. (2025) and Måneheim et al. (2023) are conference abstracts.

- Berry-Noronha, A., Bonavia, L., Wilson, D., Eranti, A., Rasmussen, M. U., Sajadieh, A., Kreimer, F., Gotzmann, M., & Sahathevan, R. (2023). Predicting risk of AF in ischaemic stroke using sinus rhythm ECG abnormalities: A meta-analysis. *European Stroke Journal, 8*(3), 712–721. https://doi.org/10.1177/23969873231172559 [Consensus](https://consensus.app/papers/details/w:278459c8-9762-4e51-8958-03eb5f25ef03/?utm_source=claude_desktop)
- Elias, A., Teraoka, J. T., Soliman, E. Z., Elkind, M. S. V., Kamel, H., Kronmal, R. A., Longstreth, W. T., Tirschwell, D. L., Di Tullio, M. R., & Marcus, G. M. (2025). Premature atrial contractions as a marker of atrial cardiopathy: A revised analysis of the ARCADIA randomized trial. *Journal of Cardiovascular Electrophysiology, 36*(7), 1487–1493. https://doi.org/10.1111/jce.16629 [Consensus](https://consensus.app/papers/details/w:604f8483-b3f1-4e52-a11d-80178d857678/?utm_source=claude_desktop)
- Haeusler, K. G., Tütüncü, S., Fiessler, C., Jawad-Ul-Qamar, M., Kunze, C., Schurig, J., Dietzel, J., Krämer, M., Petzold, G. C., Royl, G., Helberg, T., Thomalla, G., Nabavi, D. G., Röther, J., Laufs, U., Veltkamp, R., Heuschmann, P. U., Kirchhof, P., Olma, M. C., & Endres, M. (2025). Excessive supraventricular ectopic activity in patients with acute ischemic stroke is associated with atrial fibrillation detection within 24 months after stroke: A predefined analysis of the MonDAFIS study. *Journal of the American Heart Association, 14*(2). https://doi.org/10.1161/jaha.123.034512 [Consensus](https://consensus.app/papers/details/w:05c003b9-a1b2-4862-9a0b-ac1719a5fb67/?utm_source=claude_desktop)
- Heckbert, S. R., Jensen, P. N., Austin, T. R., Chen, L. Y., Post, W. S., Ambale Venkatesh, B., Soliman, E. Z., Floyd, J. S., Sotoodehnia, N., Kronmal, R. A., & Lima, J. A. C. (2021). Associations of left atrial function and structure with supraventricular ectopy: The Multi-Ethnic Study of Atherosclerosis. *Journal of the American Heart Association, 10*(4). https://doi.org/10.1161/JAHA.120.018093 [Consensus](https://consensus.app/papers/details/w:f5d3f29f-b675-4047-9860-be24551753c0/?utm_source=claude_desktop)
- Kamel, H., Longstreth, W. T., Tirschwell, D. L., Kronmal, R. A., Marshall, R. S., Broderick, J. P., Aragón García, R., Plummer, P., Sabagha, N., Pauls, Q., Cassarly, C., Dillon, C. R., Di Tullio, M. R., Hod, E. A., Soliman, E. Z., Gladstone, D. J., Healey, J. S., Sharma, M., Chaturvedi, S., et al. (2024). Apixaban to prevent recurrence after cryptogenic stroke in patients with atrial cardiopathy: The ARCADIA randomized clinical trial. *JAMA, 331*(7), 573. https://doi.org/10.1001/jama.2023.27188 [Consensus](https://consensus.app/papers/details/w:4728d90d-8e41-4763-941f-12ad439ebeee/?utm_source=claude_desktop)
- Loh, H. C., Ganasegeran, K., Lim, Y. F., & Looi, I. (2022). Comparison among demographics, risk factors, clinical manifestations, and outcomes of stroke subtypes: Findings from a Malaysian stroke-ready hospital. *Neurology Asia, 27*(1), 25–34. https://doi.org/10.54029/2022kdt [Consensus](https://consensus.app/papers/details/w:30fe4e23-43e3-4367-90af-853846f44a68/?utm_source=claude_desktop)
- Malaysian Society of Neurosciences. (2020). *Clinical practice guidelines: Management of ischaemic stroke* (3rd ed.). https://neuro.org.my/assets/guideline/CPG%20Management%20of%20Ischaemic%20Stroke%203rd%20Edition%202020_Version%2003.04.2023%20(softcopy).pdf
- Måneheim, A., Persson, A. P., Slusarczyk, M., Healey, J., Engstrom, G., & Johnson, L. (2023). How reliable are single day electrocardiogram measurements to detect excessive supraventricular ectopic activity? [Abstract]. *European Heart Journal, 44*(Suppl. 2), Article ehad655.303. https://doi.org/10.1093/eurheartj/ehad655.303 [Consensus](https://consensus.app/papers/details/w:cff2d6f4-2b09-4a2f-9414-5115cec39d20/?utm_source=claude_desktop)
- National Stroke Registry Malaysia. (2026). *Malaysia National Stroke Registry report 2017–2024*. Ministry of Health Malaysia. https://www.acrm.org.my/nneur
- Pinsky, P. F., & Gallas, B. (2012). Enriched designs for assessing discriminatory performance: Analysis of bias and variance. *Statistics in Medicine, 31*(6), 501–515. https://doi.org/10.1002/sim.4432 [Consensus](https://consensus.app/papers/details/w:224c21f2-4dde-4333-80f6-0a3ab07cee9b/?utm_source=claude_desktop)
- Schroeder, S. C., Wasser, K., Weber-Krueger, M., Groeschel, K., Wachter, R., & Uhe, T. (2025). Risk of atrial fibrillation in patients with ischemic stroke and signs of left atrial cardiomyopathy [Abstract]. *European Heart Journal, 46*(Suppl. 1), Article ehaf784.3058. https://doi.org/10.1093/eurheartj/ehaf784.3058 [Consensus](https://consensus.app/papers/details/w:de1c350e-6fa8-4d43-8213-7f5232aaf5c5/?utm_source=claude_desktop)
- Thießen, N., Olma, M. C., Tütüncü, S., Jawad-Ul-Qamar, M., Kunze, C., Thomalla, G., Nabavi, D. G., Röther, J., Laufs, U., Veltkamp, R., Heuschmann, P. U., Kirchhof, P., Endres, M., Haeusler, K. G., & Schnabel, R. B. (2026). Holter-ECG findings after acute ischemic stroke and TIA: A systematic analysis of the MonDAFIS randomized trial. *Scientific Reports, 16*(1), Article 16812. https://doi.org/10.1038/s41598-026-54603-z [Consensus](https://consensus.app/papers/details/w:0e9662ef-0be5-4c83-b88a-ecc4a21e333c/?utm_source=claude_desktop)
- Wasser, K., Uhe, T., Schäbitz, W.-R., Köhrmann, M., Dichgans, M., Brachmann, J., Laufs, U., Gelbrich, G., Petroff, D., Prettin, C., Michalski, D., Pelz, J., Kraft, A., Etgen, T., Soda, H., Bethke, F., Schellinger, P. D., Althaus, K., Hamann, G. F., . . . Hlavac, O. (2025). Baseline characteristics of patients with acute ischaemic stroke included in the randomised controlled Find-AF 2 trial. *Neurological Research and Practice, 7*(1). https://doi.org/10.1186/s42466-025-00399-8 [Consensus](https://consensus.app/papers/details/w:8230d023-f35d-444f-b125-222f65252d6c/?utm_source=claude_desktop)
- Weber-Krüger, M., Zapf, A., Protsenko, E., Liman, J., Hamann, G. F., Kermer, P., Wasser, K., Uphaus, T., Gröschel, S., Gröschel, K., & Wachter, R. (2026). Evaluation of predictors indicating paroxysmal atrial fibrillation in patients with acute ischemic strokes: The Find-AF randomised trial. *Neurological Research and Practice, 8*(1). https://doi.org/10.1186/s42466-026-00471-x [Consensus](https://consensus.app/papers/details/w:e59c76c2-0053-42ef-95c7-1afd7e9ea8d3/?utm_source=claude_desktop)

### Consensus searches

- Short recordings and daily ectopy: [View these results in Consensus](https://consensus.app/quick/?q=premature+atrial+complexes+on+standard+12-lead+ECG+or+short+recording+predict+high+24-hour+Holter+supraventricular+ectopy+burden&utm_source=claude_desktop)
- ARCADIA entry rules: [View these results in Consensus](https://consensus.app/quick/?q=ARCADIA+trial+atrial+cardiopathy+cryptogenic+stroke+eligibility+P-wave+terminal+force+NT-proBNP+left+atrial+diameter+index+at+least+one+biomarker&utm_source=claude_desktop)
- Find-AF 2: [View these results in Consensus](https://consensus.app/quick/?q=Find-AF+2+trial+design+intensive+rhythm+monitoring+stroke+patients+60+years+ESVEA+high+risk+intensified+monitoring+rationale&utm_source=claude_desktop)
- Extra beats on the 12-lead ECG: [View these results in Consensus](https://consensus.app/quick/?q=12-lead+ECG+markers+premature+atrial+complexes+P-wave+PR+interval+predict+atrial+fibrillation+after+ischaemic+stroke+excessive+supraventricular+ectopic+activity&utm_source=claude_desktop)
