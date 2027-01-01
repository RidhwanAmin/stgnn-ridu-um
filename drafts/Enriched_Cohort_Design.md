# Enriched cohort design for the PPUM study (RO3 and RO4b)

**Status:** draft for supervisor and clinician review, 2 January 2027. Not yet applied to `proposal/source/content.txt`.
**Criteria:** Section 3 holds the full set for this cohort. Compared with `drafts/Cohort_Eligibility_and_Risk_Score_Rule.md`, age and extra-beat rules are added (I3, I7, E8), and I5, I6, E6 and E7 are more specific. That file keeps the longer background.
**Evidence:** found through Consensus and PubMed, and mostly read as abstracts and selected passages. Check the full text before citing a paper in the thesis.

**How to use this file**

| To find | Go to |
|---|---|
| The design in one page | Section 1 |
| Whether a patient can join | Sections 2 to 5 |
| What happens at the hospital | Section 6 |
| What the watch counts, and how AF is handled | Sections 7 and 8 |
| Patient numbers and analysis | Sections 9 and 10 |
| The optional Garmin ECG | Section 11 |
| Decisions still needed, and text for the proposal | Sections 12 and 13 |

---

## 1. The design at a glance

> Adults **aged 60 or over** (Gate 1), discharged home and within 90 days of an ischaemic stroke or TIA, with no AF confirmed or suspected by a doctor, who meet **at least one of five routes** (Gate 2): recorded extra atrial beats, a recorded short atrial arrhythmia or **AF alert from a watch**, an enlarged left atrium, or **age 70 or over**.

A sixth, optional route (**Route F**, a 30-second Garmin ECG taken by the study) is described in Section 11. It is used only if the supervisor and the ethics committee approve it. All numbers in this document are without Route F.

The atria are the two upper chambers of the heart, where extra atrial beats begin. ESVEA means having many of these beats each day.

| Feature | Design |
|---|---|
| Type | Single enriched cohort, prospective and observational |
| Entry | **Gate 1:** age 60 or over. **Gate 2:** a route score of **1 or more**, from Routes A to E in existing records |
| Extra work for hospital staff | No new hospital test, no tracing to read again and no measurement. The researcher reads existing records. Route F, if approved, is done by the researcher and the study doctor |
| Size | Recruit about 40 to analyse at least 34 |
| Patients to screen | About 250 to 310 (Section 9.2) |
| Mix | 10 of the 40 places are kept for patients with a route score of **2 or more** (Section 5.3) |
| Measurement | Garmin watch for 7 days at home, with no concurrent ECG |
| Expected ESVEA | About **10 to 12 of 34**, against about 7 of 34 without enrichment (Section 9.1) |

---

## 2. How a patient enters

```mermaid
flowchart TD
  A["Ischaemic stroke or TIA,<br/>home, within 90 days"] --> B{"Any exclusion?<br/>(E1 to E5)"}
  B -- Yes --> X["Not eligible"]
  B -- No --> C{"Gate 1:<br/>aged 60 or over?"}
  C -- No --> X
  C -- Yes --> D{"Holter already shows<br/>a low count? (E8)"}
  D -- Yes --> X
  D -- No --> E{"Gate 2:<br/>route score 1 or more?"}
  E -- No --> X
  E -- Yes --> F["Consent, health check<br/>and watch fitting<br/>(I6, E6, E7)"]
  F --> G["Wear the watch for 7 days"]
```

| Step | Question | If yes | If no |
|---|---|---|---|
| **1** | Ischaemic stroke or TIA, home within 90 days, no AF confirmed or suspected by a doctor, and no exclusion in the records? | Go to 2 | Not eligible |
| **2** | **Gate 1:** aged 60 or over? | Go to 3 | Not eligible |
| **3** | Does an existing Holter report show a low count (E8)? | Not eligible | Go to 4 |
| **4** | **Gate 2:** add up the route score (Section 5.3). Is it 1 or more? | **Enrol.** Record whether it is 1, or 2 or more | Not eligible. If Route F is approved, offer the watch ECG check (Section 11) |

**One patient can meet several routes.** Record all of them, then work out the score.

Everyone who passes step 1 is entered in the screening log, including those not enrolled.

---

## 3. Who can join

**How to read the basis column:** *Evidence* means a study supports the rule. *Design* means the study question or the watch requires it. *Precedent* means a similar study used it. *Proposal* means no direct evidence was found, and clinicians must agree to it.

### 3.1 Inclusion criteria (all required)

| ID | Aspect | Criterion | Reason | How it is checked at PPUM | Basis |
|---|---|---|---|---|---|
| **I1** | Diagnosis | Ischaemic stroke or TIA, as diagnosed by the treating team | The ESVEA threshold of 480 beats per day was applied in these patients (Haeusler et al., 2025) | Researcher reads the discharge summary. Only unclear cases go to the study doctor | Evidence |
| **I2** | Stroke cause | Any ischaemic cause. The cause is recorded but not used for selection | AF is also found after large and small vessel stroke (Florentin et al., 2024) | Cause as written by the treating team | Evidence |
| **I3** | Age (Gate 1) | 60 or over, with no upper limit | ESVEA rises with age (Section 4) | Hospital record | Evidence |
| **I4** | Time and place | Discharged home, and within 90 days of the event | The study tests wear at home. The 90-day limit follows CRYSTAL AF (Sanna et al., 2014) | Discharge and event dates | Design; precedent for 90 days |
| **I5** | Heart rhythm | No AF or atrial flutter **confirmed or suspected by a doctor** in the history, discharge summary or any existing ECG or Holter report. A watch result alone does not count as this | ESVEA is used to find patients whose AF is not yet known | Researcher reads the existing reports | Design |
| **I6** | Consent and wear | Able to give their own consent, with communication support if needed, and able to wear and charge the watch for 7 days, alone or with a helper | Consent is a requirement. Without wear there are no data | Short talk at the clinic: the patient explains the study back in their own words | Design |
| **I7** | Higher chance of ESVEA (Gate 2) | Route score of 1 or more, from Routes A to E (Section 5) | This is the enrichment step | Words or numbers in existing reports, the discharge summary, or date of birth | Evidence for A, B and E; calculation for C; evidence for D is mainly on later AF. The weights are a proposal |

### 3.2 Exclusion criteria (any one)

| ID | Aspect | Criterion | Reason | How it is checked at PPUM | Basis |
|---|---|---|---|---|---|
| **E1** | Diagnosis | Haemorrhagic stroke | The main cause is different, and no ESVEA threshold was found for it | Brain imaging report | Evidence |
| **E2** | Diagnosis | Stroke mimic, or a clot in the brain's veins (cerebral venous thrombosis) | Not an arterial ischaemic event | Final diagnosis by the treating team | Design |
| **E3** | Heart rhythm | AF or atrial flutter **confirmed or suspected by a doctor**. If the doctor later rules it out, the patient can be screened again. **A watch AF label or alert alone does not exclude** (Section 3.3) | ESVEA is used to decide who needs monitoring to find AF. Here the AF is already found, or a doctor is already looking into it. This does not mean that AF and ESVEA cannot occur together (Section 8.1) | Clinic notes, ECG, Holter | Design |
| **E4** | Treatment | Already needs long-term anticoagulation for another reason, such as a mechanical heart valve | Finding AF is less likely to change treatment. MonDAFIS used the same rule (Haeusler et al., 2025) | Medication list and clinic notes | Precedent |
| **E5** | Device | Pacemaker, or an implanted device that can record AF | Paced beats change the intervals, and an AF-recording device already answers the clinical question | History and clinic notes | Design |
| **E6** | Temporary illness | Clinically unstable, acutely unwell (such as an active infection), or **known untreated overactive thyroid. Defer and rescreen** once stable or treated | These can cause temporary extra beats. Treating an overactive thyroid cut them from 59 to 21 per day in 28 patients (Wustmann et al., 2008) | Treating doctor's judgement. Use existing thyroid results only | Evidence for thyroid; proposal for the rest |
| **E7** | Watch signal | The watch cannot be worn on either wrist, or **shows no steady pulse on either wrist during a 5-minute fitting check** | No usable data. In one stroke study, a smartwatch gave no blood pressure reading in 3 of 38 patients, even after the strap was adjusted (Liu et al., 2025) | Wrist check and fitting at the enrolment visit | Design; the 5 minutes is a proposal |
| **E8** | Low count already shown | An existing Holter report with at least 20 hours analysed gives **fewer than 120** extra atrial beats per 24 hours and no run of 20 or more | A full day of recording already shows a low count (Section 5.5). Patients without a Holter count are not affected | Number printed in the report | Evidence for the cut-offs; calculation for the rule |

**Nothing here needs an extra hospital test.** Every item comes from existing records, a short talk or a watch fitting, all done by the researcher. Section 6.2 lists who does what.

### 3.3 AF at entry

One rule covers AF at entry: **a doctor's finding excludes, a watch alert includes, and a planned test does neither.**

| What is in the record | Decision |
|---|---|
| AF or atrial flutter **confirmed** by a doctor | **Exclude** (E3) |
| **"Possible AF" or "suspected AF"** written by a doctor | **Exclude** (E3). Screen again if AF is ruled out within the 90 days |
| **AF alert or AFib label from a watch only** | **Include** through Route D |
| "Possible AF" written only because of the watch alert | Follows the watch alert: **include** |
| "AF to be ruled out" or "Holter to look for AF" | **Neutral.** Opens no route and excludes nobody |

**Why a watch AF alert includes the patient:**

1. **A watch alert shows an irregular pulse,** and extra atrial beats are one common cause of it.
2. **It is not a diagnosis.** In the Fitbit Heart Study, 32.2% of people with an alert had AF on a later 1-week ECG, so about two thirds did not (Lubitz et al., 2022).
3. **Real AF does not spoil the result.** If AF appears in the watch week, extra beats are counted in the AF-free time only, and the patient is reported as a separate group (Section 8.1).

**Why a doctor's suspicion excludes but a watch alert does not:** a doctor who suspects AF has seen the patient and is already looking for it, so this patient does not need ESVEA to be selected for monitoring. A watch alert comes from software, and no doctor has judged it.

**If a doctor confirms AF later:**

| When AF is confirmed | What happens |
|---|---|
| **Before the 7-day recording starts** | Exclude under E3 |
| **During or after the recording** | The patient stays in. Report them in the watch-suspected AF group, and keep them out of the main ESVEA proportion |

### 3.4 Patients who should not be turned away

Each group below may look unsuitable, but the evidence does not support excluding them.

