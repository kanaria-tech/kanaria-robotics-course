# E2 facts (checked 25 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

The newest entries stand at the end. Where two lines differ, the last one counts.
- Hall 1966 "The Hidden Dimension": intimate to 1.5 ft (0.46 m), personal to 4 ft (1.2 m), social to 12 ft (3.7 m), public beyond. (textbook knowledge, not fetched)
- Sorokowska et al. 2017, J. Cross-Cultural Psychology: 8,943 people, 53 sites, 42 countries (Turkey 391 people). Mean preferred distance: stranger 135.1 cm, acquaintance 91.7 cm, close person 31.9 cm. Pencil mark on a 0-220 cm scale with two figures (NOT measured in a room). https://core.ac.uk/download/270293463.pdf . Country table only in the supplement: not used.
- Distances people keep from robots, collected in Lehmann, Rojik, Hoffmann 2020 (arXiv 2009.01818): own study 40 people, NAO at eye level, 48 cm (SD 11); Walters about 57 cm; Takayama & Pantofaru 25-52 cm; Huettenrauch: most 45-120 cm. Factors: gaze, head direction, experience, pets, approach direction. https://ar5iv.labs.arxiv.org/html/2009.01818
- Robinette et al. 2016 (HRI), emergency evacuation: all 26 participants chose the way to which the robot pointed; half had seen it perform badly minutes before (details at the end of this file). https://pure.psu.edu/en/publications/overtrust-of-robots-in-emergency-evacuation-scenarios/
- Dragan, Lee, Srinivasa 2013 legibility vs predictability. Dragan et al. 2015 (HRI): 18 participants, coordination time legible 33 % lower than predictable; total task time difference not significant (p = .27); 12 of 18 preferred legible. `dragan2015`
- Francis et al., Principles and Guidelines for Evaluating Social Robot Navigation Algorithms (ACM THRI 2025, arXiv 2306.16740): safety, comfort, legibility, politeness, social competency, agent understanding, proactivity, responsiveness to context.
- Schoeller et al. 2020 (arXiv 1903.07933): constant velocity model can beat neural networks for short pedestrian prediction.
- SocialNav-SUB (Munje et al., CoRL 2025, arXiv 2509.08757): best vision-language model still below a simple rule-based method and the human consensus. Survey June 2026 arXiv 2606.28760: hybrid architecture (VLM on top, classical planner below).
- Stivers et al. 2009 PNAS, ten languages: mean answer gap 208 ms, most common 0 ms, Japanese 7 ms to Danish 469 ms. PMC2705608
- GPT-Live (OpenAI, launched 8 July 2026, full duplex: listens while it speaks). Measurement by Agora (sells voice infrastructure), 10 July 2026: about 1.1 s until the first audible answer, about 1.4 s until it stops when interrupted; older three-step pipeline about 5 s per turn. https://prod.agora.io/en/blog/openai-didnt-publish-gpt-lives-latency-so-we-measured-it ; https://openai.com/index/continuous-voice-interaction-with-gpt-live
- KnowNo (Ren et al., CoRL 2023, arXiv 2307.01928): language model planner asks for help, conformal prediction gives a statistical guarantee.
- Herlant et al. 2016 (HRI): changing modes took 17.4 % of the time, 6 able-bodied users, MICO arm, 3 modes; automatic switching preferred, but NOT faster. `herlant2016`
- Slade et al. 2022 (Nature 610): ankle exoskeleton, 1 h of ordinary walking to personalise: 9 % faster, 17 % less energy per distance than normal shoes, n = 10. PMC9556303
- Surgical robots cleared by the FDA 2015-2023: 49 systems, level 1: 42 (86 %), level 2: 4 (8 %), level 3: 3 (6 %), levels 4-5: none. PMC11053143 (npj Digital Medicine 2024). Level 3 examples: ARTAS iX (hair), TSolution One (bone), Mona Lisa 2.0 (biopsy).
- SRT-H (Kim et al., Science Robotics July 2025, arXiv 2505.10251): eight gallbladders of pigs, outside the body, 17 steps, 100 %, no human intervention, slower than a surgeon. https://hub.jhu.edu/2025/07/09/robot-performs-first-realistic-surgery-without-human-help
- TUBITAK note on ethics approval: data collected from people by questionnaire, interview, focus group, experiment need approval of a university ethics committee. https://tubitak.gov.tr/sites/default/files/2026-11/etik_kurul_belgesi_bilgi_notu.pdf

# Checked again in the original text, 26 and 27 December 2026
- robinette2016 (paper read): 30 people recruited, 26 of 26 followed the robot, 13 had seen the bad guidance. Follow-ups with 5, 5 and 6 people; in the one with 6, two followed into a dark room, two stayed, two left by the known way. "Most followed" (first edition) is too strong, so the slide uses only 26 of 26.
- stivers2009 (read): yes/no questions in ten languages, mean +208 ms, overall mode 0 ms, means from 7 ms (Japanese) to 469 ms (Danish).
- lewissauro2018 (read): 241 studies, "a SUS score of 68 (an average overall system score)".
- Sheridan and Verplank 1978: could not be opened, so it is not used. Replaced by parasuraman2000 (ten levels).
- agora2026: about 1.1 s to the first sound, n = 30, one device, phone app, July 2026. openai2026gptliveapi, 10 September 2026: 0.798 s turn-taking latency, statement of the maker.
- olsen2003: title "Metrics for evaluating human-robot interactions", PerMIS 2003: confirmed.
- dragan2015 (read): 18 participants, 33% less coordination time, total task time p = .27, 12 of 18 preferred the legible movement.
- herlant2016 (read): 6 able-bodied users, 17.4 ± 0.8% of the time for switching; 13 users in the second study, preferred the assistance (p = .004), time not significantly different.
- lehmann2020: 40 people, Prague, mean 47.7 cm, SD 11.3.
- bhattacharjee2020: ten participants with mobility impairments, no statistically significant difference between the autonomy levels.
- sadigh2016: 10 participants, driving simulator.
- chen2011touch (summary read): 56 people, "cleaning" liked better than "comforting". A warning before the touch gave less favourable answers; the notes of the slide say so.
- koenecke2020: 0.35 and 0.19, five systems, United States.
- munje2025, cai2026: as above, state of December 2026.
- wolfe2019, pittnews2019: Pittsburgh, October 2019. The company first apologised for an error in the map, and withdrew the apology after it had watched the video. The student defended the description. Test paused, resumed later in the same week.
- The parts on exoskeletons and surgery (slade2022, lee2024, kim2025srth) moved to lecture E7: see `work/handover_E7_from_E2.md`.

