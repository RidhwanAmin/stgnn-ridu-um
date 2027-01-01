# Cohort eligibility criteria and risk-score rule (RO3 and RO4b)

**Status:** draft for supervisor and clinician review, revised 2 January 2027 (weak cut-offs removed, see Section 5). Not yet applied to `proposal/source/content.txt`.
**Applies to:** the smartwatch cohort at Pusat Perubatan Universiti Malaya (PPUM), Section 3.5 (RO3) and Section 3.6 (RO4b).
**Evidence:** found through Consensus. Papers were read as abstracts and selected passages, not all in full. Check the full text before citing a paper in the thesis.

Each rule is labelled by its support:

- **Evidence:** a cited study supports the rule directly.
- **By design:** the rule follows from the study question, the definition of ESVEA or what the watch can measure, so it does not depend on a chosen number.
- **Precedent:** a comparable study used the same or a similar rule.
- **Proposal:** a reasoned choice without direct evidence. Clinicians must confirm it.

Precedent alone is not treated as a sufficient reason for a cut-off. Where a cut-off had no reason of its own, it was removed (Section 5).

---

## 1. Cohort in one sentence

Adults aged 18 or over, discharged home and within 90 days of an ischaemic stroke or transient ischaemic attack (TIA) of any cause, with no known atrial fibrillation (AF), who can wear a Garmin watch for 7 days.

## 2. Why this population

### 2.1 Background: what the types of stroke are

A stroke is a sudden loss of brain function caused by damage to the brain's blood supply. It is not one disease (Murphy & Werring, 2020). There are two main groups:

- **Ischaemic stroke: a blockage.** A clot or plaque stops blood reaching part of the brain. This is about 85% of strokes (Murphy & Werring, 2020).
- **Haemorrhagic stroke: a bleed.** A blood vessel bursts. Bleeding into the brain tissue (intracerebral haemorrhage) is about 15% of strokes (Murphy & Werring, 2020). Bleeding around the brain (subarachnoid haemorrhage) is a less common form.

A **TIA** is a brief episode of stroke-like symptoms caused by a temporary blockage. It is traditionally defined as lasting under 24 hours without permanent brain damage, although scans show damage in 30 to 50% of cases (Murphy & Werring, 2020). It is grouped here with ischaemic stroke because the mechanism is the same.

**Cardioembolic stroke is a type of ischaemic stroke, not a separate disease.** "Ischaemic" says what happened: a vessel was blocked. "Cardioembolic" says where the blockage came from: a clot that formed in the heart and travelled to the brain. It causes about 25% of ischaemic strokes, mainly through AF (Murphy & Werring, 2020). The widely used TOAST system sorts ischaemic stroke into five causes:

```text
Stroke and related events
|
|-- Blockage (ischaemic)
|   |-- TIA: temporary blockage
|   `-- Ischaemic stroke, by cause (TOAST)
|       |-- 1. Large artery: plaque or clot from a large artery, such as in the neck
|       |-- 2. Cardioembolic: clot from the heart, mainly due to AF
|       |-- 3. Small vessel: disease of the brain's small arteries
|       |-- 4. Other known cause: for example, a tear in an artery wall
|       `-- 5. Undetermined: no cause, or more than one cause, found (includes most ESUS)
|
|-- Bleed (haemorrhagic)
|   |-- Intracerebral haemorrhage: into the brain tissue
|   `-- Subarachnoid haemorrhage: around the brain
|
`-- Cerebral venous thrombosis: clot in a vein that drains the brain
```

#### Is a stroke caused by the heart or by the brain?

**The damage is always in the brain. The cause can start in the heart, in an artery, or in the brain's own small vessels.** "Heart or brain" is therefore close, but it leaves out the large arteries and the strokes with no cause found.

| Where the cause starts | What happens | Type of stroke | Approximate share | In this study |
|---|---|---|---|---|
| **Heart** | A clot forms in the heart and travels to the brain | Cardioembolic (ischaemic) | 25% of ischaemic strokes | Include if no AF is known and no long-term anticoagulant is needed |
| **Large artery**, often in the neck | Plaque narrows the artery, or a clot breaks off it | Large artery (ischaemic) | 20% of ischaemic strokes | Include |
| **Small vessels in the brain: blocked** | A small artery closes | Small vessel (ischaemic) | 25% of ischaemic strokes | Include |
| **Small vessels in the brain: burst** | A small artery bleeds | Most intracerebral haemorrhage | 80% of non-traumatic intracerebral haemorrhages | Exclude |
| **Not known** | No cause is found after tests | Cryptogenic (ischaemic) | 20 to 30% of ischaemic strokes | Include: hidden AF is one possible cause |

*Shares are from Murphy and Werring (2020). Ischaemic strokes with other known causes, such as an artery tear, are not shown.*

**What this means for the cohort:**

1. **The study does not select by where the cause started.** It selects patients with a blockage and no known AF, then measures ESVEA.
2. **A cause found in an artery or small vessel does not rule out a heart problem.** AF was later found in 6.27% of these patients (Florentin et al., 2024). One patient can have both.
3. **Small vessel disease appears on both sides of the decision.** It can block or burst a vessel. The blocked form is included because the ESVEA threshold was applied in ischaemic stroke; the burst form is excluded because no threshold was found for it.
4. **The effect can also run from brain to heart.** AF seen within days of a stroke may be a result of the stroke, not its cause (Lasek-Bal et al., 2024). The same may be true of ectopy. The watch is worn after the stroke, so this study cannot show which came first.

### 2.2 Which types are included and excluded

**The rule is definite: every blockage type is included, meaning all ischaemic stroke and TIA, and every other type is excluded.** This is the same mix of patients in which MonDAFIS applied the ESVEA threshold: 72.6% had ischaemic stroke and 27.4% had TIA (Haeusler et al., 2025). The only blockage patients left out are those who meet an exclusion criterion, such as known AF.

TIA alone is not used, because most of the threshold group had ischaemic stroke. ESVEA was about as common after TIA (23.2%) as after ischaemic stroke (26.1%; calculated from Haeusler et al., 2025), so there is no reason to separate them.

| Group | Type | What it is | Decision | Why | Rule |
|---|---|---|---|---|---|
| Blockage | TIA | Temporary blockage | **Include** | In the threshold group: 27.4% of MonDAFIS patients | I1 |
| Blockage | Large artery stroke | Plaque or clot from a large artery | **Include** | In the threshold group (27.1%); undetected AF is found in some of these patients (Florentin et al., 2024) | I2 |
| Blockage | Small vessel stroke | Disease of the brain's small arteries | **Include** | In the threshold group (25.9%); undetected AF is found in some of these patients (Florentin et al., 2024) | I2 |
| Blockage | Stroke of undetermined cause, including ESUS | No cause identified | **Include** | In the threshold group (30.7%); the most relevant type, because undetected AF may be the cause | I2 |
| Blockage | Stroke of other known cause | For example, arterial tear | **Include** | In the threshold group (2.9%) | I2 |
| Blockage | Cardioembolic stroke, **no AF known** | Clot from another heart source | **Include**, unless long-term anticoagulation is already indicated | In the threshold group (12.5%); AF is still unknown, so the study question applies | I2, E4 |
| Blockage | Cardioembolic stroke, **AF known** | Clot from the heart due to AF | **Exclude** | AF is already found, and the irregular rhythm invalidates the ectopic count | E3 |
| Bleed | Intracerebral haemorrhage | Bleeding into the brain tissue | **Exclude** | Mostly small vessel disease (Goeldlin et al., 2022); no ESVEA threshold found | E1 |
| Bleed | Subarachnoid haemorrhage | Bleeding around the brain | **Exclude** | A bleed, not a blockage; no ESVEA threshold found | E1 |
| Vein | Cerebral venous thrombosis | Clot in a vein of the brain | **Exclude** | A clot carried from the heart reaches the brain through arteries, not veins | E2 |
| Not a stroke | Stroke mimic | For example, migraine or seizure | **Exclude** | No stroke occurred | E2 |

