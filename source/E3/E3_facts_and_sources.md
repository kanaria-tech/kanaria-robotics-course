# E3: facts and their sources

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

State of 27 December 2026. Full entries: `lib/references.d/` (id in brackets). The deck and the chapter cite the same ids.

## Read in the original

- **Accident of Tempe, 18 March 2018**: report NTSB/HAR-19/03 [`ntsb2019`]. All times, classes, speeds, causes and changes. 5.6 s before the impact 44.3 mph (71 km/h), 1.2 s before it "emergency", 0.2 s before it a warning sounded and the system started a **plan** for a gentle slowdown. Table 1, note e, leaves open whether this slowdown had begun when the operator took the steering wheel (0.02 s before the impact), so the lecture says only "planned". 39 mph (63 km/h) at the end. With the brake of the car maker switched on: 17 of 20 simulated variants without collision. Own calculation, marked as such: 37 m needed to stop with 0.5 s and 7 m/s², possible until 2.0 s before the impact.
- **Miles**: Kalra and Paddock 2016 [`kalra2016`]: 1.09 deaths per 100 million miles (2013), 275 million miles without a death (12.5 years for 100 cars at 25 mph), 5 billion (50% power) and 11 billion miles (80% power) for "20% better". The update of 2026 [`morgan2026`]: 1.58 **cars in deadly crashes** per 100 million miles (2023), 4.4 and 8.9 billion miles. Its page was read; the 190 million miles are our own calculation with this rate. The PDF could not be downloaded (26 and 27 December 2026, the server refuses programs). The rate 1.58 and the 4.4 and 8.9 billion miles are taken over from lecture A1; the audit of A1 (`work/audits/A1_codex.md`) confirms the billions. Our own check with the Poisson distribution gives about 4 and 9 billion. The two rates count different things.
- **Machinery Regulation (EU) 2023/1230** [`eu2023-1230`], consolidated text of 27 July 2026: Articles 2 (2) (m), 3 (3), 3 (16), 8, 10, 18, 20, 21, 24, 25; Annex I Part A items 5 and 6; recitals 54, 55; Annex III 1.1.2 (b), 1.1.9, 1.2.4.3, 3.2.4. Applies from 20 January 2027.
  - Article 3 (16), all three must be true: the change was not foreseen or planned by the manufacturer; it creates a new hazard or increases a risk; it needs (a) added guards or protective devices whose processing makes a change of the **existing safety control system** necessary, or (b) additional measures for stability or mechanical strength. A new guard alone is not enough for (a).
  - Article 18: who makes the change has the duties of Article 10 for the **machine**, not only for the changed part. In an assembly: only for the affected machine, if the risk assessment shows it. Excepted: a person who is no professional and changes his or her own machine for own use.
  - Annex III 1.2.4.3: the emergency stop is available at all times, the order to stop stays until the device is released, releasing it only permits a new start, and the device is a backup to other measures and not a substitute.
- **AI Act (EU) 2024/1689** as changed by **(EU) 2026/1744** [`eu2024-1689`, `eu2026-1744`], consolidated text of 27 July 2026: Articles 2 (2), 2 (6), 2 (8), 5, 6 with the new (1a), (1b) and (1c), 14, 50, 99, 113, Annexes I and III.
  - Article 6 (1): high risk only if **both** are true: (a) safety component of a product under a law of Annex I, or such a product itself; (b) this product needs a conformity assessment by a third party. (1c): an assessment that is needed only for other risks does not count.
  - Article 2 (2): machinery is in Section B of Annex I now. For high-risk AI under Article 6 (1) that belongs to such a product only Article 6 (1), Article 60a and Articles 102 to 112 apply, and Articles 57 to 59 under a condition. Article 50 is not in the list; another AI system on the same robot is assessed on its own.
  - Article 2 (6): developed **and** put into service only for scientific research and development. Article 2 (8): before the system is placed on the market **or put into service**; tests in real-world conditions are not covered.
  - Dates: 2 February 2025, 2 August 2026, 2 December 2026, 2 December 2027, 2 August 2028.
