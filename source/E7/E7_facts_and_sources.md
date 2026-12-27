# E7 facts (checked in December 2026, last look 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

"Abstract" means: we read the abstract at PubMed or in OpenAlex. "Paper" means: we opened an open access copy and read the parts that we use.

## The body and the signal
- Between the electrical signal and the force of the elbow muscles about 50 ms: 49.5 to 55.5 ms, 14 people (`cavanagh1979`, abstract). In an experiment on the laboratory bench; at other joints and speeds other values.
- The muscle signal depends on place, skin, fat, angle, tiredness, and it is no straight line to the force (`deluca1997`, abstract). Border of 20 Hz against slow movements of cable and skin (`deluca2010`, abstract).
- Five people with nerves led to other muscles: 96.3% of the elbow and wrist movements and 86.9% of the hand grips were finished within five seconds; five people without amputation 100% and 96.7% (`kuiken2009`, abstract). Virtual arm in the laboratory. This is not the share of correct decisions of the program: during the five seconds the person can correct.
- Leg prosthesis with muscle signals and sensors, one person (`hargrove2013`, abstract).
- Best delay of the control of a hand 100 to 125 ms, 20 people without amputation (`farrell2007`, abstract). Best window 150 to 250 ms, 13 people (`smith2011`, abstract).
- Tiredness of muscles, form of the model: `freylaw2012` (paper). People save effort as long as the error stays small: `emken2007` (abstract).

## Walking
- Shoe with compressed air, eight people: 3.25 W/kg without device, 3.72 switched off, 3.08 with the best moment (push from 43% of the stride): 17% and 6% less (`malcolm2013`, paper). The unit is power for each kilogram (joules per second). The paper takes the average of the savings of each person; the averages alone give 17.2% and 5.2%.
- Spring and clutch without a motor: 7.2% less (`collins2015`, abstract). Search for each person: 24.2% less than the same device without torque, eleven people (`zhang2017exo`, abstract).
- Motors at both ankles and a battery at the waist, outside, ten people: 9% faster and 17% less energy for each metre than in normal shoes. One author has a patent (`slade2022`, paper).
- Practice: 10% at the first try, 31% after training with a general setting, 39% with a personal setting, each compared with zero torque; about 109 minutes until people are used to it; about half of the gain from training and a quarter from the personal setting (`poggensee2021`, abstract).
- Extra weight costs least at the waist and most at the foot, five men (`browning2007`, abstract).
- Soft suit after a stroke: 11% more push of the weak leg, 10% less energy, at once, in the laboratory (`awad2017`, abstract).
- Exoskeletons for work: 40 papers, 26 devices, 10 to 40% less activity of the back muscles with passive ones; questions about comfort and other muscles stay open (`delooze2016`, abstract).

## Training
- People with an incomplete injury of the spinal cord used less energy when a robot moved the legs than with therapists, 12 people; the difference became small when they were asked to work as hard as possible (`israel2006`, abstract).
- Forgetting in the controller keeps the person working (`wolbrecht2008`, abstract). Review of ideas for training robots: the evidence for the best one is limited (`marchal2009`, paper).
- RATULS: 770 people, United Kingdom, 669 of them examined after three months; goal reached by 103 of 232 with robot (44%), 118 of 234 with the same time of therapy (50%), 85 of 203 with usual care (42%). Robot against usual care: odds ratio 1.17, 98.3% interval 0.70 to 1.96, so a benefit was not shown. Serious events 15, 13 and 8%, none attributed to the training. Public money (`rodgers2019`, paper).
- Arm after a stroke: 45 trials with 1,619 people in the review; small gain in arm function from 41 of them with 1,452 people (`mehrholz2018`, abstract).
- Walking after a stroke: 101 studies, 4,224 people; together with physiotherapy the odds of walking without help are higher (1.65, 95% interval 1.21 to 2.25), nine people to treat for one more (51 studies, 2,148 people); speed +0.05 m/s (0.02 to 0.08; 73 studies, 3,043 people); at the later check the interval contains 1 (1.64, 0.77 to 3.48, low certainty). The authors write that the training probably does not increase the mean walking speed (`mehrholz2025`, abstract and summary).
- In the first 60 days after a stroke a gain of 0.16 m/s went together with one step less on a scale of disability (`tilson2010`, abstract). It is no border of what a person notices. For older people 0.05 small and 0.10 clear (`perera2006`, abstract), only in the notes.
- 63 people after a stroke: training with therapists gave a larger gain in walking speed than training with the robot (`hidler2009`, abstract).
- 161 veterans, 15 centres, exoskeleton at home for four months, paid by the US Department of Veterans Affairs: no clear difference in two questionnaires; 1.53 miles per month; two broken bones in the foot connected with the device; the companion was often missing (`spungen2024`, paper).