| Patient | Decision | Reason | Practical step |
|---|---|---|---|
| **Weak arm after stroke** | Include | In 30 stroke patients, wrist heart-rate error was similar on the weak arm (5.9%) and the other arm (6.7%) (Kobayashi et al., 2021). A second study of 35 patients found no difference between arms for smartwatch blood pressure (Liu et al., 2025). Neither tested beat intervals | Use the wrist that passes the fitting check and is easiest to fasten. Record the side |
| **Speech or language difficulty (aphasia)** | Include if able to consent with support | About 30% of stroke survivors have aphasia, and trials often leave them out without giving a reason (Shiggins et al., 2024) | Short sentences, pictures, yes or no answers, and extra time |
| **Memory or thinking difficulty** | Include if able to consent. No test score is used as a cut-off | In Pulsewatch, 30% of smartwatch users had cognitive impairment (Ding et al., 2023) | Train the helper as well |
| **Cannot read** | Include | The Malaysian guideline allows spoken consent with an impartial witness present throughout (Ministry of Health Malaysia, 2026, s. 2.8.9) | Arrange a witness |
| **No smartphone** | Include | In a survey of 476 Malaysians aged 60 or over, 74 (16%) had no smartphone (Md Fadzil et al., 2023) | The study team sets up the watch and collects the data on a study device |
| **Darker skin** | Include | Evidence on signal quality is mixed, and adjusting the light can compensate (Charlton et al., 2025) | Use the same fitting check for everyone |
| **Taking a beta-blocker** | Include | Users had 21% fewer extra atrial beats, which is too small a difference to justify exclusion (Kerola et al., 2019) | Record the drug and dose |
| **Taking an antiarrhythmic drug** | Include | These drugs can lower the count much more (by about 89% to 92% with one such drug; Kuridze et al., 2026), so a low result may reflect treatment | Record the drug, and repeat the ESVEA analysis without these patients |
| **On dialysis** | Include | Atrial beats are common in these patients. Ventricular beats rise on dialysis days (Rantanen et al., 2020), which may affect the watch count | Do not wear the watch on the fistula arm. Record dialysis days, and repeat the ESVEA analysis without these patients |

**Patients who cannot consent even with support are not enrolled.** The Malaysian guideline allows a legal representative to consent (Ministry of Health Malaysia, 2026, s. 2.8.5). This study does not use that option, because participants must understand that nobody is watching their heart rhythm live. This is a proposal for the ethics committee to confirm.

---

## 4. Gate 1: age 60 or over

Find-AF 2 recorded the heart rhythm of 5,227 ischaemic stroke patients aged 60 or over for 24 hours (Wasser et al., 2025):

| Age | Patients | With ESVEA | Share |
|---|---:|---:|---:|
| 60 to 69 | 2,230 | 306 | 13.7% |
| **70 or over** | **2,997** | **846** | **28.2%** |
| 75 or over | 1,885 | 593 | 31.5% |

*Percentages calculated from the published counts. The 75 or over group is part of the 70 or over group.*

**Why Gate 1 starts at 60:**

1. **It is a published risk boundary.** An expert consensus classes stroke patients under 60 as low risk for undetected AF (cited in Weber-Krüger et al., 2026).
2. **Enough patients remain.** About 59% of ischaemic stroke patients at a Malaysian hospital would pass (estimated from Loh et al., 2022).

**Age 60 alone is not enough,** because only about 14% of those aged 60 to 69 have ESVEA. Gate 2 therefore asks for one more sign, or for age 70 or over.

---

## 5. Gate 2: any one of five routes

| Route | What is enough | Where the researcher reads it | Why it points to ESVEA |
|---|---|---|---|
| **A. Holter shows extra beats** | **120 or more** extra atrial beats per 24 hours, **or** a run of **20 or more**, **or** the words "frequent atrial ectopics" if no number is given | Existing Holter report | The most direct sign. Below 120 is the published low-risk range (Weber-Krüger et al., 2026) |
| **B. Enlarged left atrium** | The report says the left atrium is **dilated or enlarged, to any degree**. If it gives only a number: volume index **above 34 mL/m²** | Existing echocardiogram report | A larger left atrium was linked to more extra atrial beats in 1,148 adults (Heckbert et al., 2021). 34 mL/m² is the upper normal limit in the international guideline (Lang et al., 2015) |
| **C. Extra atrial beat on an ECG** | **One or more** recorded on any ECG, including the words on the machine printout | Existing ECG, discharge summary or notes | An ECG lasts about 10 seconds. At 480 beats per day it would catch one only about 5% of the time, so a visible beat suggests that they are frequent |
| **D. Atrial arrhythmia or watch AF alert** | **Either of:** (1) an atrial run, supraventricular run, atrial tachycardia or SVT, **of any length**; (2) **an AF alert or AFib label from a watch**. AF confirmed or suspected by a doctor is excluded instead (E3) | Discharge summary, ward notes, existing report, or the patient's own watch or phone | A run is a series of extra atrial beats (Heckbert et al., 2021). An AF alert means an irregular pulse: among 297 people with an alert but no AF on a later ECG patch, 24.6% had frequent extra atrial beats (calculated from Perino et al., 2021) |
| **E. Age 70 or over** | Date of birth | Hospital record | ESVEA is about twice as common as at 60 to 69 (Section 4) |

**One route is enough.** ARCADIA used the same "at least one sign" approach in stroke patients without AF (Kamel et al., 2024).

### 5.1 How the routes stay open but still enrich

| Kept open | Kept selective |
|---|---|
| Any one route is enough | Every route points to extra atrial beats or to a higher chance of them |
| Words in a report are accepted, and no measurement is needed | The words must name the **atria** or "supraventricular", or be an AF alert from a **watch** |
| A run of any length counts when nobody gave a count | If a Holter gives a count, the count decides |
| A missing test is not held against the patient | A full day with a low count excludes the patient (E8) |
| Age 70 or over is enough by itself | 10 of the 40 places are kept for a score of 2 or more |

**Why age 70 is its own route:** age is on every record, so the study can recruit even if few patients have a Holter or an echocardiogram. Moving the limit to 75 would raise the ESVEA rate only from 28.2% to 31.5%, while the share of Malaysian patients who qualify would fall from about 27% to 16% (estimated from Loh et al., 2022). Extra atrial beats also rose with age in 517 Japanese men (Ahmed et al., 2022), which supports the same pattern in an Asian population.

### 5.2 Which words count

| Words in the record | Decision |
|---|---|
| Atrial ectopic, premature atrial beat or complex, PAC, APC, supraventricular ectopic, SVE | Route C. On a Holter, see the next two rows |
| Holter with a **number** of atrial or supraventricular beats | The number decides: Route A, or exclude under E8 |
| Holter with **no number** | "Frequent" opens Route A. "Occasional" or "rare" opens no route and excludes nobody |
| Atrial run, supraventricular run, atrial tachycardia, SVT | Route D, unless a Holter count shows E8 |
| AVNRT, AVRT or Wolff-Parkinson-White | Does not count. These are electrical circuits, not a series of extra atrial beats (Section 7.3) |
| "Ectopics", "arrhythmia" or "irregular rhythm" with no other detail | Does not count |
| Ventricular ectopic, PVC, VE, heart block, slow rhythm, sinus tachycardia | Does not count. Record it |
| AF or atrial flutter, **confirmed by a doctor** | **Exclude** under E3 |
| **AF alert or AFib label from a watch, not confirmed by a doctor** | **Include: opens Route D.** Enrolment does not wait. Tell the study doctor, who informs the treating team |
| **"Possible AF" or "suspected AF", written by a doctor** | **Exclude** under E3. Screen again if the doctor rules out AF within the 90 days |
| "Possible AF" written **only because of the watch alert** | Does not exclude. The source is still the watch, so Route D stays open until a doctor confirms AF |
| "AF to be ruled out" or "Holter to look for AF" | Opens no route and excludes nobody. It is a planned test, not a finding. If the test is done, its result decides |
| Dilated or enlarged left atrium, LA dilatation, LAE (any degree) | Route B if from an echocardiogram. An ECG sign alone does not count |

**Rules:**

1. The researcher copies the exact words, the source and the date, without the patient's name or hospital number.
2. Nobody is asked to order a test, measure the heart or read a tracing again.
3. Nothing recorded means "not recorded", never "normal".
4. For a watch alert, record the watch model, the date and whether it was a pulse alert or a 30-second ECG.

### 5.3 Route score: how the routes are weighted

**Score = (points for the highest one of A, C or D) + (points for B) + (points for E).** A route that is not met gives 0. The lowest entry score is 1 and the highest possible is 5.

| Route | Points | Evidence behind the weight |
|---|---:|---|
| **A. Holter shows extra beats** | **3** | The only route that counts beats over a full day. Odds of ESVEA about 5 times higher with 120 or more beats (from my simulation). Odds of AF 9.09 times higher with runs of 20 or more (Weber-Krüger et al., 2026) |
| **C. Extra atrial beat on an ECG** | **2** | Risk of later AF after stroke 3.71 times higher (Berry-Noronha et al., 2023) |
| **D. Atrial arrhythmia or watch AF alert** | **1** | For runs, the length is often not recorded. For short runs of 5 to 19 beats, odds of AF were 2.20 times higher, and this was uncertain (Weber-Krüger et al., 2026). For a watch AF alert, no study gives the odds of ESVEA. It gets the lowest weight because the cause may also be AF, ventricular beats or movement |
| **B. Enlarged left atrium** | **1** | Linked to more extra beats (Heckbert et al., 2021). Assumed to double the odds of ESVEA, because no study measured this after stroke |
| **E. Age 70 or over** | **1** | Odds of ESVEA 2.47 times higher than at 60 to 69 (calculated from Wasser et al., 2025) |

**How a weight was set:** 1 point means that the sign about **doubles the odds**. So 2 points is about 4 times and 3 points about 8 times. Each figure above was turned into points this way and rounded. For Route A, the two figures give about 2.4 and 3.2 points, so 3 was used. Turning the size of an effect into whole points is a standard way to build clinical scores (Sullivan et al., 2004).

**Why A, C and D are not added together:** they all describe the rhythm, and may come from the same extra atrial beats. Adding them would count one sign two or three times. The left atrium and age are different kinds of information, so they are added.

**Worked examples:**

| Patient | Routes met | Calculation | Score |
|---|---|---|---:|
| 74 years, nothing else recorded | E | 0 + 0 + 1 | **1** |
| 64 years, enlarged left atrium | B | 0 + 1 + 0 | **1** |
| 66 years, extra atrial beat on an ECG | C | 2 + 0 + 0 | **2** |
| 72 years, enlarged left atrium | B, E | 0 + 1 + 1 | **2** |
| 63 years, Holter 310 per day, and an extra beat on an ECG | A, C | 3 + 0 + 0 (C not added) | **3** |
| 72 years, watch AF alert not confirmed by a doctor | D, E | 1 + 0 + 1 | **2** |
| 78 years, extra beat on an ECG, a short run, enlarged left atrium | B, C, D, E | 2 + 1 + 1 (D not added) | **4** |
| 76 years, Holter 400 per day, enlarged left atrium | A, B, E | 3 + 1 + 1 | **5** |
| 77 years, Holter 40 per day, enlarged left atrium | None counted | Excluded under E8 before scoring | **None** |

**What the score decides:**

| Score | Group | Decision |
|---:|---|---|
| **0** | No route met | Not eligible |
| **1** | Possible | Eligible. Up to **30** of the 40 places |
| **2 to 5** | Stronger | Eligible. At least **10** of the 40 places are kept for this group, and it may fill more |

