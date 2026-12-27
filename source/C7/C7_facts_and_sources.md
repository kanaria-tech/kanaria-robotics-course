# C7 facts (checked 26 and 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

**The text itself was opened for this lecture** (the parts that are named):
- `rawlings2022` (public copy of the authors): chapters 1 and 2. The recipe of MPC, LQR as the case without limits, end price and end region, the sufficient condition for a falling cost, offset-free MPC with a disturbance model, soft limits with an exact penalty. Read again on 27 December for the second audit: Lemma 1.10 (as many disturbances as measured values, a rank condition, the target can be reached, the closed loop is stable, the measured values come to rest, no limit is active there; then no lasting error) and Corollary 1.9 (not more disturbances than measured values).
- `kelly2017`: collocation with the trapezoid rule, first guesses, local minima, checking a result by simulation with a finer model, four examples with code.
- `qin2003`: the history (first applications in the process industry in the 1970s; one company's first use in 1973, first described in 1976), more than 4,600 applications, and the table by industry. "About two thirds" is meant for the applications that could be assigned to an industry.
- `li2004`: iterative LQR. `tassa2012`: introduction (the method for planning again and again; with a warm start often one round is enough).
- `stellato2020`: OSQP, the three steps, the one factorisation. The page "The solver" of the OSQP documentation was read on 27 December: an impossible problem is recognised by a certificate, a vector v with A'v = 0 (up to a tolerance) and u'v+ + l'v- < 0; the step rho is changed while it runs.
- `howell2022`: the comparison in one simulator; predictive sampling is "surprisingly" good for its simplicity when each search starts from the old plan.
- `hynninen2026` (preprint of April 2026): emergency stops of an arm with an open cylinder of water (inside 80 mm wide). Calculated with a model of the water: 5.0 to 6.2 degrees. The same kind of stop calculated without the water: 8.3 to 27.4 degrees. The gentle stop took up to about 40% longer at one stopping point.
- `abramson1966`: table of the pendulum that behaves like a liquid in an upright cylinder. Our bowl (20 cm wide, 6 cm deep) is treated as a cylinder: 1.92 swings per second.
- `blackmore2016`: rockets calculate their landing on board. Read in a public copy, because the page of the publisher asks for a robot check.
- `atlas_mpc`: page of the company, the controller of Atlas is an MPC.

**Only the abstract or the page of the publisher was read**, and only what it says is used: `mayne2000`, `tassa2014` (cutting the inputs or giving them a price is in general not efficient). Of `diehl2005` the abstract and the introduction.

**Not opened again for this lecture**, taken from the shared database where other lectures checked them: `bellman1957`, `kalman1960control`, `bobrow1985`, `posa2014`, `suh2022`, `williams2017`, `dicarlo2018`, `kaufmann2023`, `nav2_mppi`.

Pages that did not let programs in (academia.edu, dspace.mit.edu, nationalacademies.org) were not worked around. Not tested: OSQP, MuJoCo MPC and the MPPI controller of Nav2 themselves, and any real robot.

# Own calculations and simulations
- The café, the robot, the trolley, the soup and all prices are invented. Assumptions: grip 0.6 on the dry floor and 0.05 on the wet and oily place, soup runs over at 15 degrees, damping of the soup 0.05, motors 2 m/s² and 8 rad/s², trolley at most 1.1 m/s.
- "Own runs in Webots": 100 bowls for each case with a trolley, each with another start of the trolley and other stops (which bowls these are: README.md, "100 bowls and ten bowls"). Each bowl is counted once: touched, too late, served but spilled, or full. Without a trolley the runs are nearly the same, so there are fewer of them. We print the number of full bowls, the mean time of the served bowls, and in some places the shortest and the longest time.
- "Own calculation without Webots": the same planner with a body of 20 lines. Used for pictures, late plans, the price at the end, the assumed grip, one round per plan.
- With 100 bowls, a share of 90 has a standard error of 3 bowls. Differences of less than about 8 bowls are not interpreted (C7.G11 says this).
- Times for one plan depend on the computer and its other work. Measured on a laptop with plain Python: 10 ms for the plan of 2.5 s with three first guesses when each plan is made five times and the shortest time counts, 16 ms in Webots, longest 29 ms as delivered (36 ms in all runs of C7.4).
- The best movement over 4 m with a limit for the push (C7.G1): the push is at the limit, then falls in a straight line, then is at the limit again. Limit 0.8: 5.01 s, 6.547 points, multiplier 0.25; 0.6: 5.42 s, 6.69, 1.4; 0.5: 5.81 s, 6.88, 2.6; 0.4: 6.41 s, 7.24, 4.9 (`limit` in C7_numbers_deeper.py).
- The curve in C7.1 comes from changing one price only. It is no proven Pareto front: price 4 at the end and a look ahead of 1.5 s give 8.6 s with 10.5 degrees, below the curve.
- The planner looks for touching only at each tenth of a second. Between two places an overlap of about 1 cm is possible.
- The quadratic program of C7.G3 was solved with our own 40 lines and compared with a second method.
- MPPI in C7.G7 was tuned: 18 settings, the best is shown. CEM was tuned less, and the text says so.

# Results that went against our expectation, and stay in the lecture
- A robot that plans again ten times per second is not saved on a slippery floor when it assumes the wrong grip: 42 of 100 bowls. Each plan looks perfect.
- The simple method (one movement, calculated once, and a stop before the crossing) lost no bowl: 100 of 100 in both situations with the trolley. The planner is 4 to 7 seconds quicker and loses 5 of 100 when the colleague stops now and then. With a plan of 4 seconds it loses none.
- The first version of the simple method spilled 6 of 100, because it changed too quickly from braking to speeding up. We improved it before we compared.
- A robot that plans again every tenth of a second sees a miss of only a few millimetres, even on the slippery floor.
- The soup does not run over when the colleague stops, but when he goes on again. We recorded the five bowls that ran over with a plan every 0.1 s: each time the trolley stood still, the robot was on its way through the gap, and had to brake with up to 2 m/s² when the trolley moved again.
- A plan of 0.5 s does not keep the robot at home. It drives off slowly (0.25 m/s after two seconds instead of 1.2), takes the bend at the end of the counter 1.3 m wider than the delivered robot and stays beside a table. With 1 s it drives past the guest twice. In the first version of the program a plan of 1 s arrived after 27 s, but on its way it drove through the table of the guest, which was missing in the map.
- One round of improvement per plan shows no clear difference to eight rounds (94, 92 and 90 of 100: within the luck of 100 trips). This robot has no other first guesses and no check for touching.
- The watchman helps little on the same slippery trip: 41 instead of 30 of 100. Only when the robot keeps the lower grip for the next bowls, 76 arrive (one series of 100 bowls, so the bowls are not independent).
- Plain slopes with a well chosen step need only 6 (start) or 11 rounds (bend) and less computing than iterative LQR, if the slopes come from a backward run. Our test program gets them by nudging: 101 simulated movements for each round. With a step that is less than twice as large the points explode, with a careful one it takes 42 to 393 rounds (`only_slopes` in C7_numbers_deeper.py). The first version of the lecture said "3 rounds, not 300"; this was wrong and is gone.
- For the quadratic program a warm start saves almost nothing (198 instead of 210 rounds), for the curved problem of the robot it saves nearly everything (0.15 instead of 3.8 rounds).
- Being too careful also costs bowls: with an assumed grip of 0.03 only 88 of 100 arrive, because the robot stays longer in the crossing.

# Left to other lectures
Smoothing a finished path: C5.5. Following a path, MPPI for this: B1.7. PD, input shaping, minimum jerk: A2.5, A2.10, A2.G14. Stability, gains from a price list, delay: A6. Feet, forces and contacts of a whole body: B4. States with names: C6.2. Guesses about people: C6.4. Uncertainty about the own place: C8.1. Learned controllers and learned models: D2, D3.8. Protection of people: E2, E3.