## Surgery
- FDA page "Computer-Assisted Surgical Systems": such a device "is not actually a robot because it cannot perform surgery without direct human control" (`fda2026ras`, page of 2 November 2026). The sentence about 30 days of follow-up on this page is about clearances for certain operations that are often done in people with cancer; no such device is authorised specifically for preventing or treating cancer.
- Seven motions at the tip and the cable-driven wrist: `guthart2000` (abstract). Fixed point by mechanism: `taylor1995`, `aksungur2015`; in the kinematics: `funda1996`, `aghakhani2013` (abstracts).
- Tremor of the hand and its cancelling: 67% less in the band of the tremor, error 30% smaller, on recorded movements (`riviere1998`, abstract). Steady hand: `taylor1999` (abstract).
- Force feedback: 56 studies, Hedges' g 0.83 average force, 0.69 largest force, 0.83 time, 1.50 accuracy, 0.80 success (mostly: right tissue found by touch). For the force: 0.98 for inexperienced people, 0.84 for novices, 0.15 for experts (-0.18 to 0.47); accuracy of experts 2.78, but from two groups only. Few data about experts, so no statement that they gain nothing (`bergholz2023`, paper).
- New York to Strasbourg 2001: mean delay 155 ms, 14,000 km there and back (`marescaux2002`, abstract). 16 medical students at a simulator: little effect up to 200 ms, very difficult from 800 ms (`xu2014`, abstract).
- 72 people, five hospitals in China, 1,000 to 2,800 km, 20.1 to 47.5 ms on the way through the network and back, success not worse than nearby with a border of 10 points that was fixed before (`wang2026tele`, paper). Success means here: the planned steps done, no obvious injury of large vessels or organs beside it, no change to another method, no delay because the system failed. Difference 0.02, Bayesian 95% credible interval -0.03 to 0.15 (minus is bad for the distance). It is no statement about every result for the patient. The three delays in this section were not measured in the same way.
- 49 surgical robots cleared in the USA 2015 to 2023, by level: 42, 4, 3, 0, 0 (`lee2024`, paper). Its level 1 is level 0 in the older list of Yang and others (2017), which lecture E5 uses.
- Learned program, eight gallbladders of pigs outside the body, 17 steps, 8 of 8 (`kim2025srth`, paper, version on arXiv). The limit "31% failures are still possible" is our calculation: 1 - 0.05^(1/8).
- ROLARR: 471 people, 40 surgeons, change to a large cut 8.1% with and 12.2% without the robot, difference 4.1 points (-1.4 to 9.6), P = 0.16 (`jayne2017`, abstract and the statement on interests).