Once 30 participants with a score of 1 have entered, only patients with 2 or more are enrolled. If the 10 places are not filled after two thirds of the recruitment period, they open to a score of 1.

**Rules for using the score:**

1. It decides **entry and the 10 kept places only.** It is not a diagnosis and is not given to the patient as a risk.
2. **A missing test scores 0,** so a low score may only mean that fewer tests were done.
3. The weights are **fixed before recruitment** and are not changed after seeing watch results.
4. It is **not a comparator in RO4b** and is not reported as a validated score. It is separate from clinical scores such as CHA₂DS₂-VASc.

**Limitation:** no study has tested these routes together in stroke patients. The figures come from different studies, and those for C, D and runs in A are for later AF, not ESVEA. The weights are a proposal for cardiology to agree.

### 5.4 How sure each route is

| Route | What is known | What is not known |
|---|---|---|
| **A** | Measures the beats directly | One day can miss ESVEA: a single day found only 44.6% of people who had it on any of 14 days (Måneheim et al., 2023). This is why entry is set at 120 and not 480 |
| **B** | Linked to more extra atrial beats | How much ESVEA rises in stroke patients. Mild enlargement is probably a weaker sign |
| **C** | Linked to later AF after stroke (risk ratio 3.71; Berry-Noronha et al., 2023) | How well it predicts ESVEA. Machine printouts can be wrong |
| **D** | Runs of 20 or more were linked to AF (odds ratio 9.09, 95% CI 1.79 to 46.05; Weber-Krüger et al., 2026) | Shorter runs are weaker evidence: for 5 to 19 beats the link with AF was unclear (2.20, 95% CI 0.85 to 5.73). How often a watch AF alert means ESVEA after stroke has not been measured |
| **E** | ESVEA measured directly in 2,997 stroke patients aged 70 or over | Whether Malaysian rates are the same |

**An entry sign is not a diagnosis.** If a word or printout is wrong, the patient is simply less likely to have ESVEA. The watch result does not use the entry route, so its count is not affected.

### 5.5 Why a low Holter count excludes the patient

If a full day shows fewer than 120 beats, the chance of averaging 480 or more per day later is small, at about 1% to 8% in my simulation. This direct evidence outweighs every other route. It affects few patients, because only 16.7% of Malaysian stroke patients had a Holter in 2024 (National Stroke Registry Malaysia, 2026).

### 5.6 Example patients

| Patient | Decision | Reason |
|---|---|---|
| 63 years, Holter report gives 310 extra atrial beats per day | Enrol, Route A (score 3) | 120 or more |
| 68 years, ward note says "short run of atrial tachycardia" | Enrol, Route D (score 1) | Short atrial arrhythmia recorded |
| 66 years, ECG printout says "premature atrial complex" | Enrol, Route C (score 2) | Extra atrial beat recorded |
| 64 years, echocardiogram report says "mildly dilated left atrium" | Enrol, Route B (score 1) | Any degree of enlargement counts |
| 74 years, normal ECG, no Holter, no echocardiogram | Enrol, Route E (score 1) | Aged 70 or over |
| 82 years, aphasia, weak right arm, explains the study back using pictures | Enrol, Route E (score 1) | Aphasia and arm weakness are not exclusions |
| 65 years, note says only "ectopics" | Not eligible | They may come from the lower chambers |
| 64 years, normal ECG, nothing else recorded | Not eligible | Passes Gate 1 but meets no route |
| 77 years, Holter report gives 40 extra atrial beats per day | Exclude | E8: a full day already shows a low count |
| 52 years, Holter report gives 900 per day | Exclude | Under 60; entered in the screening log |
| 72 years, doctor's Holter report confirms AF | Exclude | E3: diagnosis already made |
| 64 years, own smartwatch gave an AF alert, no doctor has confirmed AF | Enrol, Route D (score 1) | The alert is a sign of an irregular rhythm, not a diagnosis. The treating team is told |
| 73 years, same watch alert | Enrol, Routes D and E (score 2) | The alert and age are added |
| 66 years, ward note says "possible AF, irregular on monitor" | Exclude | E3: suspected by a doctor. Screen again if AF is ruled out |
| 62 years, note says only "Holter to rule out AF" | Not eligible on this alone | A planned test is not a finding. It opens no route and excludes nobody |
| 75 years, same note | Enrol, Route E (score 1) | Age opens the route, and the planned test does not exclude |

---

## 6. Running the study at PPUM

### 6.1 Order of checks

| Step | When | What is checked | Criteria |
|---|---|---|---|
| **1** | Before approaching the patient, from records | Diagnosis, age, dates, rhythm, treatment, devices and Gate 2 routes | I1 to I5, I7, E1 to E5, E8 |
| **2** | At the clinic | Current health, understanding, and helper if needed | I6, E6 |
| **3** | After consent | Watch fitting check on one wrist, then the other if needed | E7 |
| **4** | Before going home | Practise wearing and charging, with the helper | None; training only |

**Report every patient who fails step 3.** Leaving them out without saying so would make the watch look more workable than it is. They are counted separately from the 40 recruited.

### 6.2 Who does what

| Task | Done by | Time added for ward or clinic staff |
|---|---|---|
| Find eligible patients from discharge lists or the stroke clinic list | Researcher | None, once access to the list is approved |
| Read the discharge summary and existing reports | Researcher | None |
| Explain the study, take consent and fit the watch | Researcher, during a visit that is already booked | A space to talk, and no change to the visit |
| Answer unclear cases, and agree when an unwell patient should wait (E6) | Study doctor, who is a member of the research team | None for ward or clinic staff |
| Route F, only if approved: record three 30-second watch ECGs, and read them | Researcher records, study doctor reads | None for ward or clinic staff |
| Order hospital tests, re-read hospital tracings or measure the heart | Nobody | Not part of this study |

### 6.3 Recruitment and data rules

1. **Screen consecutively.** Approach every patient who meets the criteria. Do not choose among them, and do not use clinical risk scores to select, because RO4b compares them with the watch.
2. **Use only what is already in the record** for Routes A to E. For Route D this includes an alert the patient already has on their own watch or phone: ask every patient the same question. The study orders no hospital ECG, Holter or echocardiogram, and asks nobody to read a hospital tracing again. Route F is the only exception, and only if it is approved.
3. **Use records from the stroke admission up to enrolment.** If they disagree, a Holter count outranks words.
4. **If several Holter reports exist,** use the longest.
5. **Keep 10 places for a score of 2 or more,** as set out in Section 5.3. No other quota is used.
6. **Hide age, entry routes, route score and any Holter count** from the person who processes the watch data.
7. **Do not use the earlier Holter to judge watch accuracy.** It was recorded on a different day.
8. **Keep a screening log** with age, sex, stroke type, every route met, the route score, risk-score components and reason for not enrolling.

---

## 7. Which arrhythmias can and cannot add to ESVEA

An arrhythmia is any heart rhythm that is not normal. **Only some arrhythmias are made of extra atrial beats, so only some can add to ESVEA.** This section covers two different questions:

1. **Does it count?** This depends on where the beat starts in the heart.
2. **Could the watch confuse it?** The watch records only the time between beats, so it cannot see where a beat starts.

![Beat patterns of 16 rhythms in three groups: those that count towards ESVEA, those that do not count but may be confused by the watch, and those that cannot contribute](figures/arrhythmia_esvea.png)

*Figure 1. How each rhythm looks to the watch. The drawing is schematic and uses illustrative timings, not patient data.*

### 7.1 The rule

A beat counts only if **both** answers are yes:

| Question | Why |
|---|---|
| Does it start in the **atria**, and is it not AF, atrial flutter or an electrical circuit? | ESVEA was defined from extra supraventricular beats, as 30 or more per hour or a run of 20 or more (Binici et al., 2010) |
| Does it come **earlier than expected**? | An extra beat is a premature beat. A steady fast or slow rhythm has none |

### 7.2 Counts towards ESVEA

| Rhythm | What it is | Limit of the watch |
|---|---|---|
| **Single extra atrial beat (PAC)** | One early beat from the atria | Main target of the study |
| **Atrial pair (couplet)** | Two in a row | Both beats count, but the second is easier to miss |
| **Atrial bigeminy or trigeminy** | Every second or third beat is extra | Gives a very high count. Filters may remove the beats because the pattern looks abnormal |
| **Atrial run or atrial tachycardia** | Three or more in a row | The start is clear, but beats inside a long run are evenly spaced and may be undercounted |
| **Blocked extra atrial beat** | The atria fire, but no pulse follows | A true extra beat that the watch **cannot count**. It sees only a pause |

### 7.3 Does not count, but the watch may confuse it

| Rhythm | Why it does not count | Why it can be confused | What this study does |
|---|---|---|---|
| **Extra ventricular beat (PVC), pair or short run** | Starts in the lower chambers | It is also early and followed by a pause | Record any known ventricular count. Repeat the analysis without participants known to have 480 or more per day (Section 7.7) |
| **Atrial fibrillation (AF)** | During AF the whole rhythm is irregular, so single extra beats cannot be separated. They can be counted between AF episodes (Section 8.1). AF is also the later outcome that ESVEA points to | Many short and long gaps look like many extra beats | AF confirmed or suspected by a doctor is excluded (E3). During the watch week, use the watch-suspected AF rule (Section 8.1) |
| **Atrial flutter** | One continuous electrical circuit | Spacing jumps when conduction changes. When conduction is steady, the pulse looks normal and it can be missed | Same as AF |
| **AVNRT or AVRT** | An electrical circuit, not a series of extra atrial beats | A sudden fast group looks like an atrial run | Does not open Route D. Record it if known |
| **Second-degree heart block or sinus pauses** | A beat is missing. None is added | The gap makes the next spacing look unusual | A gap with no early beat should not be counted |
| **Sinus arrhythmia** | Normal change with breathing | Spacing changes from beat to beat | A smooth change should not be counted. Only a sudden early beat should |

**Poor contact or arm movement is not an arrhythmia,** but it can also create false early beats. This is why the quality flag for each beat is used.

### 7.4 Cannot contribute

| Rhythm | Why |
|---|---|
| **Sinus tachycardia** | Fast but steady, with no early beat |
| **Sinus bradycardia** | Slow but steady |
| **First-degree heart block, bundle branch block** | They change the ECG shape or the timing inside the heart, not the spacing of the pulse |
| **Complete heart block with a steady pulse** | The pulse is slow and driven from below the atria |

These patients are **not excluded for this reason.** They can still have extra atrial beats as well, and those beats count. A model may also raise false alarms in some of them (Section 7.5).

### 7.5 What the evidence says