*Percentages are of the 1,435 MonDAFIS patients analysed (Haeusler et al., 2025). The TIA figure describes the event and the others describe its cause, so they overlap and do not add up to 100%.*

Every included patient must also meet the remaining criteria in Sections 3 and 4.

### 2.3 Why ischaemic stroke and TIA

1. **Atrial disease may cause ischaemic stroke, even without AF.** Diseased atrial tissue may form clots that reach the brain (Kato & Takahashi, 2022). Markers of atrial disease were associated with later ischaemic stroke in 3,723 older adults (Kamel et al., 2018).
2. **Excessive supraventricular ectopic activity (ESVEA) is regarded as a marker of atrial disease** (Haeusler et al., 2025). In people without previous stroke or AF, ESVEA was associated with about twice the risk of ischaemic stroke (hazard ratio 1.96; Larsen et al., 2015).
3. **ESVEA predicts later AF after ischaemic stroke** (pooled hazard ratio 2.91; Yang et al., 2022).
4. **The ESVEA threshold used here was applied in this population.** MonDAFIS used 480 or more supraventricular beats per day, or a run of 10 to 29 seconds, in patients with ischaemic stroke or TIA (Haeusler et al., 2025).
5. **TIA belongs in the cohort.** It made up 27.4% of the MonDAFIS analysis group (Haeusler et al., 2025). In a meta-analysis, AF was found in 6.5% of patients after TIA, similar to the rate after ischaemic stroke (Veltkamp et al., 2026).

**Limit of the claim:** the thesis should not state that the participants' strokes were caused by the heart. The claim is that some patients have undetected atrial disease, and that ESVEA may help show who needs longer monitoring. In MonDAFIS, ESVEA was associated with later AF but not with more recurrent strokes over 24 months (Haeusler et al., 2025).

### 2.4 Why not cardioembolic stroke only

Cardioembolic stroke is one type of ischaemic stroke (Section 2.1), in which a cardiac source has already been identified.

1. **It conflicts with the "no known AF" rule.** Cardioembolic stroke is mainly caused by AF (Murphy & Werring, 2020). In one Indonesian hospital, 60% of patients with cardioembolic stroke had AF (Harris et al., 2018). This rests on very few patients, because only 2.1% of 235 were cardioembolic.
2. **Hidden AF occurs in other types too.** AF was found in 6.27% of patients whose stroke was attributed to large or small vessel disease (Florentin et al., 2024).
3. **The stroke label is a poor guide to hidden AF.** In Find-AF randomised, the suspected cause did not predict AF, whereas atrial premature beats did (Weber-Krüger et al., 2026). This supports measuring the heartbeat in all ischaemic subtypes, rather than selecting patients by label.
4. **The threshold comes from the broader group.** Only 12.5% of MonDAFIS patients had a cardioembolic cause (Haeusler et al., 2025). This is below the general figure of about 25%, probably because known AF was excluded.
5. **Recruitment would be impractical.** About 17% of ischaemic strokes in a Singapore hospital were cardioembolic (calculated from Venketasubramanian, 2024). Finding 40 would need about 230 ischaemic stroke patients, before removing those with AF or who decline.
6. **ESVEA and cardioembolic stroke do not always share the same source.** ESVEA arises in or near the atria. A cardioembolic stroke can also come from an infected heart valve, or from a clot that crosses a hole between the atria (Murphy & Werring, 2020). A cardioembolic label therefore does not show that the atria are diseased.

### 2.5 Why not haemorrhagic stroke

1. **The main cause differs.** About 80% of non-traumatic brain haemorrhages arise from cerebral small vessel disease (Goeldlin et al., 2022).
2. **To our knowledge, no ESVEA threshold exists for these patients.** None was found in the searches listed in Section 9.
3. **AF can still occur.** It was newly detected in 5% of 532 patients after brain haemorrhage (Khasiyev et al., 2026), but AF detected after stroke was most common in ischaemic stroke (Guo et al., 2024). The exclusion therefore rests on cause and missing thresholds, not on an absence of arrhythmia.

---

## 3. Inclusion criteria (all required)

| ID | Criterion | Reason | Support |
|---|---|---|---|
| **I1** | Ischaemic stroke confirmed on brain imaging, or TIA diagnosed by a stroke physician | Same population as the ESVEA threshold (Haeusler et al., 2025) | Evidence |
| **I2** | Any ischaemic cause; TOAST class and embolic stroke of undetermined source (ESUS) status recorded, not used for selection | Suspected cause did not predict AF (Weber-Krüger et al., 2026); AF also occurs in large and small vessel stroke (Florentin et al., 2024) | Evidence |
| **I3** | Adult, aged 18 years or over, with no upper limit; age recorded and results also described for under 60 and 60 or over | The ESVEA threshold was applied in patients aged 18 or over (Haeusler et al., 2025). No study found supports a minimum age for ESVEA. See Section 5.1 | Evidence |
| **I4** | Discharged home, and within 90 days of the index event; days since the event recorded | Home wear is what the study tests. The 90-day limit matches CRYSTAL AF (Sanna et al., 2014). See Section 5.2 | By design (discharge); precedent (90 days) |
| **I5** | No AF or atrial flutter in the history, on 12-lead ECG, or on any routine rhythm monitoring; type and duration of monitoring recorded | ESVEA is used to find patients whose AF is still unknown. MonDAFIS used a similar rule (Haeusler et al., 2025) | By design |
| **I6** | Able to give informed consent, and to wear and charge the watch for 7 days, with a carer's help if needed | Needed for usable data. Pulsewatch also required consent and ability to use the system (Dickson et al., 2021) | By design |

## 4. Exclusion criteria (any one)

