# C9 facts (checked 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

Everything about companies, laws and accidents changes quickly. Check the dates before each course. We read the pages below ourselves on 27 December 2026, unless something else is said.

## Levels and people
- Levels 0 to 5: SAE J3016. The edition of 2026 (`saej3016-2026`) could not be read in full, our summary follows reports about it and the edition of 2021 (`saej3016-2021`). Own words, own picture, no copy of the table. Same note as in A1.G2.
- Watching is hard: `bainbridge1983`, `parasuraman2010`.
- Take-over in a simulator, 26 drivers, 70 miles per hour, no hurry (`eriksson2017`). Watching the road: 1.97 to 25.75 s. Reading: 3.17 to 20.99 s. Both together: 1.97 to 25.75 s. The summary of the paper prints 1.9 and 25.7. The numbers with two decimals were read in the full text by the second auditor of this lecture (ResearchGate, 312922628). Our own program was refused there, at the university, at SAGE and at PubMed, so we have not seen them ourselves. The ways at 60 km/h (33 and 429 m) are our calculation.
- UN Regulation No 157: at least 10 s from the request to the emergency stop, gaps of 1.0 to 1.6 s, first up to 60 km/h (`unr157`, text in the Official Journal of the EU).
- Helpers far away: about 70 on duty for about 3,000 cars, median delay in one direction 150 ms (USA) and 250 ms (abroad): statement of Waymo, 17 February 2026 (`waymoremote2026`).
- Reaction of drivers depends on the urgency: `markkula2016`.

## Rules and laws
- Türkiye, traffic regulation, article 107: half of the speed number in metres, or two seconds (`ktyonetmelik`). Highway Code, rule 126: two seconds, at least double on wet roads, up to ten times on ice; stop well within the distance that you can see to be clear (`highwaycode2026`).
- Regulation (EU) 2022/1426 (`eu2022-1426`), Annex III, Part 1, point 1.3.2, joining a road with priority: the others "should not have to" slow down, and the time to collision must never fall below (v_e + v_a) / (2 × 3 m/s²) + 1.5 s. v_e is the speed of the car without a driver, v_a that of the car with priority. The sentence about dense traffic belongs to point 1.3.3 (turning across a lane and crossing), not to joining. Article 2, point 32: the time to collision is the time until two vehicles would touch if their speeds did not change, along their paths. Free distance divided by closing speed holds only when one drives behind the other. We read the text of 2022 at the Publications Office of the EU; the formulas there are pictures, their form agrees with the reading of the second auditor. We did not check whether Regulation (EU) 2026/481 changed this point. The same regulation also has the minimal risk condition and three uses. The limit for small series, 1,500 vehicles per type and year, exists since 2022. Regulation (EU) 2026/481 of March 2026 (`eu2026-481`) took it away for parking only.
- United Nations: first global rules, 24 June 2026, only read at UN News (`unnews2026`), because the page of UNECE refused our program. The article names a competent human driver as the measure, a safety management, tests and reports. It does not mention a "safety case"; we do not say so either.
- United Kingdom: Automated Vehicles Act 2024, sections 1, 12, 47 (`ukavact2024`), with the exceptions in section 48; the protection of the person in the seat is not in force yet. Statement of June 2026 about the draft of the safety principles (`uksafety2026`).
- California: rules of April 2026, press page of the DMV (`cadmv2026`): answer to first responders within 30 seconds, notices of violations to the manufacturer.
- Türkiye: regulation on the type approval of fully automated vehicles, Official Gazette of 1 December 2024, no. 32739, read on a law portal (`tamotonom2024`).
- Recalls: 26E086 and 26E087 (letters of 23 November 2026, `nhtsa26e086`, `nhtsa26e087`), 23E-086 of 7 November 2023, 950 systems (`nhtsa23e086`). Only what the letters say about the software. No description of accidents, no names of persons.