| Finding | What it means here |
|---|---|
| In the Apple Heart Study, 297 people had an irregular pulse alert but no AF on a patch ECG. Frequent atrial beats were found in 24.6% and frequent ventricular beats in 8.8% (calculated from Perino et al., 2021) | Atrial beats were the more common cause, but ventricular beats are too common to ignore. These were not stroke patients |
| A wristband model separated atrial from ventricular pacing correctly in about 73% and 59% of cases in new patients (Manninger et al., 2025) | Even the full pulse wave does not separate them well. Beat intervals hold less information |
| Two interval features separated atrial from ventricular beats with an F1 of 0.76 (Vargova et al., 2026) | Separation from intervals is possible but imperfect |
| When extra beats were counted from smartwatch pulse waves, 83.7% of false alarms were AF, although AF was only 15.3% of the test data (Lu et al., 2026) | AF must be removed before counting |
| The same study also found false alarms in people with first-degree heart block or a slow heart rate (Lu et al., 2026) | Rhythms in Section 7.4 add no extra beats, but a model can still make mistakes on them. Record them if known |
| Most false AF detections by an interval method came from atrial flutter (Eerikäinen et al., 2020) | Flutter is hard to recognise from intervals |

### 7.6 How this links to entry

| Group | At entry (Gate 2) | In the watch result |
|---|---|---|
| **Counts** | Opens Route A, C or D | Counted |
| **May be confused** | AF and flutter confirmed or suspected by a doctor exclude the patient. **A watch AF alert opens Route D.** The others open no route | A source of error to control and report |
| **Cannot contribute** | Opens no route and excludes nobody | Adds nothing |

**Two points must be fixed before the analysis, and cardiology should agree them:** how beats inside a long atrial run are counted, and whether early beats from the junction between the atria and ventricles are grouped with atrial beats.

**Main limitation:** the watch count can be too high because of ventricular beats and too low because of blocked beats and long runs. This is why results are called "watch-estimated ESVEA".

### 7.7 Keeping the ESVEA signal clean

| Risk in the watch count | Control |
|---|---|
| Beats from the ventricles (lower chambers) counted as atrial | Record any known ventricular count, and repeat the ESVEA analysis without participants known to have 480 or more ventricular beats per day |
| Undetected AF counted as extra beats | Apply the watch-suspected AF rule (Section 8.1): leave out the irregular time, count extra beats in the rest, and refer for clinical review |
| A short illness causing extra beats | Defer acutely unwell patients (E6) |
| Medicines that lower extra beats | Record beta-blockers and antiarrhythmic drugs |

**Limitation:** without an ECG during the watch week, the study cannot prove that an extra beat is atrial. Results are called **"watch-estimated ESVEA"**.

---

## 8. AF during the watch week

Section 3.3 covers AF at entry. This section covers irregular rhythm found **after** the watch is returned.

### 8.1 The watch-suspected AF rule

**AF is called "watch-suspected" when the beat intervals stay irregular for at least 30 minutes in a row while the person is still.**

| Step | Rule | Reason |
|---|---|---|
| **1. When** | After the watch is returned, before any ESVEA class is given | Nobody watches the rhythm live, and participants are told this |
| **2. Which data** | Only periods with little movement. **Beats that the watch flags as low quality while the person is still are kept and marked, not deleted** | Movement creates false irregular beats. But Garmin also flags intervals it judges too short or too long, so deleting flagged beats could delete the AF itself |
| **3. Window** | Look at 5 minutes at a time, moving forward by 2.5 minutes | Same as the Fitbit Heart Study (Lubitz et al., 2022) |
| **4. Irregular or not** | Use a measure of how unpredictable the intervals are, such as entropy. Set the cut-off on Icentia11k, then fix it | AF is irregular throughout. Extra beats interrupt a regular rhythm. Entropy was higher in AF than in frequent ectopy in 2,722 patients (Carrara et al., 2015) |
| **5. Decision** | **11 irregular windows in a row, which is 30 minutes, means watch-suspected AF** | In the Fitbit Heart Study, 97.0% of such detections in people aged 65 or over were AF on ECG (Lubitz et al., 2022) |

**Why one 5-minute window is not enough:** in a Garmin study of 200 people, single 5-minute windows found 97.1% of AF but were wrong in 13.2% of windows without AF (Chang et al., 2022). Patients with many extra beats could be lost by mistake.

**What happens next:**

| Watch result | ESVEA class | Other data | Action |
|---|---|---|---|
| **30 minutes or more irregular** | **Given from the AF-free time only,** if that time still meets the coverage rule. If not, no class | Kept for RO3 wear time and coverage. Left out of the main RO4b analysis, and added in a repeat analysis | The study doctor informs the treating team. An ECG is needed to confirm AF, and the team decides on it |
| **Irregular for 5 to under 30 minutes (possible short AF)** | Count twice: with and without the irregular periods. **If both counts give the same class, report it. If not, report "ESVEA uncertain"** | Kept | Report how many, and repeat the ESVEA analysis without them |
| **Not irregular** | Given as normal | Kept | Report as **"no suspected AF found"**, never as "no AF" |

**Checks before the rule is used:**

1. Test it on Icentia11k patients who were not used to set the cut-off. Their records carry labels for AF, atrial flutter and extra beats.
2. Report how often it wrongly marks patients with **480 or more extra atrial beats per day**. This is the most important error, because it would move true ESVEA cases out of the main result.
3. Fix the cut-off, and agree it with cardiology, before recruitment starts.

**Limits:**

- **It misses some AF.** Section 8.3 explains how often and why.
- **It can miss atrial flutter** when the pulse is steady.
- **The published figures come from other watches and other people,** and the high accuracy was measured in people who had already had one alert. They may not hold for Garmin intervals after stroke.
- **It marks watch-suspected AF.** It does not diagnose AF.

### 8.2 AF and ESVEA in the same patient

Both can occur in one patient, at different times. In 208 patients with stroke or TIA, extra atrial beats were counted in a 24-hour period **free from AF**. Patients whose AF came and went had a median of **29 per hour**, against **4 per hour** in patients without AF (Weber-Krüger et al., 2013). Only 4 of 229 recordings had no AF-free 24-hour period.

| Time in the recording | Can extra atrial beats be counted? |
|---|---|
| **During AF** | No. The atria have no regular beat, so no beat can be called "early" |
| **Between AF episodes** | Yes |
| **AF all the time** | No AF-free time, so no ESVEA class |

So each participant with watch-suspected AF is handled like this:

1. Remove the irregular periods.
2. Check that the time left still meets the normal coverage rule.
3. Count extra beats in the time left, and give one of these results:

| Count in the AF-free time | Result reported |
|---|---|
| **480 or more per day** | **Watch-suspected AF with watch-estimated ESVEA** |
| **Under 480 per day** | **Watch-suspected AF, ESVEA not shown.** It is not called "no ESVEA", because some removed time may have been frequent extra beats |
| **Not enough AF-free time** | Watch-suspected AF, ESVEA not assessable |

**Reporting:** the main ESVEA proportion uses participants without watch-suspected AF. Those with watch-suspected AF are shown as their own group, and a second proportion includes them. MonDAFIS also reported AF and ESVEA as separate groups (Haeusler et al., 2025).

### 8.3 How a watch can miss AF

**A watch that shows no AF does not prove that there is no AF.**

| Study | Who | AF found by the watch |
|---|---|---|
| Ding et al. (2023) | Stroke survivors, 14 days | **3 of 5** people with AF (60%, 95% CI 14.7 to 94.7) |
| Meza et al. (2023) | 70 stroke patients in hospital, Fitbit alert after at least 4 hours | **34%** |
| Lubitz et al. (2022) | People with an earlier Fitbit alert, 1 week, 30-minute rule | **67.6%** |
| Pan et al. (2025) | 72 patients with known AF, Amazfit watch against a 7-day Holter | Depends on the length of the episode (next table) |

| Length of the AF episode (Pan et al., 2025) | Found by pulse sensor | Found by watch ECG software |
|---|---:|---:|
| 30 seconds to 5 minutes | 23.3% | 0.5% |
| 5 to 60 minutes | 64.8% | 10.2% |
| 1 to 24 hours | 81.8% | 72.7% |
| Over 24 hours | 100% | 100% |

None of these studies tested a Garmin watch.

**Why AF is missed, and what this study does:**

| Cause | Evidence | What this study does |
|---|---|---|
| **The episode is too short** | See the table above. After stroke, many AF episodes lasted only minutes (Weber-Krüger et al., 2013) | Mark irregular periods of 5 to under 30 minutes as possible short AF |
| **The person is moving** | 22.1% of people with AF had it only while awake, but the Fitbit data came mostly from sleep (Lubitz et al., 2022) | Report how many still, usable hours each person has, by day and by night |
| **The watch is off or charging** | 3 of 18 people had AF only while the watch was off (Wasserlauf et al., 2019) | Ask for short charging times, and report wear time |
| **The pulse is steady** | In atrial flutter the pulse can be regular, so there is nothing irregular to see | Stated as a limit. Only an ECG can show it |
| **The watch removes unusual beats** | Garmin flags very short and very long intervals | Keep flagged beats when the person is still |
| **A 30-second ECG is taken at the wrong moment** | After a watch alert, twice-daily 30-second ECGs for a week were estimated to confirm AF in 19.0%, against 32.2% with a 1-week ECG (Lubitz et al., 2025) | Never read a normal Garmin ECG as "no AF" |
| **AF does not occur that week** | In the same study, the estimated yield rose to 60.8% with a 4-week ECG (Lubitz et al., 2025) | Stated as a limit of a 7-day recording |

**Why this matters for ESVEA:** missed AF can look like many extra beats. For example, 20 minutes of AF at 90 beats per minute is 1,800 beats. If a third of them look early, that adds 600 false extra beats, which is above 480 for that day. Spread over 7 days it adds about 86 per day. *The one-third is an assumption, used only to show the size of the problem.*

**Why the 30-minute rule is not made shorter:** a shorter rule would find more AF, but would also mark more patients who only have frequent extra beats. Those are the patients this study needs. The 5-minute level is used as a warning, not as watch-suspected AF.

**Test before recruitment:** on Icentia11k, apply the same data losses as a watch. Then report how much AF is found for episodes under 5 minutes, 5 to 30 minutes, and over 30 minutes. Each Icentia11k segment is only about 70 minutes long, so longer episodes cannot be tested there.

**For participants:** tell them before consent that a normal watch result does not rule out AF, and that their usual hospital checks must continue.

---

## 9. Numbers

### 9.1 How many ESVEA cases to expect

ESVEA here means an average of 480 or more premature atrial beats per day.

| Cohort of 34 analysed | Assumed rate | Expected cases | Likely range |
|---|---:|---:|---:|
| No enrichment, 18 or over | 22% | 7 | 3 to 12 |
| **This design, lower estimate** | **28%** | **10** | **5 to 15** |
| **This design, higher estimate** | **34%** | **12** | **6 to 17** |

**Where the rates come from:**