- **Product liability (EU) 2024/2853** [`eu2024-2853`]: Articles 2 (placed on the market or put into service after 9 December 2026), 4, 7, 10, 11. Article 10: under certain conditions the defect is presumed until the maker proves the opposite, for example if mandatory safety rules were broken that protect against this kind of damage.
- **Cyber Resilience Act (EU) 2024/2847** [`eu2024-2847`]: Articles 13, 14, 69, 71. Article 71 (2): 11 June 2026 (Chapter IV, Articles 35 to 51, bodies that check products), 11 September 2026 (Article 14, reports), 11 December 2027 (the rest). Two kinds of reports: a weak point that is actively exploited, 14 (1), and a severe incident with an impact on the security of the product, 14 (3); 24 hours, 72 hours, final report. Article 69 (3): the duty to report also holds for products placed on the market before 11 December 2027. Article 13 (8): support for at least 5 years, unless the product is used for a shorter time. Regulation (EU) 2026/1744 does not change these dates.
- **GDPR** [`eu2016-679`]: Articles 5, 9, 25. **KVKK, law no. 6698** [`kvkk6698`]: Articles 4 to 7, 10, 12, 18.
- **Makine Emniyeti Yönetmeliği**, Resmî Gazete, 16 October 2026, no. 33402 [`tr2026-machinery`]: Articles 2 (4), 7, 19 (önemli değişiklik), 25, 26, 51 and 52 (the old regulation no. 27158 ends on 20 January 2027), provisional article 1.
- **IFA Report 2/2017e**, edition 2019 [`ifa2019`]: steps of ISO 12100, risk graph (5.4), stop categories and emergency stop (tables 5.1 and 5.2), categories (chapter 6), bands of the performance levels, points against common causes (annex F), validation (chapter 7). It explains the edition of 2015 of ISO 13849-1.
- **DGUV Fachbereich AKTUELL FBHM-072**, 8 January 2026 [`dguv2026_distance`]: the basic formula of ISO 13855, walking 1.6 m/s, hand 2 m/s. **OSHA Technical Manual**, chapter on robots [`osha_robots`]: speed and separation monitoring. **IFA guideline for the conversion table**, version of 11 November 2022 [`ifa2022_cobots`]: how a contact is measured. **HSE, maintenance of work equipment** [`hse_maintenance`]: who may work on a machine, and how. **OSHA 1910.147** [`osha1910_147`]: an emergency stop button is no device that separates a machine from its energy.
- **Zanella and others 2026** [`zanella2026`]: the limits of ISO/TS 15066 stand unchanged in annex M of ISO 10218-2:2025; a short contact lasts less than 0.5 s and has two times the limit of the long one, except for the skull, the forehead and the face. **IFA report no. 0436**, 2022 [`ifa2022`]: about 850 specialists, more than one in four machines, more than half of them with a superior who tolerated it.
- **GSN Community Standard, version 3** [`gsn2021`], **Geirhos and others 2020** [`geirhos2020`].

## Read only in summary, or taken from a checked entry of the reference list

- Layne 2023 [`layne2023`], Parasuraman and Manzey 2010, Elish 2019, Matthias 2004, Tigard 2021, Sparrow and Sparrow 2006, Borenstein and Pearson 2010, Lee and others 2025, Acemoglu and Restrepo 2020, Dauth and others 2021, Graetz and Michaels 2018.
- **The texts of the ISO and IEC standards were not opened** (they cost money). What the lecture says about their contents comes from the free sources above, and each slide names its source. Scope, edition and state come from the public pages of ISO (`work/audits/references_part2.md`): ISO 13482:2014 is valid, the second edition is not published yet; ISO/CD 25785-1 is a draft of a committee for industrial mobile robots with actively controlled stability; the content of ISO/TS 15066 is now in ISO 10218-2:2025.
- ISO 10218-2:2025, table of contents in the public preview of a standards shop, seen on 27 December 2026: annex L (distances) normative, annex M (limits of a contact) informative, annex C (levels of safety functions) normative.

## Dropped, because there was no good source

- Two limit values for the hand (ISO/TS 15066): we found no free source that we could read and that prints them. The lecture shows no value of the annex.
- "If two standards disagree, the C standard goes first": no free source found. The lecture says: look for a C standard first.
- "The protective field changes with the speed" as a statement about ISO 3691-4, and "untrained people, children, no fence" about ISO 13482: replaced by the scope from the public pages of ISO.

- "More than 70 states want a treaty": no source, and not needed in this lecture.
- Class I and class II robots of ISO 10218-1:2025 with their limit values: seen in secondary texts only.
- The risk graph with its letters S, F, P: it belongs to the standard. Own drawing with three sliders instead.
- Law firm and news pages as sources for laws: replaced by the official texts.
- The weakness of the Unitree robots (2025): moved to lecture E6, see `work/handover_E6_from_E3.md`.

## Measured

Webots R2027a, 27 December 2026, with the present exercise: `E3_webots_results.json`. A contact is measured between the rectangle of the cart and the circle of the dummy (radius 0.18 m), at every speed of the cart above zero; the smallest distance is measured in the same way. Ten other sets of random numbers without Webots: `E3_exercise_many_runs.py`, results in `E3_exercise_many_runs.json`. The speeds along the lane (`E3_webots_trips.json`) come from a temporary copy that also writes a log file; its results are the same as those of the exercise.

**Scenarios** (`E3_scenario_test.py`, `E3_scenario_search.py`, own simulation): a contact counts at every speed of the cart above zero. The score of a crossing is the free way at the moment in which the person steps into the lane, minus the way to stop; no crossing with a contact has a score of zero or more. Without protection 81.3% of 2,500 crossings end with a contact, with the braking rule 22.6%, with 0.6 m/s at the doors 3.2%. On the larger map of the search 249 of 14,400 (1.7%). Over 300 repetitions with at most 300 runs each, both methods find a contact in 296; median 44 runs for random tests and 18 for the search.

**Alarm** (`E3_numbers.py`): distance to the nearest training example, for a person at three doors and at three places without a door, measured as in the training and as in the exercise. With 2.95 m as a counterexample: no door there, and still near the training data.