| ID | Criterion | Reason | Support |
|---|---|---|---|
| **E1** | Haemorrhagic stroke: intracerebral or subarachnoid haemorrhage | Different main cause and no ESVEA threshold found (Section 2.5) | Evidence |
| **E2** | Stroke mimic or cerebral venous thrombosis | Not an arterial ischaemic event, so I1 is not met | By design |
| **E3** | Known AF or atrial flutter | The diagnosis is already made, and an irregular rhythm invalidates an ectopic count from intervals. In a small conference abstract, Garmin heart-rate agreement fell from 0.97 without AF to -0.17 during AF (Pagola & Meza, 2023) | By design |
| **E4** | Existing indication for long-term anticoagulation | Finding AF is less likely to change treatment. Also excluded by MonDAFIS (Haeusler et al., 2025) and Pinnacchio et al. (2026) | Precedent |
| **E5** | Pacemaker, or an implanted device that can record AF | Paced beats distort intervals (Dickson et al., 2021), and a device that records AF already answers the question the watch is meant to help with | By design |
| **E6** | Clinically unstable or acutely unwell, such as an active infection, in the judgement of the treating doctor. **Defer and rescreen once stable** | Wear would not reflect ordinary life at home, and acute illness can trigger AF (Lubitz et al., 2015). No fixed number of days is set. See Section 5.4 | Proposal |
| **E7** | Skin, vascular or other wrist condition preventing wear on both arms | No usable signal | By design |

### 4.1 Cases decided in advance

| Case | Decision | Reason |
|---|---|---|
| Haemorrhagic transformation of an ischaemic infarct | Include | The index event was ischaemic |
| Large-artery or small-vessel stroke | Include | AF is also found in these patients (Florentin et al., 2024) |
| Cardioembolic stroke without AF and without an anticoagulation indication | Include | Meets I5 and does not meet E4 |
| AF suspected during the watch week | Keep in the feasibility results, assign no ESVEA class, refer for clinical review | The count is unreliable during AF, but the wear data remain valid |
| Participant fitted with a watch who returns little or no data | Keep in the primary analysis as not reaching 3 valid days | Removing them would overstate feasibility |
| Frequent ventricular ectopy already known | Include and record the count; repeat the ESVEA analysis without these participants | See Section 5.3 |
| Heart attack or major surgery in the past 30 days | Include if clinically stable, and record the date | See Section 5.4 |
| Beta-blocker or antiarrhythmic drug use | Include and record drug and dose | May lower the ectopic count |
| Arm weakness | Include; wear on the wrist that gives a steady signal and is easiest to fasten, and record the side | Wrist heart-rate error was similar on the paretic (5.9%) and non-paretic (6.7%) sides in 30 stroke patients (Kobayashi et al., 2021). Beat intervals were not tested |

### 4.2 Who confirms the diagnosis

The research team does not create its own definition of stroke. The treating doctors make the diagnosis, and a study clinician confirms it from the record before enrolment.

| Item | Source | Confirmation by the study clinician |
|---|---|---|
| Ischaemic stroke | Treating team's diagnosis in the discharge summary | Brain imaging report agrees and shows no primary haemorrhage |
| TIA | Stroke physician's diagnosis | Clinical notes reviewed more closely, because TIA relies on clinical judgement; unclear cases go to a second clinician |
| TOAST class and ESUS status | Treating team's entry, if recorded | Reassigned from the investigations using published definitions; routine and study labels both kept |

- **Why confirm:** Malaysian hospital and registry data already record ischaemic and haemorrhagic stroke separately (Loh et al., 2022), but routine TOAST labels matched expert review in only 61% of 49 patients at one US centre (Rathburn et al., 2024).
- **Consequence:** TOAST class is not an eligibility criterion (I2), so an error in it cannot wrongly include or exclude a participant.
- **To check at PPUM:** how the diagnosis is recorded, whether TOAST class is recorded, and who will act as study clinician. Diagnosis codes alone should be used to find candidates, not to confirm them (proposal).

---

## 5. Review of the cut-offs

Each numerical limit in the first draft was tested with one question: is there a reason for this exact number, beyond another study having used it? Four limits failed.

| Limit in the first draft | Result | Now |
|---|---|---|
| Age 50 or over | No evidence for 50 | **Removed:** 18 or over |
| At least 14 days after the event | No direct evidence | **Removed:** from discharge |
| Ventricular ectopy above 10% | The number does not achieve its purpose | **Removed:** record and analyse |
| Infarction or surgery within 30 days | Evidence concerns AF, not ESVEA | **Removed:** judged on clinical stability |
| At most 90 days after the event | Precedent only, but some limit is needed | **Kept**, for clinicians to confirm |

### 5.1 Why not age 50, and why not 63.9

**63.9 years is not a cut-off.** It is the average age of MonDAFIS patients without ESVEA. The average with ESVEA was 72.3 years (Haeusler et al., 2025). The standard deviations were 12.7 and 10.5 years, so the two groups overlap widely. The averages show that ESVEA is commoner with age. They do not show an age below which it is absent.

**50 is not supported either.** Pulsewatch used it, but the passages read from its protocol give no reason (Dickson et al., 2021). Conen et al. (2012) studied ectopy only in people aged 50 or over, so that study cannot show what happens below 50.

**What the age evidence does show:**

- Among healthy volunteers, the upper normal limit for single supraventricular beats was 232 per day at ages 40 to 59 and 1,063 per day at ages 60 to 89 (Hashimoto et al., 2023).
- After cryptogenic stroke, implanted monitors found AF in 6% of patients under 60, 27% at 60 to 69, 56% at 70 to 79 and 65% at 80 or over (Uhe et al., 2024).

If a limit were wanted to find more ESVEA, this evidence would point nearer to 60 than 50. Every limit has a cost, however. The table estimates it from the MonDAFIS averages and standard deviations, and from a Malaysian hospital with mean age 62.75 (SD 12.08) years (Loh et al., 2022).

| Minimum age | ESVEA patients kept | Expected with ESVEA among 34 | Malaysian ischaemic stroke patients still eligible |
|---|---:|---:|---:|
| **None (18 or over)** | **100%** | **8.9** | **100%** |
| 50 | 98% | 9.8 | 85% |
| 60 | 88% | 11.4 | 59% |
| 64 | 79% | 12.2 | 46% |

*Estimates only. They assume normally distributed ages, use the full MonDAFIS definition of ESVEA (beats or runs) and leave out patients with AF found on monitoring. The 64 row was calculated at 63.9 years.*

**Decision: 18 or over.**

1. It matches the population in which the threshold was applied.
2. A limit of 50 would add only about one ESVEA participant in 34, while removing about 15% of otherwise eligible patients.
3. RO3 tests whether the watch works in stroke survivors. Leaving out younger patients would narrow that answer.
4. It agrees with the proposal, which already says "adults" and argues against enriching for high-risk patients.

**Cost to state:** younger participants will seldom have ESVEA, so they add feasibility data but little to RO4b. If supervisors prefer to enrich the sample, 60 is easier to defend than 50, and the proposal's statement on enrichment would then need to change. The enriched version of this cohort, with age 60 or over and an atrial sign required, is in `drafts/Enriched_Cohort_Design.md`.

### 5.2 Time since the event (I4)