## People, use, rules
- 227 adults, 29.3% of the devices given up, four factors (`phillips1993`, abstract). Arm prostheses given up: adults 26% (body-powered) and 23% (electric), children 45% and 35% (`biddiss2007`, abstract).
- Austria: 68 people asked, 25 answered, 14 of them used a prosthesis, so 44% did not. Comfort 60.87% and weight 52.17% of 23 answers (`salminger2022`, abstract). Too small for a statement about old and new technology. Wishes of users: `cordella2016` (paper).
- More than 2.5 billion people need at least one assistive product; access from 3% to 90% in 35 countries (`who2022assistive`, `who2022assistnews`).
- European Union: Regulation 2017/745, consolidated text of 9 November 2026 (`eu2017mdr`). Exceptions of class I: Article 52(7) (sterile, measuring, surgical instruments that are used again: a notified body for this part). Clinical data: Article 61; tests without people alone only with a justification, 61(10), and not against 61(4) (implants, class III). The Commission proposed a revision on 16 December 2025 (COM(2025) 1023, procedure 2025/0404). The text of 9 November 2026 does not contain it; how far the procedure is, we could not read at an official place on 27 December 2026. EN ISO 14971 is on the list of the Commission (`eu2022harmonised`).
- USA: classes I to III (`fda2026classes`, page of 26 August 2026). Exoskeleton with a motor for weak or paralysed legs, on prescription: 21 CFR 890.3480, class II with special controls (`cfr890exo`).
- Türkiye: Tıbbi Cihaz Yönetmeliği, 2 June 2021, no. 31499, last changed 17 August 2024 (`tr2021device`).
- Standards IEC 80601-2-77 and 80601-2-78: only the public descriptions in the IEC shop (`iec80601-2-77`, `iec80601-2-78`).
- Helsinki, version of October 2024 (`wma2024helsinki`).
- Websites that refuse programs were not used (eCFR, Federal Register, iso.org). We read govinfo.gov, the IEC shop and the Publications Office of the EU in their place.

## Own numbers
- "Effort": for each lift, with the way back and the pause after it, the average size (without the sign) of the muscle torque at the elbow; then the average of the twelve lifts (`tools.py`, `Sums`). The pause before the first lift does not count. It is no work in the sense of physics and no energy of the body.
- "Own part of the lifting work": positive work of the muscles on the way up and at the top, divided by the positive work of muscles and motor in the same time.
- A box counts if the elbow is between 103° and 127° when the hand opens (`people.py`, `NEAR` = 12°). A box is picked up only if the hand is less than 12° away from the table.
- The two arms of a model person are exactly equal. Before the second correction they were not, and one of 60 people seemed to need more effort with the sleeve; the reason was the difference between the arms.
- "Largest cuff force from the motor": torque of the motor divided by 0.20 m. Weight of the sleeve, a tight belt and rubbing are not in it.
- The true average for the picture of the intervals is the average of 12,000 other model people (`E7_numbers.py reference`). Numbers of people for an interval: exact, with the t distribution (`E7_deeper_numbers.py evidence`).
- When the motor gives 2 Nm, and when the elbow turns with 10° per second (132 ms): `E7_numbers.py onset`. Rules of experiment 9: in Webots `E7_webots_experiments.py "twelve own"`, in the calculation `E7_numbers.py own_rule`. 14 mixtures of the two signals were tried by hand in the calculation; none was at least as good as "movement" in all five groups.
- 1.5% of 2,400 people need more effort with the sleeve than without (one setting for all, share 0.5); average -31.3%. 186 of 200 intervals contain -31.1%, the average of the 12,000 others.
- Admittance (E7.G4): border for a pure spring B/tau + B^2/M = 600 N/m; for the hand of E7.G3 (M + m + B tau)(B + b)/(M tau) = 1,400 N/m (`numpy.roots`, checked on both sides of the border).
- All other numbers are our own runs of the exercise in Webots R2027a (mean of five runs) or our own calculations. The person is a model. Its numbers are plausible values, not measurements.
- Signals of muscles, the landscape of the energy in E7.G7 and the studies in E7.G9 are invented and marked as invented.

# What was left out, and why
- Limits for force, pressure or speed on the skin: they depend on place, time and person, and a slide would be used as a rule. E3 has the way to the standards.
- Electrical stimulation of muscles, signals from the brain, implants: a lecture of their own, and closer to medicine than to robotics.
- Models of blood flow or healing: we would have to invent them.
- Prices of real products: they change, and we found no neutral source.
- Names of companies and products: not needed for the ideas.
- Virtual walls (E2.G11), shared control of a wheelchair (E2.4), four steps before touching (E2.5), passivity and wave variables (B2.G15, B2.G20), orders of a test (E2.G12): only linked.