- **No enrichment:** 21.7% of MonDAFIS patients had 480 or more beats per day (Haeusler et al., 2025).
- **Lower estimate:** the 28.2% seen at age 70 or over in Find-AF 2 (Wasser et al., 2025), because most participants are expected to be in this age group. Its definition was 30 or more beats per hour, or a run of 20 or more, so it is not the same as 480 per day.
- **Higher estimate:** calculated from the MonDAFIS rate and the average ages of its patients with and without ESVEA, assuming that ages follow a normal curve.
- **Patients aged 60 to 69 through Routes A to D:** about 5 or 6 of the 40. Their rate is not known, so both estimates assume that it is at least as high as at age 70 or over. This is likely for Route A and least certain for Routes B and D.
- **Likely range:** central 95% of a binomial distribution. It does not include uncertainty in the assumed rates.

**These are planning figures, not results.** They come from German studies, and the watch itself may miss beats.

**Patients without ESVEA are still included.** About two thirds of the cohort is expected to be below the threshold, so no separate comparison group is needed to see how the method behaves at lower counts.

### 9.2 How many patients to screen

| Stage | Number |
|---|---:|
| Stroke or TIA patients who meet step 1 in Section 2 | **about 250** |
| Aged 60 or over (59%) | about 150 |
| Meet at least one of Routes A to E | about 80 |
| Able to consent, pass the fitting check and agree (50%, assumed) | **40 recruited** |
| Complete enough data to analyse (85%) | **34 analysed** |

**Where the 80 come from:**

| Group | Share of the 250 | How it was estimated |
|---|---:|---|
| Aged 70 or over (Route E) | about 27% | Average age at a Malaysian hospital, 62.75 years (SD 12.08) (Loh et al., 2022) |
| Aged 60 to 69, through Routes A to D | about 4% to 5% | 16.7% have a Holter and 38.3% an echocardiogram (National Stroke Registry Malaysia, 2026). Assumed to qualify: 30% of those with a Holter, 6% to 23% of those with an echocardiogram, and 5% through an ECG |

- **About 8 to 10 of the 40** are expected to have a score of 2 or more without any special effort. Filling all 10 kept places may therefore mean screening up to about 310 patients.
- **Route D is not counted,** because its rate at PPUM is unknown, including how many patients have a watch AF alert. Any patients it adds lower the 250.
- **Patients with AF suspected by a doctor are not counted here.** Their number at PPUM is unknown, and excluding them raises the number to screen.
- **E8 removes a few patients,** which raises the number slightly.

### 9.3 Check PPUM records before ethics submission

Use `drafts/PPUM_Record_Check_Form.xlsx` for the last 100 ischaemic stroke or TIA discharges. It needs seven short entries per patient and works out the result. **First obtain PPUM's permission to read the records.** Ask the ethics committee whether this check needs its own approval. Do not enter names, identity card numbers or hospital numbers.

| Result for the 100 discharges | Action |
|---|---|
| The eligible number, scaled to the planned recruitment period, reaches 80 | Use the design as written |
| It does not reach 80 | Lower Route E to **age 65 or over**. About 43% of patients would then qualify through age alone and about 190 would need screening, but the ESVEA rate would fall |

The decision is made once, before recruitment starts, and written in the protocol.

---

## 10. What changes in the analysis

| Part | Effect of enrichment | Rule |
|---|---|---|
| **RO3, 3 or more valid days** | Cut-offs stay at 50% and 75%, but the result describes this higher-risk, older group | Report as feasibility in the enriched group, not in all stroke survivors |
| **RO3, daily count and stability** | Likely to improve, because more participants have high counts | Report overall, and for a route score of 1 against 2 or more. Describe the two groups only, because they are small |
| **Watch-suspected AF** | Slightly more likely, because the group is older and has more atrial signs | Apply the rule in Section 8.1. Report how many were marked, and how many of them also have ESVEA in their AF-free time. Give the ESVEA proportion without them (main) and with them |
| **Entry through a watch AF alert** | Adds patients with an irregular rhythm, some of whom may have AF | Report how many entered this way, and how many were later confirmed as AF. Repeat the ESVEA analysis without them |
| **RO3, ESVEA proportion** | Raised by design | **Never report as how common ESVEA is after stroke** |
| **RO4b, watch against risk scores** | Most participants are aged 70 or over, so scores that rely on age will separate them less well | Report agreement only. Do not claim that the watch is better than the scores |
| **RO4b, link with left atrial size** | Slightly distorted, because an enlarged atrium is one way to enter | Keep it descriptive. Repeat it without participants who entered only through Route B |
| **RO1, RO2 and RO4a** | None. They use other datasets | No change |

---

## 11. Route F (optional): 30-second watch ECG

**Status: proposed. It is not used until the supervisor and the ethics committee approve it.**

Some Garmin watches have an ECG app. The wearer touches the metal ring with a thumb and finger for 30 seconds. The app then shows sinus rhythm, AFib or inconclusive, and keeps the tracing.

**Two things open the route: an AFib label from the app, or an extra atrial beat seen on the tracing by the study doctor.**

| App label | What it means for ESVEA | Effect on entry |
|---|---|---|
| **AFib** | The rhythm looked irregular to the app. This may be AF, or frequent extra beats. It is not a diagnosis | **Opens Route F.** The study doctor still reads the tracing, for safety and to record the cause |
| **Inconclusive** | Unclear. In one study of adults aged 65 or over, 67.2% of the inconclusive tracings that could be read showed repeated extra beats and 0.2% showed AF. Those tracings were taken during symptoms or after an irregular rhythm alert (van Steijn et al., 2025) | **Opens no route by itself, and excludes nobody.** The study doctor reads the tracing |
| **Sinus rhythm** | Normal for those 30 seconds only. An extra beat may still be on the tracing | **Opens no route by itself.** The study doctor reads the tracing |

**After an AFib label:**

| What the study doctor finds | Decision |
|---|---|
| **Not AF, whatever the cause** | Stays in. Record the cause: atrial beats, ventricular beats or a poor signal |
| **Cannot tell** | Stays in. Inform the treating team |
| **AF or atrial flutter, confirmed before the 7-day recording starts** | Exclude (E3), and inform the treating team |
| **AF or atrial flutter, confirmed later** | Stays in, and is reported in the watch-suspected AF group (Section 8.1) |

**One caution:** an AFib label from a 30-second ECG is stronger evidence of real AF than a pulse alert. In Garmin's own study, 100% of the readings that could be classified and were in sinus rhythm were labelled correctly (Garmin, 2025). Some of these patients will therefore be confirmed as AF and excluded.

**How it works:**

| Item | Rule |
|---|---|
| **Who is offered it** | Patients aged 60 to 69 with no route from A to E and no reason for exclusion. Everyone aged 70 or over already enters through Route E |
| **When** | After consent, at a visit that is already booked, and **before** the 7-day recording |
| **What is done** | Three 30-second readings, seated, with the arm resting on a table. The researcher does this |
| **What opens the route** | An **AFib label** on any of the three readings, **or one or more** extra atrial beats seen by the study doctor. Beats from the ventricles do not count |
| **Points** | **1.** Only the highest of A, C, D and F is counted |
| **Who cannot do it** | Patients who cannot hold the watch with the other hand, for example because of a weak arm. They are recorded as "not done", never as "normal" |

**Why an extra beat gets 1 point here, when Route C gives 2:** three readings last 90 seconds in total, so they can also catch beats in people with a low daily count. An extra beat seen this way is therefore a weaker sign of ESVEA than one seen on a 10-second ECG.

| True daily count | Chance that a 10-second ECG shows a beat | One 30-second reading | Three readings |
|---:|---:|---:|---:|
| 50 | 1% | 2% | 5% |
| 120 | 1% | 4% | 12% |
| **480** | **5%** | **15%** | **39%** |
| 1,000 | 11% | 29% | 65% |

*Calculated by assuming that beats are spread evenly over the day. Real beats come in clusters, so the true chance is probably lower.*

**What it would add:** about 35 patients would take the check (half of the 70 aged 60 to 69 with no other route). It would find about **3 to 5 more eligible patients**, of whom about 2 would have ESVEA. This assumes the 13.7% rate at age 60 to 69, 480 beats per day in those with ESVEA and 50 to 120 in the others. Patients who enter through an AFib label would be extra, and no study gives their number.

**Why the tracing can be read:** Garmin reports that the size and position of the P wave, which shows the atria firing, matched a standard lead I ECG. It also reports 11.5% inconclusive recordings in its own study (Garmin, 2025). No independent test of the Garmin app was found.

**Limits:**

1. **A clear tracing proves nothing.** At 480 beats per day, about 6 in 10 patients would show no beat in three readings. A negative check means "no route found", not "no ESVEA".
2. **The app was made to separate AF from sinus rhythm,** not to find extra beats. Garmin states that it is not for people with a known arrhythmia other than AF, or with a pacemaker. This is why patients with a recorded atrial run, atrial tachycardia or SVT are not offered it.
3. **It is not a concurrent ECG.** It is taken before the watch week and is never used to judge the accuracy of the watch count.
4. **It needs a watch model with the ECG app enabled.** The app is available in Malaysia on selected models only.

---

## 12. Points to confirm

1. **How many PPUM stroke patients are aged 70 or over,** and how often Routes A to D are written in the records.
2. **Whether the ethics committee allows** the researcher to screen records before consent, and who gives access to the patient list.
3. **Whether cardiology and neurology agree** with Routes A to E, their weights (Section 5.3), the words in Section 5.2, the rhythm groups and two open points in Section 7, and who will act as study doctor.
4. **Whether the ethics committee accepts** supported consent, a witness for patients who cannot read, and no consent by a legal representative.
5. **Whether the watch can be used without the patient's own smartphone,** and how the 5-minute fitting check is read. Test both when the device arrives.
6. **Whether Dr Bryan approves Route F.** The decision for RO3 is no concurrent ECG. Route F is taken before the recording week, but it is still an ECG collected by the study. It also needs a watch with the ECG app, and a study doctor to read the tracings.
7. **Whether cardiology agrees with the watch-suspected AF rule** (Section 8.1), and who contacts the treating team when it is met.
8. **Whether cardiology and the ethics committee agree that a watch AF alert can include a patient, while AF suspected by a doctor excludes** (Section 3.3), and how quickly the treating team must be told.
9. **Whether the title needs a qualifier.** It refers to post-stroke survivors in general, while the cohort is now a higher-risk group.

---

## 13. Text ready for the proposal

**Eligibility (replaces the current text in Section 3.5):**