- **The 14-day start was removed.** It rested on AF being found only in the first 48 hours in 49 of 102 patients with AF (Klammer et al., 2026). That concerns AF, not ESVEA, and most patients would still be in hospital at that stage. A meta-analysis of 28 studies found no link between AF detection and the time from stroke to monitor implantation (Tsivgoulis et al., 2019).
- **Starting earlier is also closer to the source of the threshold.** MonDAFIS recorded ECG within days of admission (Haeusler et al., 2025).
- **The 90-day limit is precedent, not proof.** CRYSTAL AF enrolled within 90 days of the event (Sanna et al., 2014), and an outpatient telemetry study used 3 months (Lasek-Bal et al., 2024). Some limit is needed so that the cohort describes recent stroke. Days since the event are recorded so that any effect can be examined.

### 5.3 Ventricular ectopy

- **The concern is real.** Without an ECG, the watch may count ventricular beats as supraventricular ones.
- **The 10% limit does not solve it.** At an average of 70 beats per minute there are about 100,800 beats per day, so 10% is about 10,000 beats. The ESVEA threshold is 480 per day, which is only 0.5%. A patient with 2% ventricular beats would pass the 10% rule and could still be wrongly classed as having ESVEA.
- **A stricter limit is impractical.** Ventricular ectopy was present in 85.8% of MonDAFIS patients over 24 hours (Thießen et al., 2026), and many patients may have no recorded count.
- **The 10% figure came from a different purpose.** Theurl et al. (2023) used it for heart rate variability over 30 minutes, not for counting ectopic beats.
- **Decision:** include these patients, record any known count, and repeat the ESVEA analysis without those known to have 480 or more ventricular beats per day. State as a limitation that the watch count may include ventricular beats.

### 5.4 Recent heart attack, surgery or illness

- **The 30 days came from a definition of AF triggers** in the Framingham Heart Study (Lubitz et al., 2015). No evidence was found that ectopy settles by day 30.
- **A trigger does not make the rhythm finding meaningless.** AF returned within 5 years in 42% of people whose first episode had such a trigger (Lubitz et al., 2015).
- **Decision:** defer only patients who are clinically unstable, and record recent infarction, surgery, infection and thyroid disease.

### 5.5 Still to be confirmed by clinicians and supervisors

1. **The 90-day limit** (I4).
2. **No minimum age above 18**, or 60 if enrichment is preferred (I3).
3. **Who judges clinical stability**, and how it is recorded (E6).
4. **The difference in timing:** the threshold was measured within days of stroke, and this cohort is recorded after discharge. ESVEA frequency may differ, which must be stated as a limitation.
5. **The referral route** for suspected AF during wear.
6. **The study clinician** who confirms each diagnosis (Section 4.2).

---

## 6. Risk-score rule

> **Rule:** clinical risk scores are **not** used to include or exclude any participant. Score components are recorded at baseline for every participant. The scores describe the cohort and act as comparators in RO4b.

### 6.1 Reasons

1. **The scores predict AF, not ESVEA.** Median CHA₂DS₂-VASc was 5 (interquartile range 4 to 6) with ESVEA and 4 (3 to 5) without (Haeusler et al., 2025). The overlap is too large to separate the groups.
2. **Selecting by score would bias RO4b.** RO4b compares wearable-based selection with score-based selection. Removing low-score patients first would make that comparison unfair.
3. **Score cut-offs miss many patients.** In 384 patients with ESUS, suggested HAVOC and Brown ESUS-AF cut-offs would have missed 55% and 44% of those who developed AF (Grygorowicz et al., 2023).
4. **Age carries much of the information.** Age alone matched AS5F in one cohort (both AUC 0.69; Costa et al., 2026).
5. **Performance is inconsistent.** Across studies, AUC ranged from 0.54 to 0.94 (Kishore et al., 2022). None of nine scores was accurate enough in 194 monitored patients (Mele et al., 2025).

### 6.2 What a cut-off would do to recruitment

AS5F gives 0.76 points per year of age, plus 9 points for stroke with NIHSS 5 or below, or 21 points for NIHSS above 5 (Uphaus et al., 2019). A cut-off of about 67.5 has been proposed (cited in Costa et al., 2026). The minimum qualifying ages below are calculated from that formula.

| Index event | Calculation | Minimum age, whole years |
|---|---|---:|
| TIA | 67.5 / 0.76 = 88.8 | 89 |
| Stroke, NIHSS 5 or below | (67.5 - 9) / 0.76 = 77.0 | 77 |
| Stroke, NIHSS above 5 | (67.5 - 21) / 0.76 = 61.2 | 62 |

With a likely mean age near 63 years (Loh et al., 2022), most mild strokes and TIAs would be excluded. CHA₂DS₂-VASc has the opposite problem: previous stroke or TIA already scores 2 points, so a cut-off of 2 excludes nobody.

### 6.3 Role of each score

| Score | AUC for AF after stroke | Role |
|---|---|---|
| **AS5F** | 0.69 (Costa et al., 2026); 0.73 in Taiwan, C-index (Hsieh et al., 2022); 0.73 (Pinnacchio et al., 2026) | Main comparator: needs only age, event type and NIHSS, and was developed after stroke and TIA |
| **C₂HEST** | 0.70 (Pinnacchio et al., 2026); 0.77 (Palaiodimou et al., 2024) | Comparator |
| **HAVOC** | 0.61 (Palaiodimou et al., 2024); 0.66 (Pinnacchio et al., 2026) | Comparator |
| **CHA₂DS₂-VASc** | 0.58 (Palaiodimou et al., 2024) | Cohort description; weak comparator |
| **Brown ESUS-AF** | 0.67 (Palaiodimou et al., 2024); 0.76 (Pinnacchio et al., 2026) | Comparator in the ESUS subgroup only; needs echocardiography |

The Palaiodimou and Pinnacchio cohorts had cryptogenic stroke or ESUS, so their values may not carry over to a broader ischaemic cohort.

### 6.4 How the scores are used

1. **Baseline:** record every score component, including admission NIHSS, and left atrial size where echocardiography was done. Report missing components.
2. **Screening log:** compare AS5F between enrolled patients and eligible patients who were not enrolled, to show whether the sample is representative. Ethics approval must cover these data.
3. **RO4b:** each score selects the same number of participants as the watch classifies ESVEA-positive. At the MonDAFIS rate for 480 or more beats per day alone (21.7%; Haeusler et al., 2025), this is about 7 of 34.
4. **Ties:** whole-number scores will often tie at the selection boundary. Fix a tie-break rule before analysis. Proposed rule: average the agreement results over all possible, or many random, ways of breaking the tie.
5. **Interpretation:** RO4b stays descriptive. The cohort is too small to show which method is better.

**Limitation to state:** with no minimum age, many participants may have low scores and no ESVEA, so RO4b will compare selection among few positive cases.

---

## 7. Baseline data needed to apply these rules

| Domain | Items |
|---|---|
| Index event | Date, stroke or TIA, imaging result, TOAST class, ESUS status, admission NIHSS, side of any arm weakness |
| Rhythm work-up | 12-lead ECG result, type and hours of monitoring, any AF or flutter, ventricular ectopic beats per day if known |
| History for scores | Age, sex, hypertension, diabetes, heart failure, coronary disease, peripheral vascular disease, valve disease, chronic obstructive pulmonary disease, thyroid disease, height and weight, previous stroke or TIA |
| Echocardiography | Left atrial size, ejection fraction, valve findings, where available |
| Medication | Beta-blocker, antiarrhythmic drug, anticoagulant, antiplatelet |
| Temporary triggers | Recent infarction or surgery with date, active infection, thyroid status |
| Watch | Wrist worn, skin condition, carer support |
| Screening log | Each patient screened, criterion failed (by ID), reason for declining |

