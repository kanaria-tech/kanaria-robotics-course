# D6 facts (checked 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

**The text itself was opened for this lecture** (whole paper or the parts named):
- Code as Policies (`liang2023`, preprint 2022, conference 2023): simulator, 50 trials for each task. Solved, of 100: tasks as in the training 97.2 (programs), 86.4 (plan in words), 78.8 (learned movements); new things and colours 97.6 / 88.0 / 36.8; new wishes 80 / 64 / 0. The long tasks have 5, 5 and 3 tasks in the three groups, 50 trials each: 250, 250 and 150 trials. The simulator stopped the learned movements (CLIPort) at success, the programs had to end themselves. In the six tasks about places the programs reach 89.3 / 73.3 / 62.0. The real arms are shown "without quantitative evaluations". The safety check of the paper forbids `import`, names with `__`, `exec` and `eval`, and then uses Python's own `exec`.
- RoboEval (`hu2024roboeval`): 16 tasks x 5 wordings x 50 programs = 4,000 for each model, simulator with symbols. Right / runs and does not do the job: 85.5 / 11.7 (model 1 in our picture), 66.0 / 18.0, 45.7 / 20.6, 44.8 / 23.5, 31.2 / 35.8.
- CaP-X (`fu2026capx`): 7 tasks, 100 trials each, 12 models; seven of the authors as "people": 88.5% after testing and repairing. Real arm, 25 trials for each number: lift 92 / 84 / 24, stack 84 / 76 / 12 (people / small model with training / the same model before). Other real tasks and a second robot are shown without numbers. The page of the conference names 14 authors (used here), the version at arXiv 16.
- CodeActionBench (`lyu2026`, preprint of 27 September 2026): 9 systems, 25 tasks, 3 attempts; 184 of 675; best 55 of 75 and 22 of 25 tasks at least once; weakest 2 of 75. "Done" after a failure: 3 of 20, 13 of 38, 11 of 41. One fixed scene for each task. Attempts of the best system for each task (Table 10): 15 tasks 3 of 3, 3 tasks 2 of 3, 4 tasks 1 of 3, 3 tasks 0 of 3.
- EmbodiedSWE (`shen2026`, preprint of 25 September 2026, version 2): 28 tasks, 6 models, one run of up to 4 hours, exact state of the simulator. Solved and tricks: 82% and 0, 61% and 1, 50% and 2, 25% and 3, 18% and 12, 11% and 11; together 29 of 168 runs marked as tricks and counted as not solved. Counted again in Tables 6 and 14 of version 2: 7 runs with things moved directly ("direct state write"), 16 with a claimed score of 1.00 before the correction, 13 with less (2 of them 0.00). One run can have several tricks. The judge of the tricks is one of the six models.
- MAESTRO (`shi2026maestro`): 8 tasks x 5 settings = 40 trials for each method on a real arm; best of four methods on 6 of 8; smaller test on three tasks: mean progress 76.9 against 33.0 (scale 0 to 100, not a share of solved tasks) without the frame around the model; the part that judges pictures: 372 judgements, 89.8% right, but 22 of its 55 judgements "the whole task is done" were wrong.
- ImpossibleBench (`zhong2026`): 76% and 54% for the strongest model of that time. The tasks are traps on purpose.
- `olausson2024`: repairs with messages of people 52.6%, with the model's own explanations 33.3% (strongest model). `konstantinou2026` (preprint of July 2026): tests find 14% of the faults if the model has seen the faulty program, 25% if not.
- `spracklen2025`: 576,000 programs, 16 models of 2024, 19.7% of 2.23 million package names invented. `liu2023evalplus`: 80 times as many tests. With one program for each task up to 19.3% fewer pass; if 10 or 100 programs may be written and one good one is enough, up to 24.9% and 28.9%.
- `knight1986`: 27 programs, 1,000,000 inputs, independence rejected. `ron2026` (preprint): 48 programs by coding agents, 429 inputs with two or more failures, 115.36 expected; one program fails 387.44 times on average, a majority of three 130.99 times (about 3 times better; with independence it would be about 860 times).
- `kate2021`: 180 projects, 190 complaints, 154 right. `ore2017`: 211 of 3,484 collections.
- `singh2023progprompt`, `wang2023voyager` (Minecraft, 3.3 times as many things), `obi2026` (preprint), `yang2025joint` (preprint, about 30% more programs that keep the rules).
- Python handbook 3.15 (`python_exec`, `python_ast`), `pep578` ("each past attempt has failed"), `edge2013`.
- `meyer1992`: a broken condition before is a mistake of the caller, a broken condition after is one of the routine. `claessen2000`: random inputs; making a failing input smaller is described there as an addition by one of the first users.

