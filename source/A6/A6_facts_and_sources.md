# A6 facts (checked 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

- Landing of the Enterprise, 26 October 1977, Edwards, California: fifth and last free flight, first landing on concrete, crew Fred Haise and Gordon Fullerton (`merlin2006`, `nasa_enterprise`). Flaps at the rear edge of the wing (elevons) at their speed limit of 26 degrees per second, delay as an important factor (`smith1981`). The computer gave the nose (pitch) priority, so commands against the roll had to wait; the pilot released the controller for a moment (`merlin2006`, sections on the flight and "Analyzing the Problem"; `smith1981`, introduction). Second touchdown six seconds after the first, later flights with lags of 200 ms, filter that weakens large and quick inputs, more training in simulators (`merlin2006`, `smith1981`). We do not say that the filter adds no delay: the reports do not say it for all frequencies. All three read as files of the NASA report server.
- Stick balancing on a fingertip, seated experts: delay about 0.23 s, shortest stick 0.32 m for 240 s (`milton2016`, read through the open access copy in Europe PMC). Limit for P and D with delay, l > 3/4 g tau^2 (`insperger2017`, open access).
- Usual margins: phase margin 30 to 60 degrees, gain margin 2 to 5, distance from -1 0.5 to 0.8; Bode's integral; sensitivity: Astrom and Murray, second edition, chapters 10 and 12 to 14 (`astrom2021`, free on the internet).
- Bode's integral with an ideal D and a delay: s L(s) goes to k Kd / J and not to zero, so the usual condition of the textbooks does not hold. The signed integral still goes to zero when it is counted from low to high frequencies: own calculation up to 1,000,000 rad/s.
- Small gain: the loop with the model is stable, the error of the model is itself stable, and the largest value of the product is below 1. Checked by our own calculation, not read again in a textbook in the second round. Example without the second condition: L = 1/(s+1), error 1/(s-1), a pole at +0.62.
- LQG has no guaranteed margins, "There are none.": abstract of `doyle1978`. LQR: at least 60 degrees, gain from 1/2 upwards (`safonov1977`, and chapter on LQR in `astrom2021`).
- Condition for stable governors: `maxwell1868`. Curve around -1: `nyquist1932`. Controllable and observable: the words are from around 1960 (`kalman1960control`), `kalman1963` describes the parts that can be reached and seen. State space and LQR: `kalman1960control`. Energy as a function that only falls: `lyapunov1992` (English translation of the text of 1892), `lasalle1960`, for robot arms `takegaki1981`.
- Neural network controllers with a checked Lyapunov function: `dai2021`.
- Gear play: `nordin2002`. Dry friction: `armstrong1994`, `olsson2001`.
- Modern text for the Lyapunov argument, linearisation and region of attraction: `astrom2021` chapter 5, `tedrake_underactuated`. We checked our own function V by calculation (42,411 motions).
- Checked only as bibliographic data (Crossref), the claims themselves only through the textbook and our own calculation: `stein2003`, `nordin2002`, `olsson2001`, `safonov1977`, `kalman1963`, `lasalle1960`, `lyapunov1992`, `nyquist1932`.
- Websites that refuse programs were not used (Royal Society, PubMed, National Academies, ETHW). Other public sources were read in their place.
- The program and our simulation work in steps of 2 ms. Ages of the data are therefore even numbers of milliseconds. Limits of loop time and delay in A6.G2, A6.G6, A6.G7 and A6.G8 are found by root solving of the linear model. A largest delay, a margin and the height of the rim are rounded down, a needed gain and the point of no return are rounded up.
- Calculated and measured borders are two things. Empty hand, strength 1: small swings grow from 54 ms on (calculated), the test of 8 seconds fails from 50 ms on (calculated), in Webots it passes at 50 ms and fails at 60 ms (steps of 10 ms). At 4 of the 64 points of the map one arm fails in our calculation and passes in Webots.
- "Calm" (within 2 degrees and moving by less than 0.5 degrees, for one second) and the settling time (from when on it stays within 2 degrees) are two things. All times in tables are settling times.
- The point of no return belongs to an arm at rest. In the simulation the arm that falls after the push of 15 N comes back if the motor pushes down with 7 Nm for 0.04 s at 4.5 s: it swings to -70 degrees and stands at 45 degrees at 8 s.
- At 70 ms no common multiplier of P 20, I 40, D 3 works for the three loads. The rule of slide 60 and the fixed numbers P 8, I 15, D 2 both work: 41 loads in our simulation, three loads in Webots. The rule passes at 72 ms and fails at 74 ms in Webots.
- All other numbers are our own calculations or runs of the exercise `A6_three_loads` in Webots R2027a. The arm is the one of A2, part 2: 1.2 kg, centre of mass 0.30 m, hand 0.42 m, inertia 0.128 kg m2, friction 0.1 Nm s/rad, motor 12 Nm, P 20, I 40, D 3.

# What was left out, and why
- Optimal movement, planning with limits (MPC), Bellman: lecture C7.
- Friction models, damping ratio, largest I without delay, three ways against wind-up: A2.G13, A2.G15, A2.G16.
- Filters and how late they are: A3.3, A3.G13. Delay on a mobile robot: B1.7. Pushing and touching: B2.3. A wall that does not exist: E2.G11.
- Root locus as a drawing method, Nichols charts, tables of tuning rules: a computer draws the poles, and the map shows more.
- Robust control with H-infinity: only its first step, the small-gain condition (A6.G7).
- Limits for real machines and people: A4 and E3.