> RO3 uses an enriched cohort. Eligible participants are aged 60 years or over, have been discharged home, are within 90 days of an ischaemic stroke or TIA, have no AF confirmed or suspected by a physician (a smartwatch AF alert alone is not an exclusion), and meet at least one of five criteria in their existing records: (a) 120 or more premature atrial beats per 24 hours, a run of 20 or more beats, or frequent atrial ectopy on a Holter report; (b) an enlarged left atrium on an echocardiogram report, or a left atrial volume index above 34 mL/m²; (c) at least one premature atrial beat recorded on an ECG; (d) a recorded short atrial arrhythmia, or an AF alert from a smartwatch that no physician has confirmed; or (e) age 70 years or over. Age 70 is included because ESVEA was found in 28.2% of ischaemic stroke patients aged 70 or over, against 13.7% of those aged 60 to 69 (calculated from Wasser et al., 2025). Requiring at least one criterion follows the approach of the ARCADIA trial (Kamel et al., 2024). Each criterion is weighted: 3 points for (a), 2 for (c), and 1 each for (b), (d) and (e). Only the highest of (a), (c) and (d) is counted, because all three describe the rhythm and may reflect the same ectopy. An unconfirmed AF alert is accepted because frequent atrial ectopy was found in 24.6% of people who had an irregular pulse alert but no AF on later ECG monitoring (calculated from Perino et al., 2021). If AF is confirmed before the recording starts, the patient is excluded. A total of 1 or more is required, and ten of the 40 places are kept for participants with a total of 2 or more. The weights were set before recruitment from published effect sizes and a simulation, and have not been validated. Patients whose existing Holter report of at least 20 hours shows fewer than 120 premature atrial beats per 24 hours and no run of 20 or more beats are not eligible. Other exclusions are haemorrhagic stroke, stroke mimic or cerebral venous thrombosis, an existing indication for long-term anticoagulation, a pacemaker or implanted device that can record AF, and no steady watch pulse signal on either wrist. Patients who are acutely unwell or have untreated hyperthyroidism are deferred and rescreened. Arm weakness, aphasia, cognitive impairment and lack of a smartphone are not exclusions, provided the participant can give consent with support. Eligibility is assessed by the researcher from existing records, and no additional hospital test or tracing review is requested. Eligible patients are approached consecutively, and clinical risk scores are not used for selection because they are comparators in RO4b.

**Watch-suspected AF during the watch week (add to Section 3.5):**

> Atrial fibrillation is suspected when beat intervals recorded at rest are irregular in 11 consecutive 5-minute windows, each overlapping the last by half, which equals at least 30 minutes (Lubitz et al., 2022). The irregularity cut-off is set on labelled Icentia11k records, tested in patients not used to set it, and fixed before recruitment. For participants who meet this rule, the irregular periods are removed and the ectopy count uses only the remaining time, if it meets the coverage rule, because ectopy can be measured between AF episodes (Weber-Krüger et al., 2013). They are reported as a separate group and are left out of the main ESVEA proportion. A second analysis includes them. The study doctor informs the treating team. Irregular periods of 5 to under 30 minutes are marked as possible short AF, and the ectopy count is calculated with and without them. The rule marks watch-suspected AF and is not a diagnosis, and its absence does not exclude AF: in stroke survivors, a smartwatch system detected AF in 3 of 5 people who had it on an ECG patch (Ding et al., 2023). Recordings are not reviewed in real time, and participants are told this before consent.

**Route F (add to the eligibility text only if approved):**

> Patients aged 60 to 69 years who meet none of the five criteria are offered three 30-second single-lead ECG readings on the study watch before the 7-day recording. They become eligible if the app labels a reading as AF, or if the study doctor sees at least one premature atrial beat. The study doctor reads every tracing, and a patient whose AF is confirmed before the recording starts is excluded. These readings are not used to assess the accuracy of the watch-derived count.

**Limitation:**

> Because the cohort is enriched, the observed proportion with ESVEA does not estimate its prevalence after stroke, and the feasibility findings apply to older survivors, most of them aged 70 or over. Estimates from enriched samples may be biased if the selection is not accounted for (Pinsky & Gallas, 2012). As no concurrent ECG is recorded, the watch count may include ventricular beats, and ESVEA is reported as watch-estimated.

**Sentences to remove from the proposal:** that eligibility is broad, and that consecutive sampling avoids enriching for high-risk patients. Both contradict this design.

---

## 14. References

Each entry links to its Consensus record, except the Malaysian good clinical practice guideline and the registry report, which link to their own websites, Binici et al. (2010), Lang et al. (2015) and Sullivan et al. (2004), which are in PubMed, and Vargova et al. (2026), which links to the conference website. Måneheim et al. (2023) and Vargova et al. (2026) are conference abstracts. Lu et al. (2026) was read in full from a copy on a co-author's website.

