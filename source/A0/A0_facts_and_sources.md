# A0 facts (checked 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

- Units and prefixes: SI brochure, 9th edition 2019, web version updated in 2026 (`bipm_si`). Newton = kg m/s2; 100 g weigh 0.98 N on Earth (0.1 kg x 9.81 m/s2).
- Mars Climate Orbiter, 1999: root cause was the use of English units in one ground program where metric units were expected (`nasa_mco`, Phase I report of the board). We say "English units" as the report does.
- Words (`miller_words`, MacTutor pages "Earliest uses of some of the words of mathematics"): sine from Sanskrit through Arabic to Latin sinus in the 12th century; the misreading of the Arabic word is the usual explanation, therefore "probably". Matrix: Sylvester 1850. Radian: in print on 5 June 1873 (James Thomson, Belfast); the pages also name an earlier use by Thomas Muir, therefore we write "appeared in print in 1873" and not "was invented".
- Python: `math` counts angles in radians and has atan2(y, x) with the right quadrant (`python_math`). IDLE and Run Module, F5 (`python_idle`); it can be missing on Linux because it needs Tk. 53 binary digits, 0.1 + 0.1 + 0.1 is not 0.3 (`python_float`). The official tutorial is written for people who already program (`python_tutorial`), so we do not send beginners there first.
- Four conditions of the pseudo-inverse: `penrose1955`. Singular values, condition number: `trefethen1997`. Rounding errors: `goldberg1991`. Gradient, Newton, finite differences: `nocedal2006`. Errors through a formula: `jcgm100-2008`. Jacobian transpose for arms: `buss2009`.
- Wheel of 33 mm radius: TurtleBot3 Burger, see lecture A1 (`tb3_manual` there). Only used as an example of a size.
- Central limit theorem: stated for independent errors from the same distribution with a finite spread. "No single error dominates" alone is not enough; for different distributions the condition of Lindeberg is needed. Therefore the slide and the chapter name the same distribution.
- Search loop: it uses slopes from tries of 1 degree, so it is an approximation of gradient descent. The limit 2/0.1753 = 11.41 is for the exact method near the target. Test: 395 steps from 0.3 to 20, all arrive up to 11.45, none from 11.5 to 15.75, 29 of 85 above that by luck.
- `Python 3.8 or newer`: the small programs and the exercise were run with 3.8.19 and 3.15.2 on 27 December 2026. The line with `^^^^` in an error message exists only from Python 3.11. This is the only fact of the lecture that can get old.
- All other numbers are our own calculations (`A0_numbers.py`, `A0_deep_numbers.py`) or runs of the exercise `A0_pencil_arm`.

# What was left out, and why
- Complex numbers: no main slide of the course uses them. Lecture A6 may introduce them where it needs them.
- Rules for derivatives and integrals, proofs: never used on main slides. The computer takes small steps.
- Rotations in space, frames with a shift, homogeneous matrices, quaternions: A2 part 1 and A2.G1 to A2.G3.
- Kinematics of real arms and solvers: A2.3, A2.G5, A2.G9, A2.G10. Accuracy of time steps: C2.G1. Calibration: A3.5, A3.G15.
- Feedback and stability: A6. Training of networks: D0.