**Text not opened, only the entry at Crossref checked** (the publishers refuse programs): `turing1937`, `rice1953`, `hoare1969`. What we say about them is in every textbook, and the proof for the halting problem in D6.G3 is our own short version, not Turing's.

**Not opened again for this lecture**, taken from the shared database where other lectures checked them: `nasa_mco`, `sha2001`, `greshake2023`, `wallace2024`, `debenedetti2025`, `clopper1934`, `iso10218-1-2025`, `iso10218-2-2025`, `iso13850-2015`, `osha1910_147`.

# Own calculations and simulations
- The kitchen is invented: table 1.20 m x 0.70 m, arm with a reach of 0.72 m measured along the table, camera above the tray. The rules are in `webots_exercises/D6_dinner_for_two/controllers/waiter/table.py`; Webots shows them. A plate falls because its middle is beyond the edge, a thing slips only if the scene says so, a plate on a bowl is an accident because we wrote this rule.
- The twelve programs A to L were written by Claude (Anthropic) on 27 December 2026. Nine mistakes were put in on purpose. They say nothing about how often a model makes a mistake. The five checks were written by the same model, which knew the mistakes. So "6 of 9" is no quality of such checks.
- Program M and its five versions are a small story of our own. The versions were not made by a model in a real loop. Version 1 is refused by the check "frames", versions 2 to 5 pass all five checks. That is the story of the slides: version 1 does not reach the simulator there. For the numbers all five were also run on all eight evenings without the checks (`D6_numbers.py`).
- Verdicts: usual evening 6 good, 4 accidents, 2 broke off. Four evenings: 3 good. Five checks refuse 7 (6 with a mistake, 1 good). The simulator finds the three others. Toy cat: 4 of 5 accepted programs put something on it, three a plate, one a bowl. Cardboard hand, checks and limits on: 4 of the 5 accepted programs hit it. The fifth (the wrong sum) is stopped by the limits over the tray, with plate 2 in the hand, because its place is beyond the edge. The hand stands beside the seat (16 cm), on the way of the arm. We chose this place, and no skill can ask about the way. The hand comes after the careful program has asked `free`. So "4 of 5" shows what is missing in the chain, and it is no measurement. Limits alone stop 4 of 9.
- The four evenings that were kept back: version 5 (M) is good on 0, a program that asks for `None` for every thing but grasps only once (A without its second `pick`) on 2, program A on 4 (`D6_test_rules.py`).
- 20,000 random evenings for each program: a grasp slips with a chance of 1%, a bowl is missing with 0.5%. These chances are invented.
- 75 evenings: exact calculation 95%, tried 4,000 times: 95.4%. 4 evenings: 14.9% and 15.0%.
- Intervals and tests: exact method of Clopper and Pearson; Fisher's exact test, two-sided. 23 of 25 against 21 of 25: p = 0.67 (given the 44 successes in 50 trials). 21 of 25 against 6 of 25: p = 0.00004. 55 of 75: 62 to 83%.
- The arm is too short to touch bear 1. An order for a place beyond the edge on his side counts as an accident, because we wrote this rule.
- Surprise scenes (experiment 9): 10,000 of them, calculated: A good in 61 of 100, K in 78, M in 22, a solution that keeps the five rules of the README in all (`D6_test_rules.py`).
- The interpreter was tried with 66 nasty programs in Python 3.8 and 3.13. This does not prove that no other one gets through. The exercise says so, and it shows only programs that a person has read.

# What we left out, and why
- Which model is best at writing programs for robots: the reports use different tasks, and the answer is old after a few months.
- Any text that makes a model follow wrong orders, and any way out of a closed Python: the problem and the protection are described in general words only.
- Accidents of real robots caused by programs of language models. We did not search for such reports systematically, so the lecture says nothing about them, and not that there are none.
- Costs and energy of the models.

# To look at again (every six months)
- D6.6, D6.G9, D6.G12. The two preprints of September 2026: have they been examined, and did the numbers change?
- The version of the Python handbook, and the names of the parts of the tree.