- Ahmed, S., Hisamatsu, T., Kadota, A., Fujiyoshi, A., Segawa, H., Torii, S., Takashima, N., Kondo, K., Nakagawa, Y., Ueshima, H., & Miura, K. (2022). Premature atrial contractions and their determinants in a general population of Japanese men. *Circulation Journal, 86*(8), 1298–1306. https://doi.org/10.1253/circj.CJ-21-0872 [Consensus](https://consensus.app/papers/details/w:598a69fa-a9a8-40da-90d2-47acf3ae485a/?utm_source=claude_desktop)
- Berry-Noronha, A., Bonavia, L., Wilson, D., Eranti, A., Rasmussen, M. U., Sajadieh, A., Kreimer, F., Gotzmann, M., & Sahathevan, R. (2023). Predicting risk of AF in ischaemic stroke using sinus rhythm ECG abnormalities: A meta-analysis. *European Stroke Journal, 8*(3), 712–721. https://doi.org/10.1177/23969873231172559 [Consensus](https://consensus.app/papers/details/w:278459c8-9762-4e51-8958-03eb5f25ef03/?utm_source=claude_desktop)
- Binici, Z., Intzilakis, T., Nielsen, O. W., Køber, L., & Sajadieh, A. (2010). Excessive supraventricular ectopic activity and increased risk of atrial fibrillation and stroke. *Circulation, 121*(17), 1904–1911. https://doi.org/10.1161/CIRCULATIONAHA.109.874982
- Carrara, M., Carozzi, L., Moss, T. J., de Pasquale, M., Cerutti, S., Ferrario, M., Lake, D. E., & Moorman, J. R. (2015). Heart rate dynamics distinguish among atrial fibrillation, normal sinus rhythm and sinus rhythm with frequent ectopy. *Physiological Measurement, 36*(9), 1873–1888. https://doi.org/10.1088/0967-3334/36/9/1873 [Consensus](https://consensus.app/papers/details/w:8800d2be-870b-4a08-9ceb-119e71493318/?utm_source=claude_desktop)
- Chang, P.-C., Wen, M.-S., Chou, C.-C., Wang, C.-C., & Hung, K.-C. (2022). Atrial fibrillation detection using ambulatory smartwatch photoplethysmography and validation with simultaneous Holter recording. *American Heart Journal, 247*, 55–62. https://doi.org/10.1016/j.ahj.2022.02.002 [Consensus](https://consensus.app/papers/details/w:8cb0d400-672d-4e7b-8a12-5c80394d52ae/?utm_source=claude_desktop)
- Charlton, P. H., Marozas, V., Mejía-Mejía, E., Kyriacou, P. A., & Mant, J. (2025). Determinants of photoplethysmography signal quality at the wrist. *PLOS Digital Health, 4*(6), Article e0000585. https://doi.org/10.1371/journal.pdig.0000585 [Consensus](https://consensus.app/papers/details/w:f3463168-7ccc-490e-b4b6-86d6b269bd5d/?utm_source=claude_desktop)
- Ding, E. Y., Tran, K.-V., Lessard, D., Wang, Z., Han, D., Mohagheghian, F., Mensah Otabil, E., Noorishirazi, K., Mehawej, J., Filippaios, A., Naeem, S., Gottbrecht, M. F., Fitzgibbons, T. P., Saczynski, J. S., Barton, B., Chon, K., & McManus, D. D. (2023). Accuracy, usability, and adherence of smartwatches for atrial fibrillation detection in older adults after stroke: Randomized controlled trial. *JMIR Cardio, 7*, Article e45137. https://doi.org/10.2196/45137 [Consensus](https://consensus.app/papers/details/w:532740bf-ed9b-4f80-9b5c-598177c01b02/?utm_source=claude_desktop)
- Eerikäinen, L. M., Bonomi, A. G., Schipper, F., Dekker, L. R. C., de Morree, H. M., Vullings, R., & Aarts, R. M. (2020). Detecting atrial fibrillation and atrial flutter in daily life using photoplethysmography data. *IEEE Journal of Biomedical and Health Informatics, 24*(6), 1610–1618. https://doi.org/10.1109/JBHI.2019.2950574 [Consensus](https://consensus.app/papers/details/w:a908f080-0c7f-4670-8221-53bbd82506d2/?utm_source=claude_desktop)
- Florentin, M., Sagris, D., Tasoudis, P., Korompoki, E., Veltkamp, R., D'Anna, L., Wachter, R., Milionis, H., & Ntaios, G. (2024). Detection of atrial fibrillation after stroke due to large or small vessel disease: Systematic review and meta-analysis. *International Journal of Stroke, 20*(4), 401–410. https://doi.org/10.1177/17474930241292988 [Consensus](https://consensus.app/papers/details/w:0432b574-ce90-448f-a941-de7419ba1d0c/?utm_source=claude_desktop)
- Garmin. (2025). *Garmin ECG app: Instructions for use* (Revision W). https://static.garmin.com/pumac/ECG_Instructions_for_Use_Rev_W.pdf
- Haeusler, K. G., Tütüncü, S., Fiessler, C., Jawad-Ul-Qamar, M., Kunze, C., Schurig, J., Dietzel, J., Krämer, M., Petzold, G. C., Royl, G., Helberg, T., Thomalla, G., Nabavi, D. G., Röther, J., Laufs, U., Veltkamp, R., Heuschmann, P. U., Kirchhof, P., Olma, M. C., & Endres, M. (2025). Excessive supraventricular ectopic activity in patients with acute ischemic stroke is associated with atrial fibrillation detection within 24 months after stroke: A predefined analysis of the MonDAFIS study. *Journal of the American Heart Association, 14*(2). https://doi.org/10.1161/jaha.123.034512 [Consensus](https://consensus.app/papers/details/w:05c003b9-a1b2-4862-9a0b-ac1719a5fb67/?utm_source=claude_desktop)
- Heckbert, S. R., Jensen, P. N., Austin, T. R., Chen, L. Y., Post, W. S., Ambale Venkatesh, B., Soliman, E. Z., Floyd, J. S., Sotoodehnia, N., Kronmal, R. A., & Lima, J. A. C. (2021). Associations of left atrial function and structure with supraventricular ectopy: The Multi-Ethnic Study of Atherosclerosis. *Journal of the American Heart Association, 10*(4). https://doi.org/10.1161/JAHA.120.018093 [Consensus](https://consensus.app/papers/details/w:f5d3f29f-b675-4047-9860-be24551753c0/?utm_source=claude_desktop)
- Kamel, H., Longstreth, W. T., Tirschwell, D. L., Kronmal, R. A., Marshall, R. S., Broderick, J. P., Aragón García, R., Plummer, P., Sabagha, N., Pauls, Q., Cassarly, C., Dillon, C. R., Di Tullio, M. R., Hod, E. A., Soliman, E. Z., Gladstone, D. J., Healey, J. S., Sharma, M., Chaturvedi, S., et al. (2024). Apixaban to prevent recurrence after cryptogenic stroke in patients with atrial cardiopathy: The ARCADIA randomized clinical trial. *JAMA, 331*(7), 573. https://doi.org/10.1001/jama.2023.27188 [Consensus](https://consensus.app/papers/details/w:4728d90d-8e41-4763-941f-12ad439ebeee/?utm_source=claude_desktop)
- Kerola, T., Dewland, T. A., Vittinghoff, E., Heckbert, S. R., Stein, P. K., & Marcus, G. M. (2019). Predictors of atrial ectopy and their relationship to atrial fibrillation risk. *Europace, 21*(6), 864–870. https://doi.org/10.1093/europace/euz008 [Consensus](https://consensus.app/papers/details/w:2f41df9d-170e-4981-8d70-1b1ecbd090aa/?utm_source=claude_desktop)
- Kobayashi, M., Shinohara, T., & Usuda, S. (2021). Accuracy of wrist-worn heart rate monitors during physical therapy sessions among hemiparetic inpatients with stroke. *Journal of Physical Therapy Science, 33*(1), 45–51. https://doi.org/10.1589/jpts.33.45 [Consensus](https://consensus.app/papers/details/w:bd8c65dd-6d1e-4b33-96f5-057f3ed6effe/?utm_source=claude_desktop)
- Kuridze, N., Etsadashvili, K., & Minadze, E. (2026). Evaluation of the efficacy and safety of ethacizine in the management of premature atrial and ventricular contractions: A prospective study (ETHAPRO). *Future Cardiology*. https://doi.org/10.1080/14796678.2026.2686702 [Consensus](https://consensus.app/papers/details/w:1259baa6-d68a-4d3b-aa4d-e951b4a4a5e8/?utm_source=claude_desktop)
- Lang, R. M., Badano, L. P., Mor-Avi, V., Afilalo, J., Armstrong, A., Ernande, L., Flachskampf, F. A., Foster, E., Goldstein, S. A., Kuznetsova, T., Lancellotti, P., Muraru, D., Picard, M. H., Rietzschel, E. R., Rudski, L., Spencer, K. T., Tsang, W., & Voigt, J.-U. (2015). Recommendations for cardiac chamber quantification by echocardiography in adults: An update from the American Society of Echocardiography and the European Association of Cardiovascular Imaging. *Journal of the American Society of Echocardiography, 28*(1), 1–39.e14. https://doi.org/10.1016/j.echo.2014.10.003
- Liu, Y.-H., Chen, L.-C., Guo, Y.-S., & Lin, H.-J. (2025). Validation of blood pressure measurement using a smartwatch in patients with acute ischemic stroke. *Medicine, 104*(33), Article e42899. https://doi.org/10.1097/MD.0000000000042899 [Consensus](https://consensus.app/papers/details/w:ea8df787-1bb6-4a58-8928-1edebfe2c013/?utm_source=claude_desktop)
- Loh, H. C., Ganasegeran, K., Lim, Y. F., & Looi, I. (2022). Comparison among demographics, risk factors, clinical manifestations, and outcomes of stroke subtypes: Findings from a Malaysian stroke-ready hospital. *Neurology Asia, 27*(1), 25–34. https://doi.org/10.54029/2022kdt [Consensus](https://consensus.app/papers/details/w:30fe4e23-43e3-4367-90af-853846f44a68/?utm_source=claude_desktop)
- Lu, B., Dong, Q., Desai, S., Zhou, H., Tanade, C., Lee, S., & Kang, C. (2026). Feasibility of ectopic beat detection and count estimation from smartwatch-based photoplethysmography. In *IEEE International Conference on Acoustics, Speech and Signal Processing*. https://doi.org/10.1109/icassp55912.2026.11463615 [Consensus](https://consensus.app/papers/details/w:b9a56746-bc5f-4463-8d90-08074da488ad/?utm_source=claude_desktop)
- Lubitz, S. A., Faranesh, A. Z., Selvaggi, C., Atlas, S. J., McManus, D. D., Singer, D. E., Pagoto, S., McConnell, M. V., Pantelopoulos, A., & Foulkes, A. S. (2022). Detection of atrial fibrillation in a large population using wearable devices: The Fitbit Heart Study. *Circulation, 146*(19), 1415–1424. https://doi.org/10.1161/CIRCULATIONAHA.122.060291 [Consensus](https://consensus.app/papers/details/w:0ce93b1b-0fb4-4a21-ab63-bf6aabccb44c/?utm_source=claude_desktop)
- Lubitz, S. A., McConnell, M. V., Selvaggi, C., Krishnamoorthy, A., Atlas, S. J., McManus, D. D., Pagoto, S., Singer, D. E., Pantelopoulos, A., Foulkes, A. S., & Faranesh, A. Z. (2025). Wearable irregular heart rhythm detection recurrences and electrocardiographic atrial fibrillation confirmation: The Fitbit Heart Study. *Circulation: Arrhythmia and Electrophysiology, 18*(7). https://doi.org/10.1161/CIRCEP.124.013565 [Consensus](https://consensus.app/papers/details/w:01b379fe-44fa-4e95-9f05-f5b7975b42e3/?utm_source=claude_desktop)
- Måneheim, A., Persson, A. P., Slusarczyk, M., Healey, J., Engstrom, G., & Johnson, L. (2023). How reliable are single day electrocardiogram measurements to detect excessive supraventricular ectopic activity? [Abstract]. *European Heart Journal, 44*(Suppl. 2), Article ehad655.303. https://doi.org/10.1093/eurheartj/ehad655.303 [Consensus](https://consensus.app/papers/details/w:cff2d6f4-2b09-4a2f-9414-5115cec39d20/?utm_source=claude_desktop)
- Manninger, M., Lercher, I., Hermans, A. N. L., Isaksen, J. L., Prassl, A. J., Zirlik, A., Vernooy, K., Chaldoupi, S.-M., Luermans, J., ter Bekke, R. M. A., Kanters, J. K., Plank, G., Scherr, D., Pock, T., & Linz, D. (2025). Machine-learning guided differentiation between photoplethysmography waveforms of supraventricular and ventricular origin. *Computer Methods and Programs in Biomedicine, 267*, Article 108798. https://doi.org/10.1016/j.cmpb.2025.108798 [Consensus](https://consensus.app/papers/details/w:51d3fbad-2b04-4919-a749-5dc4c79a423f/?utm_source=claude_desktop)
- Md Fadzil, N. H., Shahar, S., Singh, D. K. A., Rajikan, R., Vanoh, D., Mohamad Ali, N., & Mohd Noah, S. A. (2023). Digital technology usage among older adults with cognitive frailty: A survey during COVID-19 pandemic. *Digital Health, 9*. https://doi.org/10.1177/20552076231207594 [Consensus](https://consensus.app/papers/details/w:de870036-117e-4dcb-9679-485ba42a4193/?utm_source=claude_desktop)
- Meza, C., Juega, J., Francisco, J., Santos, A., Duran, L., Rodriguez, M., Alvarez-Sabin, J., Sero, L., Ustrell, X., Bashir, S., Serena, J., Silva, Y., Molina, C., & Pagola, J. (2023). Accuracy of a smartwatch to assess heart rate monitoring and atrial fibrillation in stroke patients. *Sensors, 23*(10), Article 4632. https://doi.org/10.3390/s23104632 [Consensus](https://consensus.app/papers/details/w:9c24227f-533d-4b95-a2ae-ff6480720683/?utm_source=claude_desktop)
- Ministry of Health Malaysia. (2026). *Malaysian guideline for good clinical practice* (5th ed.). https://ummc-mrec.org/_files/ugd/b247e8_7f6aeb08a47140af8307657d1b36a631.pdf
- National Stroke Registry Malaysia. (2026). *Malaysia National Stroke Registry report 2017–2024*. Ministry of Health Malaysia. https://neuro.org.my/assets/pdf/Malaysia%20National%20Stroke%20Registry%202017-2024%20(eBook%20Version).pdf
- Pan, Y., Chen, E., Jie, S., Huo, D., Ding, Z., Zhou, J., Jiang, J., Li, J., & Huo, Y. (2025). Continuous atrial fibrillation monitoring using a wearable smartwatch: Using long-term Holter as reference. *Digital Health, 11*. https://doi.org/10.1177/20552076251314105 [Consensus](https://consensus.app/papers/details/w:6dfdeb68-63a8-426b-af8b-739ba1a82722/?utm_source=claude_desktop)
- Perino, A. C., Gummidipundi, S. E., Lee, J., Hedlin, H., Garcia, A., Ferris, T., Balasubramanian, V., Gardner, R. M., Cheung, L., Hung, G., Granger, C. B., Kowey, P., Rumsfeld, J. S., Russo, A. M., True Hills, M., Talati, N., Nag, D., Tsay, D., Desai, S., . . . Perez, M. V. (2021). Arrhythmias other than atrial fibrillation in those with an irregular pulse detected with a smartwatch: Findings from the Apple Heart Study. *Circulation: Arrhythmia and Electrophysiology, 14*(10), Article e010063. https://doi.org/10.1161/CIRCEP.121.010063 [Consensus](https://consensus.app/papers/details/w:8be6c818-2d7b-4847-8c75-386163353dae/?utm_source=claude_desktop)
- Pinsky, P. F., & Gallas, B. (2012). Enriched designs for assessing discriminatory performance: Analysis of bias and variance. *Statistics in Medicine, 31*(6), 501–515. https://doi.org/10.1002/sim.4432 [Consensus](https://consensus.app/papers/details/w:224c21f2-4dde-4333-80f6-0a3ab07cee9b/?utm_source=claude_desktop)
- Rantanen, J. M., Riahi, S., Schmidt, E. B., Johansen, M. B., Søgaard, P., & Christensen, J. H. (2020). Arrhythmias in patients on maintenance dialysis: A cross-sectional study. *American Journal of Kidney Diseases, 75*(2), 214–224. https://doi.org/10.1053/j.ajkd.2019.06.012 [Consensus](https://consensus.app/papers/details/w:cee73cd4-2012-413b-bd63-271890dbc477/?utm_source=claude_desktop)
- Sanna, T., Diener, H.-C., Passman, R. S., Di Lazzaro, V., Bernstein, R. A., Morillo, C. A., Rymer, M. M., Thijs, V., Rogers, T., Beckers, F., Lindborg, K., & Brachmann, J. (2014). Cryptogenic stroke and underlying atrial fibrillation. *New England Journal of Medicine, 370*(26), 2478–2486. https://doi.org/10.1056/nejmoa1313600 [Consensus](https://consensus.app/papers/details/w:dea8a0c2-046a-49fb-b690-49dc20033a31/?utm_source=claude_desktop)
- Shiggins, C., Ryan, B., Dewan, F., Bernhardt, J., O'Halloran, R., Power, E., Lindley, R. I., McGurk, G., & Rose, M. L. (2024). Inclusion of people with aphasia in stroke trials: A systematic search and review. *Archives of Physical Medicine and Rehabilitation, 105*(3), 580–592. https://doi.org/10.1016/j.apmr.2023.06.010 [Consensus](https://consensus.app/papers/details/w:b291fba0-a169-44f4-9bd3-4841843ecb2b/?utm_source=claude_desktop)
- Sullivan, L. M., Massaro, J. M., & D'Agostino, R. B., Sr. (2004). Presentation of multivariate data for clinical use: The Framingham Study risk score functions. *Statistics in Medicine, 23*(10), 1631–1660. https://doi.org/10.1002/sim.1742
- van Steijn, N., Roos, J., Somsen, G. A., Blok, S., Knops, R. E., Tulevski, I. I., & Winter, M. M. (2025). Is a single-lead smartwatch ECG capable of detecting a wider spectrum of arrhythmias in clinical practice? [Abstract]. *European Heart Journal, 46*(Suppl. 1), Article ehaf784.4478. https://doi.org/10.1093/eurheartj/ehaf784.4478 [Consensus](https://consensus.app/papers/details/w:eb232b0b-2ab1-4cdf-9e6f-a9c77af031e2/?utm_source=claude_desktop)
- Vargova, E., Nemcova, A., Saclova, L., Smisek, R., Saleny, V., Sepsi, M., & Nováková, Z. (2026). *Effortless beat-level classification of PACs and PVCs in PPG signals* [Accepted abstract]. Computing in Cardiology 2026. https://cinc.org/2026/Program/accepted/166.html
- Wasser, K., Uhe, T., Schäbitz, W.-R., Köhrmann, M., Dichgans, M., Brachmann, J., Laufs, U., Gelbrich, G., Petroff, D., Prettin, C., Michalski, D., Pelz, J., Kraft, A., Etgen, T., Soda, H., Bethke, F., Schellinger, P. D., Althaus, K., Hamann, G. F., . . . Hlavac, O. (2025). Baseline characteristics of patients with acute ischaemic stroke included in the randomised controlled Find-AF 2 trial. *Neurological Research and Practice, 7*(1). https://doi.org/10.1186/s42466-025-00399-8 [Consensus](https://consensus.app/papers/details/w:8230d023-f35d-444f-b125-222f65252d6c/?utm_source=claude_desktop)
- Wasserlauf, J., You, C., Patel, R., Valys, A., Albert, D., & Passman, R. (2019). Smartwatch performance for the detection and quantification of atrial fibrillation. *Circulation: Arrhythmia and Electrophysiology, 12*(6), Article e006834. https://doi.org/10.1161/CIRCEP.118.006834 [Consensus](https://consensus.app/papers/details/w:3d6675f4-a63d-470a-8f55-1fef06e3b41d/?utm_source=claude_desktop)
- Weber-Krüger, M., Gröschel, K., Mende, M., Seegers, J., Lahno, R., Haase, B., Niehaus, C.-F., Edelmann, F., Hasenfuß, G., Wachter, R., & Stahrenberg, R. (2013). Excessive supraventricular ectopic activity is indicative of paroxysmal atrial fibrillation in patients with cerebral ischemia. *PLoS ONE, 8*(6), Article e67602. https://doi.org/10.1371/journal.pone.0067602 [Consensus](https://consensus.app/papers/details/w:c31218ce-b29b-49f9-8c72-0fe5f62340f4/?utm_source=claude_desktop)
- Weber-Krüger, M., Zapf, A., Protsenko, E., Liman, J., Hamann, G. F., Kermer, P., Wasser, K., Uphaus, T., Gröschel, S., Gröschel, K., & Wachter, R. (2026). Evaluation of predictors indicating paroxysmal atrial fibrillation in patients with acute ischemic strokes: The Find-AF randomised trial. *Neurological Research and Practice, 8*(1). https://doi.org/10.1186/s42466-026-00471-x [Consensus](https://consensus.app/papers/details/w:e59c76c2-0053-42ef-95c7-1afd7e9ea8d3/?utm_source=claude_desktop)
- Wustmann, K., Kucera, J. P., Zanchi, A., Burow, A., Stuber, T., Chappuis, B., Diem, P., & Delacrétaz, E. (2008). Activation of electrical triggers of atrial fibrillation in hyperthyroidism. *The Journal of Clinical Endocrinology & Metabolism, 93*(6), 2104–2108. https://doi.org/10.1210/jc.2008-0092 [Consensus](https://consensus.app/papers/details/w:46aba1f2-68ee-4304-b2f4-2d73b0c3c097/?utm_source=claude_desktop)