## 8. Text ready for the proposal

> Eligible participants are adults aged 18 years or over, discharged home and within 90 days of an imaging-confirmed ischaemic stroke or a physician-diagnosed TIA, without known AF. No higher minimum age is set, because the ESVEA threshold was applied in adults aged 18 years or over (Haeusler et al., 2025) and a higher limit would narrow the feasibility findings; age is recorded and results are also described for participants under 60 and aged 60 or over. Diagnoses are made by the treating team and confirmed by a study clinician from the clinical record. All ischaemic subtypes are eligible, rather than cardioembolic stroke alone, because cardioembolic stroke denotes a cardiac source that has already been identified, whereas this study concerns patients in whom AF has not been detected. Occult AF also occurs after strokes attributed to large or small vessel disease (Florentin et al., 2024), so subtype is recorded but not used for selection. Haemorrhagic stroke is excluded because it arises predominantly from cerebral small vessel disease (Goeldlin et al., 2022) and, to our knowledge, has no established ESVEA threshold. Patients with an existing long-term anticoagulation indication, or with a pacemaker or AF-recording implant, are also excluded, and those who are clinically unstable are deferred. Known ventricular ectopy is recorded rather than excluded, and the ESVEA analysis is repeated without participants known to have 480 or more ventricular beats per day. Clinical risk scores are not eligibility criteria, because they were developed to predict AF rather than ESVEA and serve as comparators in RO4b; their components are recorded at baseline for all participants.

---

## 9. References

Each entry links to its Consensus record. Entries marked **[Abstract]** are conference abstracts and carry less weight.