## Numbers of accidents
- USA 2025: 36,640 deaths, 1.10 per 100 million miles, first estimate (`kilcarr2026`). Türkiye 2025: 6,035 deaths, 403,937 injured, TÜİK, read at Anadolu Agency (`aa2026traffic`). We give no number per kilometre for Türkiye: the table with the kilometres could not be opened.
- Waymo, safety page (`waymosafety2026`): 339.1 million miles without a person at the wheel until September 2026; per million miles and for people in the same cities: injury 0.63 and 4.00 (−84%), airbag 0.29 and 1.77 (−83%), serious injury or worse 0.01 and 0.23 (−95%). Ordinary streets only. Deaths are not compared separately. A statement of the company.
- `kusano2025`: 56.7 million miles; injury −79% (71 to 85), airbag −81% (69 to 90), serious injury −85% (39 to 99), 2 events against about 13.3. All authors work for the company.
- `teoh2026` (IIHS, paid by insurers): 2021 to 2024, 736 reports of several companies, 22% bad enough for the police (about 160; 89 of them with a car of Waymo, of these 64 without a person at the wheel). The comparison is for Waymo only, about 50 million miles; −68%, injury −81%; Phoenix −76, Los Angeles −71, San Francisco −35, Austin +4 (very few cases).
- `swissre2026`: 220.7 million miles, 45 claims for things (−93.7%), 12 for injuries (−95.2%). Report of an insurer with a research cooperation with the company, not reviewed.
- `kalra2016`: 275 million miles, 12.5 years with 100 cars. `morgan2026` (RAND RR-1478-2, August C. Morgan, 22 December 2026, own funds of RAND): the PDF was read. 1.58 passenger vehicles in deadly crashes per 100 million miles in 2023 (45,527 vehicles, 2,879,076 million miles). 190 million miles without such a crash (95%, first figure). 20% better: 8.9 billion miles with a chance of 80%, 4.4 billion with a chance of 50% (5%). 50% better: 1.2 billion with 80%. Our own exact test gives 8.907 and 1.231 billion as the first numbers with a chance of 80%. The rate counts VEHICLES in deadly crashes, not dead people and not crashes, so do not compare it with the 275 million of 2016. RAND says itself that the report of 2016 used rates per crash and corrects this.

## Technology
- Grip of tyres: `wong2008` (dry 0.8 to 0.9, wet 0.5 to 0.7, ice about 0.1). Car model: `rajamani2012`. The car in C9.G1 is an example of our own, not a product.
- Place in the lane: `reid2019` (0.29 m, and 0.10 m for 95%, local streets of the USA). Radar: `patole2017`.
- Following and lane change: `treiber2000`, `kesting2007`. Columns: `seiler2004`, `ploeg2014`. Road coordinates: `werling2010`. Distance rule: `shalev2017` (authors work for a maker), `ieee2846`.
- Learning: `pomerleau1988`, `bojarski2016`, `codevilla2019`, `li2024ego`, `dauner2023` (Table 2, Val14), `chen2024e2e`, `hu2023uniad`. Predictions: `ettinger2021`, `sadigh2016`.
- Rare cases: `feng2023`, `corso2021`. ISO 26262 and ISO 21448: only names and one line each; the pages of ISO refused our program.

## Own calculations and simulations
- `C9_numbers.py` (ways, speeds, car model, lane, column of cars, gaps, Poisson), `C9_rides.py` (10,000 rides for each rule with the program of the exercise), `C9_learner.py` (two students, 8 trainings, 800 rides each), `C9_rare.py` (rare cases with weights).
- The running example: our car reacts after 0.5 s and brakes with 7 m/s² on a dry road (5 wet, 1 on ice); a surprised person needs 1.5 s; lane 3.5 m, car 2.1 m wide with mirrors.
- Invented and named as invented: the ride of Elif, the lamp (90%, 5%, 20%), the thousand strange things, the 400 futures, the calibration table, the politeness example, the list of stops.

# What was left out, and why
- The accident of Tempe (2018): E3.2. The two recalls in detail: C6.4. How sensors work: A3.2. Pure pursuit, Stanley, speed in bends: B1.7. Copies that leave the road after a push: D2.3.
- Best motion under limits (MPC): C7. Planning with a belief: C8. Platoons with radio: E1. Guilt of a person who could not help: E3.3.
- "94% of accidents are human error": the source says something else, and the number is often misused.
- German law and the bill H.R. 7390: we could not open the official pages.
- How often cars ask for help from far away: not published by the companies.
- Deaths per kilometre for Türkiye, see above.
- Names and sensors of products: they change every year.