### Consensus searches

- Short recordings and daily ectopy: [View these results in Consensus](https://consensus.app/quick/?q=premature+atrial+complexes+on+standard+12-lead+ECG+or+short+recording+predict+high+24-hour+Holter+supraventricular+ectopy+burden&utm_source=claude_desktop)
- Find-AF 2: [View these results in Consensus](https://consensus.app/quick/?q=Find-AF+2+trial+design+intensive+rhythm+monitoring+stroke+patients+60+years+ESVEA+high+risk+intensified+monitoring+rationale&utm_source=claude_desktop)
- Extra beats on the 12-lead ECG: [View these results in Consensus](https://consensus.app/quick/?q=12-lead+ECG+markers+premature+atrial+complexes+P-wave+PR+interval+predict+atrial+fibrillation+after+ischaemic+stroke+excessive+supraventricular+ectopic+activity&utm_source=claude_desktop)
- Weak arm and watch signal: [View these results in Consensus](https://consensus.app/quick/?q=hemiparetic+paretic+arm+wrist+photoplethysmography+pulse+signal+quality+stroke+smartwatch+affected+versus+unaffected+arm&utm_source=claude_desktop)
- Wrist signal quality: [View these results in Consensus](https://consensus.app/quick/?q=factors+affecting+wrist+photoplethysmography+signal+quality+heart+beat+interval+accuracy+tremor+skin+tone+tattoo+peripheral+perfusion+arrhythmia+motion&utm_source=claude_desktop)
- Aphasia and consent: [View these results in Consensus](https://consensus.app/quick/?q=exclusion+of+stroke+patients+with+aphasia+or+cognitive+impairment+from+research+supported+consent+proxy+recommendations&utm_source=claude_desktop)
- Medicines and thyroid: [View these results in Consensus](https://consensus.app/quick/?q=beta-blocker+or+antiarrhythmic+drug+effect+on+premature+atrial+contraction+frequency%3B+hyperthyroidism+supraventricular+ectopy+Holter+reversible+causes&utm_source=claude_desktop)
- Dialysis: [View these results in Consensus](https://consensus.app/quick/?q=haemodialysis+patients+atrial+premature+beats+arrhythmia+frequency+during+dialysis+monitoring&utm_source=claude_desktop)
- Malaysian older adults and smartphones: [View these results in Consensus](https://consensus.app/quick/?q=Malaysia+older+adults+smartphone+ownership+digital+literacy+barriers+family+assistance+mobile+health&utm_source=claude_desktop)
- Short atrial runs after stroke: [View these results in Consensus](https://consensus.app/quick/?q=atrial+runs+or+supraventricular+tachycardia+on+Holter+or+telemetry+after+ischaemic+stroke+predict+atrial+fibrillation%2C+run+length+in+beats&utm_source=claude_desktop)
- What goes with extra atrial beats: [View these results in Consensus](https://consensus.app/quick/?q=predictors+of+excessive+supraventricular+ectopic+activity+or+frequent+premature+atrial+contractions+in+general+population%3A+age%2C+heart+failure%2C+coronary+disease%2C+prior+stroke%2C+multivariable&utm_source=claude_desktop)
- Stroke patients with and without ESVEA: [View these results in Consensus](https://consensus.app/quick/?q=clinical+characteristics+of+ischemic+stroke+patients+with+excessive+supraventricular+ectopic+activity+compared+with+those+without%2C+age%2C+heart+failure%2C+coronary+artery+disease%2C+previous+stroke&utm_source=claude_desktop)
- Extra atrial beats in Asian populations: [View these results in Consensus](https://consensus.app/quick/?q=premature+atrial+contractions+Asian+population+Holter+prevalence+by+age%2C+stroke+patients%2C+Japan+Taiwan+Korea+China+frequent+PACs+associated+factors&utm_source=claude_desktop)
- ARCADIA entry rules: [View these results in Consensus](https://consensus.app/quick/?q=ARCADIA+trial+atrial+cardiopathy+cryptogenic+stroke+eligibility+P-wave+terminal+force+NT-proBNP+left+atrial+diameter+index+at+least+one+biomarker&utm_source=claude_desktop)
- Normal left atrial size: [View these results in Consensus](https://consensus.app/quick/?q=normal+left+atrial+volume+index+upper+limit+34+mL%2Fm2+echocardiography+guideline+chamber+quantification+Asian+adults+reference+values&utm_source=claude_desktop)
- Building point scores: [View these results in Consensus](https://consensus.app/quick/?q=points-based+risk+score+integer+weights+derived+from+log+odds+ratios+method%2C+correlated+predictors+double+counting%2C+need+for+validation&utm_source=claude_desktop)
- Atrial and ventricular beats on a watch: [View these results in Consensus](https://consensus.app/quick/?q=photoplethysmography+discriminate+premature+atrial+contractions+from+premature+ventricular+contractions+beat+intervals+smartwatch+compensatory+pause+false+detection&utm_source=claude_desktop)
- Rhythms that confuse a watch: [View these results in Consensus](https://consensus.app/quick/?q=causes+of+false+positive+irregular+pulse+detection+PPG+smartwatch+sinus+arrhythmia+premature+beats+atrial+flutter+AV+block+irregular+rhythm&utm_source=claude_desktop)
- Inconclusive watch ECGs: [View these results in Consensus](https://consensus.app/quick/?q=smartwatch+single-lead+ECG+inconclusive+or+unclassified+recordings+atrial+fibrillation+detection+rate+premature+beats&utm_source=claude_desktop)
- The 30-minute AF rule: [View these results in Consensus](https://consensus.app/quick/?q=irregular+rhythm+detection+rule+consecutive+5-minute+windows+30+minutes+photoplethysmography+atrial+fibrillation+positive+predictive+value&utm_source=claude_desktop)
- AF against frequent extra beats: [View these results in Consensus](https://consensus.app/quick/?q=distinguish+atrial+fibrillation+from+frequent+premature+atrial+contractions+using+RR+or+inter-beat+interval+irregularity&utm_source=claude_desktop)
- AF and extra atrial beats in the same patient: [View these results in Consensus](https://consensus.app/quick/?q=premature+atrial+contraction+burden+or+excessive+supraventricular+ectopic+activity+in+patients+with+paroxysmal+atrial+fibrillation+during+sinus+rhythm+compared+with+patients+without+AF&utm_source=claude_desktop)
- AF missed by watches: [View these results in Consensus](https://consensus.app/quick/?q=smartwatch+photoplethysmography+missed+atrial+fibrillation+episodes+sensitivity+by+episode+duration+compared+with+implantable+cardiac+monitor&utm_source=claude_desktop)
- Watches for AF after stroke: [View these results in Consensus](https://consensus.app/quick/?q=smartwatch+atrial+fibrillation+detection+after+ischaemic+stroke+compared+with+insertable+cardiac+monitor+or+ECG+patch+sensitivity&utm_source=claude_desktop)