- Conen, D., Adam, M., Roche, F., Barthelemy, J.-C., Felber Dietrich, D., Imboden, M., Künzli, N., von Eckardstein, A., Regenass, S., Hornemann, T., Rochat, T., Gaspoz, J.-M., Probst-Hensch, N., & Carballo, D. (2012). Premature atrial contractions in the general population: Frequency and risk factors. *Circulation, 126*(19), 2302–2308. https://doi.org/10.1161/circulationaha.112.112300 [Consensus](https://consensus.app/papers/details/w:40a5b181-1bd6-4114-81e7-920b5b783633/?utm_source=claude_desktop)
- Costa, A. F., García, R., Álvarez, M. J., Valverde, R., Pérez, I., Cruces, J., Doblas, P., Serrano, F. J., Bustos, M. L., Moreno, D., Ruz, C., González, L. E., Lara, V., Muñoz, C., & Agüera-Morales, E. (2026). External validation of the AS5F score and the role of left atrial dilatation in post-stroke/TIA atrial fibrillation detection. *Biomedicines, 14*(6), Article 1378. https://doi.org/10.3390/biomedicines14061378 [Consensus](https://consensus.app/papers/details/w:9c428a34-1d05-4f87-8cdf-bedd22af91b4/?utm_source=claude_desktop)
- Dickson, E. L., Ding, E. Y., Saczynski, J. S., Han, D., Moonis, M., Fitzgibbons, T. P., Barton, B., Chon, K., & McManus, D. D. (2021). Smartwatch monitoring for atrial fibrillation after stroke: The Pulsewatch Study: Protocol for a multiphase randomized controlled trial. *Cardiovascular Digital Health Journal, 2*(4), 231–241. https://doi.org/10.1016/j.cvdhj.2021.07.002 [Consensus](https://consensus.app/papers/details/w:aeb08244-8501-4f71-ba1c-cdb665197345/?utm_source=claude_desktop)
- Florentin, M., Sagris, D., Tasoudis, P., Korompoki, E., Veltkamp, R., D'Anna, L., Wachter, R., Milionis, H., & Ntaios, G. (2024). Detection of atrial fibrillation after stroke due to large or small vessel disease: Systematic review and meta-analysis. *International Journal of Stroke, 20*(4), 401–410. https://doi.org/10.1177/17474930241292988 [Consensus](https://consensus.app/papers/details/w:0432b574-ce90-448f-a941-de7419ba1d0c/?utm_source=claude_desktop)
- Goeldlin, M., Stewart, C., Radojewski, P., Wiest, R., Seiffge, D., & Werring, D. J. (2022). Clinical neuroimaging in intracerebral haemorrhage related to cerebral small vessel disease: Contemporary practice and emerging concepts. *Expert Review of Neurotherapeutics, 22*(7), 579–594. https://doi.org/10.1080/14737175.2022.2104157 [Consensus](https://consensus.app/papers/details/w:7ea71cfd-a746-4eb9-b72f-0487d85b1ca3/?utm_source=claude_desktop)
- Grygorowicz, C., Benali, K., Serzian, G., Mouhat, B., Duloquin, G., Pommier, T., Didier, R., Laurent, G., Béjot, Y., Maille, B., Vuillier, F., Badoz, M., & Guenancia, C. (2023). Value of HAVOC and Brown ESUS-AF scores for atrial fibrillation on implantable cardiac monitors after embolic stroke of undetermined source. *Journal of Stroke and Cerebrovascular Diseases, 33*(1), Article 107451. https://doi.org/10.1016/j.jstrokecerebrovasdis.2023.107451 [Consensus](https://consensus.app/papers/details/w:a486fe01-1fbe-4508-9b29-02594a644a2f/?utm_source=claude_desktop)
- Guo, J., Li, Z., Gu, H., Yang, K., Liu, Y., Lu, J., Wang, D., Jia, J., Zhang, J., Wang, Y., & Zhao, X. (2024). Prevalence, risk factors and prognostic value of atrial fibrillation detected after stroke after haemorrhagic versus ischaemic stroke. *Stroke and Vascular Neurology, 9*(6), 652–659. https://doi.org/10.1136/svn-2023-002974 [Consensus](https://consensus.app/papers/details/w:b674807d-e70c-4893-88b6-94c902f39883/?utm_source=claude_desktop)
- Haeusler, K. G., Tütüncü, S., Fiessler, C., Jawad-Ul-Qamar, M., Kunze, C., Schurig, J., Dietzel, J., Krämer, M., Petzold, G. C., Royl, G., Helberg, T., Thomalla, G., Nabavi, D. G., Röther, J., Laufs, U., Veltkamp, R., Heuschmann, P. U., Kirchhof, P., Olma, M. C., & Endres, M. (2025). Excessive supraventricular ectopic activity in patients with acute ischemic stroke is associated with atrial fibrillation detection within 24 months after stroke: A predefined analysis of the MonDAFIS study. *Journal of the American Heart Association, 14*(2). https://doi.org/10.1161/jaha.123.034512 [Consensus](https://consensus.app/papers/details/w:05c003b9-a1b2-4862-9a0b-ac1719a5fb67/?utm_source=claude_desktop)
- Harris, S., Sungkar, S., Rasyid, A., Kurniawan, M., Mesiano, T., & Hidayat, R. (2018). TOAST subtypes of ischemic stroke and its risk factors: A hospital-based study at Cipto Mangunkusumo Hospital, Indonesia. *Stroke Research and Treatment, 2018*, 1–6. https://doi.org/10.1155/2018/9589831 [Consensus](https://consensus.app/papers/details/w:34bebd96-7f3e-4290-8378-627539e87e5f/?utm_source=claude_desktop)
- Hashimoto, K., Harada, N., Kimata, M., Kawamura, Y., Fujita, N., Sekizawa, A., Ono, Y., Obuchi, Y., Takayama, T., Kasamaki, Y., & Tanaka, Y. (2023). Age-related reference intervals for ambulatory electrocardiographic parameters in healthy individuals. *Frontiers in Cardiovascular Medicine, 10*, Article 1099157. https://doi.org/10.3389/fcvm.2023.1099157 [Consensus](https://consensus.app/papers/details/w:4e96b91c-198c-4c7c-9b57-085b423df271/?utm_source=claude_desktop)
- Hsieh, C.-Y., Kao, H.-M., Sung, K.-L., Sposato, L. A., Sung, S.-F., & Lin, S.-J. (2022). Validation of risk scores for predicting atrial fibrillation detected after stroke based on an electronic medical record algorithm: A registry-claims-electronic medical record linked data study. *Frontiers in Cardiovascular Medicine, 9*. https://doi.org/10.3389/fcvm.2022.888240 [Consensus](https://consensus.app/papers/details/w:2515d1c5-cdf0-4aad-9d77-b7ffc8090003/?utm_source=claude_desktop)
- Kamel, H., Bartz, T. M., Elkind, M. S. V., Okin, P. M., Thacker, E. L., Patton, K. K., Stein, P. K., deFilippi, C. R., Gottesman, R. F., Heckbert, S. R., Kronmal, R. A., Soliman, E. Z., & Longstreth, W. T. (2018). Atrial cardiopathy and the risk of ischemic stroke in the CHS (Cardiovascular Health Study). *Stroke, 49*(4), 980–986. https://doi.org/10.1161/strokeaha.117.020059 [Consensus](https://consensus.app/papers/details/w:8f977912-f93e-4e61-a2e4-ac7913a6e386/?utm_source=claude_desktop)
- Kato, Y., & Takahashi, S. (2022). Atrial cardiopathy and cryptogenic stroke. *Frontiers in Neurology, 13*. https://doi.org/10.3389/fneur.2022.839398 [Consensus](https://consensus.app/papers/details/w:4dc12c98-1e65-499e-b1a5-2894d4e1601d/?utm_source=claude_desktop)
- Khasiyev, F., Oh, K., Velazquez, A., Song, S., Carmona, J., Fliginger, D., Ghoshal, S., Agarwal, S., Park, S., Claassen, J., Connolly, E. S., & Roh, D. J. (2026). Risk factors and outcomes associated with atrial fibrillation detected after intracerebral hemorrhage. *Neurocritical Care, 45*(2), 535–542. https://doi.org/10.1007/s12028-026-02479-2 [Consensus](https://consensus.app/papers/details/w:3cc9f3aa-fe65-41eb-abcb-ccc30d32f4ca/?utm_source=claude_desktop)
- Kishore, A. K., Hossain, M. J., Cameron, A., Dawson, J., Vail, A., & Smith, C. J. (2022). Use of risk scores for predicting new atrial fibrillation after ischemic stroke or transient ischemic attack: A systematic review. *International Journal of Stroke, 17*(6), 608–617. https://doi.org/10.1177/17474930211045880 [Consensus](https://consensus.app/papers/details/w:427ed35d-40a9-4310-8376-15e22d8b0445/?utm_source=claude_desktop)
- Klammer, M. G., Reimann, L., Richter, O., Lieschke, S., Stengl, H., Hellwig, S., Schoels, M., Nelde, A., Villringer, K., Meisel, A., Doehner, W., Nolte, C. H., Meisel, C., Endres, M., & Scheitz, J. F. (2026). Atrial fibrillation burden during in-patient cardiac monitoring after acute ischaemic stroke. *European Stroke Journal, 11*(7). https://doi.org/10.1093/esj/aakag079 [Consensus](https://consensus.app/papers/details/w:fcf40b28-d2e3-447f-9b99-3587055592ee/?utm_source=claude_desktop)
- Kobayashi, M., Shinohara, T., & Usuda, S. (2021). Accuracy of wrist-worn heart rate monitors during physical therapy sessions among hemiparetic inpatients with stroke. *Journal of Physical Therapy Science, 33*(1), 45–51. https://doi.org/10.1589/jpts.33.45 [Consensus](https://consensus.app/papers/details/w:bd8c65dd-6d1e-4b33-96f5-057f3ed6effe/?utm_source=claude_desktop)
- Larsen, B. S., Kumarathurai, P., Falkenberg, J., Nielsen, O. W., & Sajadieh, A. (2015). Excessive atrial ectopy and short atrial runs increase the risk of stroke beyond incident atrial fibrillation. *Journal of the American College of Cardiology, 66*(3), 232–241. https://doi.org/10.1016/j.jacc.2015.05.018 [Consensus](https://consensus.app/papers/details/w:05712f99-3b6c-4672-9ebc-d5d0ab9ccb5c/?utm_source=claude_desktop)
- Lasek-Bal, A., Konka, A., Puz, P., Boidol, J., Kosarz-Lanczek, K., Puz, A., Wagner-Kusz, A., Tomasik, A., & Student, S. (2024). The usefulness of outpatient cardiac telemetry in patients with cryptogenic stroke. *Journal of Clinical Medicine, 13*(13), Article 3819. https://doi.org/10.3390/jcm13133819 [Consensus](https://consensus.app/papers/details/w:0c693b1e-8652-439d-92e5-2f7a4deca219/?utm_source=claude_desktop)
- Loh, H. C., Ganasegeran, K., Lim, Y. F., & Looi, I. (2022). Comparison among demographics, risk factors, clinical manifestations, and outcomes of stroke subtypes: Findings from a Malaysian stroke-ready hospital. *Neurology Asia, 27*(1), 25–34. https://doi.org/10.54029/2022kdt [Consensus](https://consensus.app/papers/details/w:30fe4e23-43e3-4367-90af-853846f44a68/?utm_source=claude_desktop)
- Lubitz, S. A., Yin, X., Rienstra, M., Schnabel, R. B., Walkey, A. J., Magnani, J. W., Rahman, F., McManus, D. D., Tadros, T. M., Levy, D., Vasan, R. S., Larson, M. G., Ellinor, P. T., & Benjamin, E. J. (2015). Long-term outcomes of secondary atrial fibrillation in the community: The Framingham Heart Study. *Circulation, 131*(19), 1648–1655. https://doi.org/10.1161/circulationaha.114.014058 [Consensus](https://consensus.app/papers/details/w:7e6577a6-d6d3-487e-8f48-f4adfc8afca6/?utm_source=claude_desktop)
- Mele, F., Scopelliti, G., La Volpe, L., Ferrari Aggradi, C., Molitierno, N., Cova, I., Arosio, R., Schiavone, M., Fainardi, E., Salvadori, E., Bertora, P., Forleo, G., & Pantoni, L. (2025). Prediction scores of subclinical atrial fibrillation in patients with cryptogenic stroke and transient ischemic attack. *International Journal of Stroke, 20*(9), 1150–1158. https://doi.org/10.1177/17474930251341101 [Consensus](https://consensus.app/papers/details/w:ac4f5abb-f1f7-455b-97f3-61472cecfc38/?utm_source=claude_desktop)
- Murphy, S. J. X., & Werring, D. J. (2020). Stroke: Causes and clinical features. *Medicine, 48*(9), 561–566. https://doi.org/10.1016/j.mpmed.2020.06.002 [Consensus](https://consensus.app/papers/details/w:1bfa7737-c7a4-40dc-82fa-804903cce68f/?utm_source=claude_desktop)
- Pagola, J., & Meza, C. M. B. (2023). Accuracy of real time heart rate monitoring using smartwatch in a stroke care unit **[Abstract]**. *Europace, 25*(Suppl. 1). https://doi.org/10.1093/europace/euad122.572 [Consensus](https://consensus.app/papers/details/w:fc546978-938d-4195-bb29-056786e45230/?utm_source=claude_desktop)
- Palaiodimou, L., Theodorou, A., Triantafyllou, S., Dilaveris, P., Flevari, P., Giannopoulos, G., Kossyvakis, C., Adreanides, E., Tympas, K., Nikolopoulos, P., Zompola, C., Bakola, E., Chondrogianni, M., Magiorkinis, G., Deftereos, S., Giannopoulos, S., Tsioufis, K., Filippatos, G., & Tsivgoulis, G. (2024). Performance of different risk scores for the detection of atrial fibrillation among patients with cryptogenic stroke. *Stroke, 55*(2), 454–462. https://doi.org/10.1161/strokeaha.123.044961 [Consensus](https://consensus.app/papers/details/w:f68b5891-6ac9-426a-8f17-1eb2fa2081d5/?utm_source=claude_desktop)
- Pinnacchio, G., Scacciavillani, R., Narducci, M. L., Perna, F., Bencardino, G., Frisullo, G., Broccolini, A., Della Marca, G., Caliandro, P., Di Giorgi, N., Lenkowicz, J., Carcagnì, A., Calabresi, P., Sanna, T., & Pelargonio, G. (2026). External validation of published scoring systems to predict incident atrial fibrillation after cryptogenic stroke/embolic stroke of undetermined source. *Journal of the American Heart Association, 15*(13), Article e047601. https://doi.org/10.1161/jaha.125.047601 [Consensus](https://consensus.app/papers/details/w:f559b7fd-d5c2-4ee9-86bc-4fd3be7e9143/?utm_source=claude_desktop)
- Rathburn, C. M., Mun, K. T., Sharma, L. K., & Saver, J. L. (2024). TOAST stroke subtype classification in clinical practice: Implications for the Get With The Guidelines-Stroke nationwide registry. *Frontiers in Neurology, 15*. https://doi.org/10.3389/fneur.2024.1375547 [Consensus](https://consensus.app/papers/details/w:ad09e9ff-8ec1-4bb8-8ca2-ea026ec72bca/?utm_source=claude_desktop)
- Sanna, T., Diener, H.-C., Passman, R. S., Di Lazzaro, V., Bernstein, R. A., Morillo, C. A., Rymer, M. M., Thijs, V., Rogers, T., Beckers, F., Lindborg, K., & Brachmann, J. (2014). Cryptogenic stroke and underlying atrial fibrillation. *New England Journal of Medicine, 370*(26), 2478–2486. https://doi.org/10.1056/nejmoa1313600 [Consensus](https://consensus.app/papers/details/w:dea8a0c2-046a-49fb-b690-49dc20033a31/?utm_source=claude_desktop)
- Theurl, F., Schreinlechner, M., Sappler, N., Toifl, M., Dolejsi, T., Hofer, F., Massmann, C., Steinbring, C., Komarek, S., Mölgg, K., Dejakum, B., Böhme, C., Kirchmair, R., Reinstadler, S., & Bauer, A. (2023). Smartwatch-derived heart rate variability: A head-to-head comparison with the gold standard in cardiovascular disease. *European Heart Journal: Digital Health, 4*(3), 155–164. https://doi.org/10.1093/ehjdh/ztad022 [Consensus](https://consensus.app/papers/details/w:5dccba6b-f3d5-4951-a3a1-2799dbcd0436/?utm_source=claude_desktop)
- Thießen, N., Olma, M. C., Tütüncü, S., Jawad-Ul-Qamar, M., Kunze, C., Thomalla, G., Nabavi, D. G., Röther, J., Laufs, U., Veltkamp, R., Heuschmann, P. U., Kirchhof, P., Endres, M., Haeusler, K. G., & Schnabel, R. B. (2026). Holter-ECG findings after acute ischemic stroke and TIA: A systematic analysis of the MonDAFIS randomized trial. *Scientific Reports, 16*(1), Article 16812. https://doi.org/10.1038/s41598-026-54603-z [Consensus](https://consensus.app/papers/details/w:0e9662ef-0be5-4c83-b88a-ecc4a21e333c/?utm_source=claude_desktop)
- Tsivgoulis, G., Katsanos, A. H., Köhrmann, M., Caso, V., Perren, F., Palaiodimou, L., Deftereos, S., Giannopoulos, S., Ellul, J., Krogias, C., Mavridis, D., Triantafyllou, S., Alexandrov, A. W., Schellinger, P. D., & Alexandrov, A. V. (2019). Duration of implantable cardiac monitoring and detection of atrial fibrillation in ischemic stroke patients: A systematic review and meta-analysis. *Journal of Stroke, 21*(3), 302–311. https://doi.org/10.5853/jos.2019.01067 [Consensus](https://consensus.app/papers/details/w:3f945cfc-d6b8-45e3-bf14-afccd062941f/?utm_source=claude_desktop)
- Uhe, T., Keilitz, J., Berrouschot, J., & Wachter, R. (2024). Age-dependent detection of atrial fibrillation with implantable cardiac monitors in patients with cryptogenic stroke. *TH Open, 8*(2), e202–e208. https://doi.org/10.1055/s-0044-1786015 [Consensus](https://consensus.app/papers/details/w:9c4c146f-3fa1-41db-b840-54c7269a7445/?utm_source=claude_desktop)
- Uphaus, T., Weber-Krüger, M., Grond, M., Toenges, G., Jahn-Eimermacher, A., Jauss, M., Kirchhof, P., Wachter, R., & Gröschel, K. (2019). Development and validation of a score to detect paroxysmal atrial fibrillation after stroke. *Neurology, 92*(2). https://doi.org/10.1212/wnl.0000000000006727 [Consensus](https://consensus.app/papers/details/w:6c85f841-4259-4237-bb2a-ff1de7afeaf3/?utm_source=claude_desktop)
- Veltkamp, A. W., Korompoki, E., D'Anna, L., Olma, M. C., Haeusler, K. G., Endres, M., & Veltkamp, R. (2026). Cardiac monitoring for detection of atrial fibrillation after TIA: An updated systematic review and meta-analysis. *International Journal of Stroke, 21*(7), 933–945. https://doi.org/10.1177/17474930261449734 [Consensus](https://consensus.app/papers/details/w:95f06cfa-1451-492c-ae9e-d5bff8058226/?utm_source=claude_desktop)
- Venketasubramanian, N. (2024). Stroke demographics, risk factors, subtypes, syndromes, mechanisms and inter-ethnic differences between Chinese, Malays and Indians in Singapore: A hospital-based study. *Journal of Cardiovascular Development and Disease, 11*(6), Article 180. https://doi.org/10.3390/jcdd11060180 [Consensus](https://consensus.app/papers/details/w:0711cd3a-013b-4091-8f6d-415e1dbd563c/?utm_source=claude_desktop)
- Weber-Krüger, M., Zapf, A., Protsenko, E., Liman, J., Hamann, G. F., Kermer, P., Wasser, K., Uphaus, T., Gröschel, S., Gröschel, K., & Wachter, R. (2026). Evaluation of predictors indicating paroxysmal atrial fibrillation in patients with acute ischemic strokes: The Find-AF randomised trial. *Neurological Research and Practice, 8*(1). https://doi.org/10.1186/s42466-026-00471-x [Consensus](https://consensus.app/papers/details/w:e59c76c2-0053-42ef-95c7-1afd7e9ea8d3/?utm_source=claude_desktop)
- Yang, M., Lin, Y., Cheng, H., Zheng, D., Tan, S., Zhu, L., Li, Z., Wang, X., & Yang, J. (2022). Excessive supraventricular ectopic activity and the risk of atrial fibrillation and stroke: A systematic review and meta-analysis. *Journal of Cardiovascular Development and Disease, 9*(12), Article 461. https://doi.org/10.3390/jcdd9120461 [Consensus](https://consensus.app/papers/details/w:c50d5d1f-3198-4118-8efb-b6a8db935813/?utm_source=claude_desktop)