# Changed after the audit by Codex, 27 December 2026
- dragan2013legible (RSS 2013, DOI 10.15607/RSS.2013.IX.024, record read at Crossref): the optimisation of a legible way. New source for E2.G2.
- un2004nothing (page of the United Nations on the International Day of Disabled Persons 2004): the theme "Nothing about us without us". New source for E2.5.
- dragan2015: the 33% compare the legible with the predictable movement, not with the shortest one. No significant gain for the whole task.
- pittnews2019: the event is told as the student reported it, with the different description by the company.
- vandenberg2011 (paper read): u leads to the nearest point on the border of the velocity obstacle, n is the outward normal there.
- Wheelchair (E2.4): the old values 0.33 and 0.59 were turning rates, not distances. Second simulation with a pillar behind the door, 400 runs per value (`door_and_pillar()` in `E2_numbers.py`).
- Late force (E2.G11): the condition of Colgate and Schenkel is for a sampled wall, not for a slow line. Own calculation for a spring with delay: 4.2 N/m at 0.3 s, 21 N/m at 0.05 s (0.12 kg, 1 N s/m).
- Study (E2.6): p = 0.023 with all 4,096 signs; with exactly six people per order 924 ways, 0.6% to 3.9% depending on who started with which arrow; sign test 0.039; paired t test 0.009.
- Exercise, second correction on 27 December 2026: if every way ends in a collision, the planner keeps the lane and brakes (before: it took the first way of the list); the prediction starts with the present distance; the emergency brake is checked in every step. The points stay nearly the same, the times change by up to 1.3 s. Experiment 5, left, 8 m: with the opposite habit the first person gives 5.2 points, too; without the reader 8.0.
- Exercise, first correction on 27 December 2026: the gap is measured with cart and person at the same moment (before: 32 ms apart), and a person who makes room stops at the wall. Only `ANNOUNCE = 5` changes visibly, 7.6 instead of 8.1 points (gap to the slow walker 1.00 m).

# Changed after the second audit by Codex, 27 December 2026
- robinette2016 (paper read again, sections III to V): the robot stood in the corridor and pointed with both arms to a back doorway. 26 of 26 chose this way. An experimenter stopped each person "when the participant had clearly made their choice", so nobody left the building behind the robot. Behind the doorway lay a storage area, hidden by a curtain. "Participants were not warned that an emergency would occur". A green exit sign pointed to the main entrance; three people noticed it. 4 of the 13 people with the bad guidance called the robot a bad guide. 58% rated the realism of the emergency 1 or 2 of 7. Approved by the ethics board of the university, done under the guidance of its fire marshal.
- vandenberg2011 (paper read again): the velocity obstacle of ORCA is a set of RELATIVE velocities, u starts at v_A - v_B. Section 5.3: if the common part of the half-planes is empty, "choosing a collision-free velocity cannot be guaranteed".
- Late force (E2.G11): 4.2 N/m and 21 N/m belong to a handle that stays connected to a spring, or that something presses into the wall all the time. A handle that nobody presses bounces off a one-sided wall above and below this value (simulated).
- Study (E2.6): in the worked study a coin decides the order for each person. Only for this plan is p = 0.023 exact.
- Conformal prediction (E2.G8): random order (exchangeable) is enough for the average. Beta(18, 2) needs independent examples from one source, scores without ties and a program that was fixed before.
- Tests (E2.G13): eleven times +1 and once -6 give p = 0.006 (sign test) and 0.49 (t test). The sign test does not "find the least" in every case.
- Hearing (E2.G7): 12 dB from 4 m to 1 m, 9 dB from eight microphones, 12 dB from sixteen (simple model). The charts show the sound pressure level, not the loudness.
- Prediction (E2.2): the ways are 8.90 m and 8.70 m; the first step was missing before. Velocity obstacle (E2.G3): the cart now takes the free speed closest to its wish and nothing else; the gap is still 32 cm.
- Exercise, third correction: the planner calculated with "slow from a gap of 1.4 m on" and the cart was slow from 1.65 m on. Now both use 1.4 m, and the first speed of the plan is the speed that is sent (23,308 decisions compared, no difference; before: 784). All twelve runs were measured again in Webots. Changed: POLITE = 10 stops at 17.0 m; when it asks 8.2 points, 34.8 s, smallest gap 59 cm; left with 8 m 7.1 points, 30.3 s, first person 5.3; the function of the README 30.9 s. Without people the cart needs 28.2 s (plain Python).
- Experiment 6: 8.9 points are still possible with the new planner. The best of 317 functions that we tried reached 9.2 (a price for more than 0.5 m/s within 1 m).