### Consensus searches

- Ectopy by age: [View these results in Consensus](https://consensus.app/quick/?q=prevalence+of+frequent+premature+atrial+contractions+by+age+group+decade%2C+age+threshold+50+years%2C+Holter+general+population&utm_source=claude_desktop)
- AF after stroke by age: [View these results in Consensus](https://consensus.app/quick/?q=atrial+fibrillation+detection+after+ischaemic+stroke+or+cryptogenic+stroke+in+young+adults+versus+older%2C+age+cut-off+for+prolonged+monitoring+yield&utm_source=claude_desktop)
- Ectopy over time after stroke: [View these results in Consensus](https://consensus.app/quick/?q=time+course+of+supraventricular+ectopic+beats+and+autonomic+dysfunction+after+acute+ischaemic+stroke%2C+serial+Holter+acute+versus+months+later+recovery&utm_source=claude_desktop)
- ESVEA after ischaemic stroke: [View these results in Consensus](https://consensus.app/quick/?q=excessive+supraventricular+ectopic+activity+premature+atrial+contractions+after+ischemic+stroke+predict+atrial+fibrillation+detection&utm_source=claude_desktop)
- Haemorrhagic against ischaemic stroke: [View these results in Consensus](https://consensus.app/quick/?q=atrial+fibrillation+detection+or+supraventricular+ectopy+after+intracerebral+hemorrhage+compared+with+ischemic+stroke&utm_source=claude_desktop)
- Ectopy by stroke subtype: [View these results in Consensus](https://consensus.app/quick/?q=premature+atrial+contractions+excessive+supraventricular+ectopy+by+stroke+subtype+cryptogenic+ESUS+lacunar+large+artery&utm_source=claude_desktop)
- Timing after stroke: [View these results in Consensus](https://consensus.app/quick/?q=timing+of+atrial+ectopy+and+atrial+fibrillation+after+ischaemic+stroke%3A+early+versus+late+after+stroke+onset%2C+neurogenic+transient&utm_source=claude_desktop)
- Smartwatches after stroke: [View these results in Consensus](https://consensus.app/quick/?q=smartwatch+photoplethysmography+stroke+survivors+signal+quality+wear+adherence+atrial+fibrillation+monitoring&utm_source=claude_desktop)
- Garmin interval accuracy: [View these results in Consensus](https://consensus.app/quick/?q=Garmin+smartwatch+beat-to-beat+interval+accuracy+versus+ECG+premature+beats+arrhythmia+or+stroke+patients&utm_source=claude_desktop)
- Malaysian and regional stroke data: [View these results in Consensus](https://consensus.app/quick/?q=Malaysia+ischaemic+stroke+registry+subtype+proportion+age+atrial+fibrillation+small+vessel+disease&utm_source=claude_desktop)
- Signal quality and paretic arm: [View these results in Consensus](https://consensus.app/quick/?q=wrist+photoplethysmography+signal+quality+affected+by+paretic+arm%2C+older+age%2C+skin+tone%2C+motion%2C+peripheral+perfusion%2C+stroke+patients&utm_source=claude_desktop)
- Atrial disease as a stroke cause: [View these results in Consensus](https://consensus.app/quick/?q=atrial+cardiopathy+left+atrial+disease+as+cause+of+ischaemic+stroke+thromboembolism+without+atrial+fibrillation+mechanism&utm_source=claude_desktop)
- Causes of brain haemorrhage: [View these results in Consensus](https://consensus.app/quick/?q=intracerebral+haemorrhage+causes+hypertensive+arteriopathy+cerebral+amyloid+angiopathy+etiology+classification&utm_source=claude_desktop)
- Temporary triggers: [View these results in Consensus](https://consensus.app/quick/?q=transient+triggers+of+premature+atrial+complexes+and+atrial+fibrillation%3A+cardiac+surgery%2C+hyperthyroidism%2C+acute+infection%2C+secondary+reversible&utm_source=claude_desktop)
- Risk-score validation: [View these results in Consensus](https://consensus.app/quick/?q=clinical+risk+scores+AS5F+HAVOC+C2HEST+CHA2DS2-VASc+Brown+ESUS-AF+predict+atrial+fibrillation+after+ischaemic+stroke+or+TIA+external+validation&utm_source=claude_desktop)
- Risk scores and ectopy: [View these results in Consensus](https://consensus.app/quick/?q=association+between+clinical+risk+score+and+excessive+supraventricular+ectopic+activity+or+premature+atrial+contraction+burden%2C+added+value+over+CHA2DS2-VASc&utm_source=claude_desktop)
- Score-guided selection: [View these results in Consensus](https://consensus.app/quick/?q=risk+score+guided+patient+selection+for+prolonged+cardiac+monitoring+after+stroke+enrichment+trial+inclusion+AS5F+score&utm_source=claude_desktop)
