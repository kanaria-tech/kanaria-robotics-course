# B2 facts (checked 25 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

- IFR World Robotics 2026 (24 Sep 2026): operational stock 5,079,078 industrial robots end of 2025 (+9%); 603,307 installed in 2025 (+11%); China 354,000 = 59%; US ~38,500; Japan 36,219; Korea ~30,000; Germany <25,000. Industries: electrical/electronics 142,235, automotive 138,429, metal and machinery 108,571. https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally ; https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf
- UR5e: 5 kg, 850 mm, +-0.03 mm (ISO 9283), 20.7 kg, joints +-180 deg/s, TCP max 4 m/s, F/T sensor 50 N / 10 Nm, precision 3.5 N / 0.2 Nm. https://www.universal-robots.com/manuals/latest/en/datasheets/ur5e/
- Franka Research 3: 3 kg, 855 mm, +-0.1 mm (ISO 9283), 7 axes with link-side torque sensors, 18.3 kg, FCI 1 kHz. Datasheet July 2026, franka.de
- FANUC SR-6iA (SCARA): 6 kg, 650 mm, +-0.01 mm, 30 kg. fanucamerica.com
- ABB IRB 360 (delta): 1-8 kg, working diameter 1130 / 1600 mm, repeatability 0.1 mm, cycle 25/305/25 mm from 0.30 s, 120 kg. datasheet 2022, library.e.abb.com
- MoveIt 2: OMPL default, Pilz industrial motion planner, CHOMP, STOMP packages, hybrid planning, servo; adapters: start state bounds/collision, workspace, AddTimeParameterization. Branches humble, jazzy, kilted, main; Lyrical release being prepared (community meeting 20 Oct 2026). https://moveit.picknik.ai/main/doc/concepts/motion_planning.html , https://github.com/moveit/moveit2 , https://discourse.openrobotics.org/t/moveit-community-meeting-october-20th-2026/58928
- U-Arm paper (arXiv 2509.02437v3): leader arm parts cost USD 50 (U-Arm), 270 (GELLO), SpaceMouse 220, Quest 3 500, game controller 20. U-Arm vs controller: 17.7 s vs 29.0 s per task, success 75.8 % vs 83.0 %.
- Bench2Dex (Sept 2026, simulation, 26 two-arm tasks, 12 hands, ~1300 teleoperated demos, 50 rollouts): best policy GR00T N1.5 48.5 % matched, 19.8 % with all disturbances; ACT 29.5/13.0; pi0.5 27.3/19.7; DP 12.9/3.8. https://huggingface.co/papers/2609.15726.md
- Santello, Flanders, Soechting 1998 (J. Neuroscience): two principal components > 80 % of variance of grasp postures.
- Chaumette, Hutchinson 2006: Visual servo control, part I (IEEE RAM). Hogan 1985: Impedance control.
- KUKA KR 210 R2700 prime: 210 kg, 2696 mm, +-0.06 mm, 1111 kg (RoboDK library of robots). https://robodk.com/robot/KUKA/KR-210-R2700-prime
- MoveItPy API names. https://moveit.picknik.ai/main/doc/examples/motion_planning_python_api/motion_planning_python_api_tutorial.html
- ISO 10218:2025: the content of ISO/TS 15066 is now inside; the standard speaks of collaborative applications and tasks and no longer of a collaborative robot; modes: automatic, manual reduced speed, manual high speed (we read the blog, not the standard). https://blog.ansi.org/ansi/iso-10218-1-2025-robots-and-robotic-devices-safety/ , https://bg-fa.mitsubishielectric.com/fa/news/blog/avoid-getting-into-trouble-with-safety . 250 mm/s as limit in manual mode and the three-position enabling device: OSHA Technical Manual, Section IV, Chapter 4 [osha_robots], read again on 27 Dec 2026.
- Manual high speed is not on every robot. Read on 27 Dec 2026: Universal Robots, manual for PolyScope X 10.15, page "Manual Mode" [ur_modes]: it must be allowed in the safety settings, is only available in manual mode with a three-position enabling device, and goes back to 250 mm/s after five minutes without interaction with this device. A selector outside or the teach pendant changes the mode (page "Operational Mode", PolyScope X 10.14). Not found on a page that we could read: how often other makers offer this mode (the pages of ABB refused automatic reading). So the slide gives one example and no share.
- Before repair work: an emergency stop does not separate a machine from its energy: OSHA 1910.147 [osha1910_147] (read for A5.7).
- LEAP Hand paper (arXiv 2309.06440, 2023): LEAP Hand 16 joints, about USD 2,000 in parts; Allegro over USD 16,000; Shadow Hand about USD 100,000. Shadow Hand joint and motor numbers (24 joints, 20 motors) counted in the MuJoCo Menagerie model.
- SO-101 leader-follower arms, ALOHA (two ViperX 300 arms): models from MuJoCo Menagerie.
- Bench2Dex disturbances: background, table texture, light, distractor objects, camera pose, object pose, table height (no physics).

## Part 1: numbers corrected after the second audit (27 Dec 2026)

| Before | Now | Why |
| --- | --- | --- |
| reset: alarm off, step 0, belt may start | reset only clears, start is a new press | the old program started the belt while the robot was at work (`B2_part1_plc_test.py`) |
| 20 of 100 paths touch "the wall", forearm 2.6 cm from "the wall" | 19 of 100 touch the shelf board, forearm 2.6 cm from the shelf board, 6.6 cm from the upright board | a curve is taken only if it is free, distances measured for each board |
| median 2.04 s, longest 2.78 s | 2.02 s, 2.74 s | limits of the joints are now kept between the calculated places, too |
| one joint, 0.05 rad: 4.3 cm | 5.8 cm | the outermost point is 1.15 m from the axis, not 0.85 m |
| eight answers: 3.4 and 5.7 rad | 3.3 and 5.8 rad | all goals exact in one model, paths that touch in a finer test do not count |
| nine capsules | eight capsules, one cylinder, one box | counted in the model |
| exercise with round corners 2.85 s, with stops 3.05 s | about 3.0 s, 3.19 s | the old times broke the limit of the acceleration or skipped the braking |

# Part 2: facts of the second edition (checked 26 Dec 2026)

Full references: `lib/references.d/B2_2.json` and the central files. Calculated numbers: `B2_part2_numbers_all.py`, `B2_part2_robot_numbers.py`, `B2_part2_animations_3d.py pca`. Exercise: `B2_part2_webots_results.json`.

## How good are they today (topic B2.8)

- Bench2Dex [yang2026], September 2026, simulation, 26 two-arm tasks: GR00T N1.5 48.5% in the known scene, 19.8% with all changes; ACT 29.5 / 13.0; pi0.5 27.3 / 19.7; diffusion policy 12.9 / 3.8.
- ALOHA and ACT [zhao2023]: real table, six jobs (battery 96%, shoe 92%, open a zip bag 88%, open a cup 84%, tape 64%, velcro 20%), 50 demonstrations per job (velcro 100), 25 tests per job, a network of its own for each job, same scene as in the training. The chart on the slide shows five of the six.
- ViT-VS [scherl2025], table II of arXiv 2503.04545: six objects of three kinds (toy cars, shoes, mugs) that the robot had not seen before, five attempts with each. Mean 90% of 30 attempts, so 27 of 30.
- Open X-Embodiment (arXiv 2310.08864, 2023): 22 robots, 527 skills. Only in the notes of slide 26.
- DuoBench [julg2026]: two arms, simulation and real.
- RoboShadow [zhang2026roboshadow]: 45 layouts per model, the same for all, so only a paired test fits. From the totals McNemar's p has a range: 21 against 12: 0.004 to 0.16; 21 against 4: below 0.001. General models called from outside against trained policies. Our text names no winner: two of the companies' models helped to write this course, and the paper is a preprint.
- OpenAI 2019 [openai2019]: Rubik's cube with a Shadow Hand, ten trials with the best policy, 60% reached 15 turns, 20% reached 26.
- Siemens press release of 16 April 2026 [siemens2026humanoid]: a statement of the company about its own test, marked as such on the slide and in the chapter.
- Dropped, no source found: "most successes come from reinforcement learning", "the loop has not changed for forty years", "nobody uses force control alone", reflex times of people, 99.99% of a humanoid company.

## The standard for contact with people (B2.G24)

- We did not read the paid texts (ISO/TS 15066, ISO 10218-2). Slides and chapter print **no value of the standard**. The first and second edition named 140 N and 280 N for the hand, a mass of 0.6 kg and 1.4 m/s. The first three stand neither in [ifa2022_cobots] nor in [zanella2026], so they are gone, and with them the speed.
- ISO/TS 15066:2016 held limits for pressure and force on parts of the body. ISO 10218-2:2025 took the content over [iso10218-2-2025, hartmann2026]. The limits stand in Annex M and did not change [zanella2026].
- The public table of contents calls Annex M informative (also in E3.G2). The catalogue of ISO still lists ISO/TS 15066:2016 as published, "to be revised" (stage 90.92), last confirmed in 2022 (iso.org/standard/62996.html, read in a search result of December 2026; the page itself refused automatic reading).
- Short contact: under 0.5 s, twice the lasting value, but no higher limit for skull, forehead and face. The limits go back to a study about the start of pain with 100 healthy adults. The specification uses half of the moving mass plus the load; the mass of the hand from the mass matrix is more exact [zanella2026].
- How it is checked: an instrument with a spring and a soft layer measures force and pressure. If a value is too high, lower the monitored speed and measure again [ifa2022_cobots]. The instrument for the back of the hand has 75 N/mm.
- Example of B2.G24, **invented values**: 80 N trapped, 160 N short hit, hand 0.6 kg, robot 5 kg. Only the 75 N/mm are from [ifa2022_cobots]. Result 0.798, rounded down 0.79 m/s; trapped 0.13 m/s, without the push of the motors (`B2_part2_numbers_all.py people`).
- Before anybody touches an arm: arm down on a support, power disconnected, checked [osha1910_147]. An emergency stop is not enough.

## Corrected numbers of the first edition

| First edition | Now | Why |
| --- | --- | --- |
| general rule: gain times delay below 1.57 | valid for one loop only: speed = K times an old error | a loop with a mass, a sampled camera or a real arm has another limit, each is calculated now (slide 18, B2.G16) |
| peak of the force control 41 N | 43 N | finer time steps |
| time to a point with delay 1.2 / 5.2 / 17 s | 0.3 / 1.5 / 4.9 s | the old formula had a guessed factor, now the model runs to the end |
| way of the camera 199 / 406 cm at 150 and 165 degrees | 193 / 383 cm | the old run was stopped at 14 s |
| 10 hits per second | 12 per second | counted in the simulation |

## Corrected after the audit (numbers of the first draft of this edition)

| Draft | Now | Why |
| --- | --- | --- |
| virtual spring with 20 steps per second: 500 N/m | 490 N/m (100 steps: 12,250) | border solved exactly, the old grid was too coarse and rounded up |
| both teleoperated arms swing by 24 mm | leader 31 mm, follower 24 mm, end to end | the script had measured only the follower |
| camera with the goal matrix goes to 2.55 m | after about 0.32 s it is nearer than 1 cm to the plate, there we end the calculation | the old run calculated through depth zero |
| points 0.5 to 0.9 m away | 0.49 to 0.74 m | read from the runs |
| elbow 12 cm to each side | 12 cm in total | read from the runs |
| glass breaks after 8 and 20 cm | at x = 8 and 20 cm | the tool starts at x = 2 cm |
| arm weighs 18 kg | 16.7 kg | mass of the model (Panda without a hand), not of the Franka Research 3 |

## Part 2: corrected after the second audit (27 Dec 2026)

| Before | Now | Why |
| --- | --- | --- |
| test the sign of a force sensor: push the hand | never with the hand: simulator, manual of the maker, a known weight | with a wrong sign the arm runs towards the person |
| hand: 140 N, 280 N, 1.4 m/s | invented values 80 N, 160 N, 0.79 m/s | the old values were in no source that we read |
| F for the ordered force and for the contact force | F_cmd ordered, F contact, F_tot all that the motors do (only B2.G14) | in motion the three are different |
| "the speed forces do no work" | their power is not zero (3 W in our example); it cancels ½ q'ᵀ M' q' | calculated for the Franka arm |
| person follows the square: 0.8, 1.7, 2.9 cm | 0.3, 0.9, 1.5 cm | the program lost one time step of the delay and used the speed of a wrong moment |
| stiff 200 N, soft 5 N, "the first touch adds 100 N" | two separate calculations | the sum has no meaning |
| in free air position control is exact | with 1 kg of unknown load 0.5 mm (20,000 N/m) and 2 cm (500 N/m) too low | m g / k |
| the crooked camera always arrives | up to about 85° in the simple loop, less with a delay or a stronger correction | calculated: at 86° the error grows by 0.1% per step |
| time of the command was not stored (B2.G20) | `command=(sent, q)` | without it nobody can calculate the delay |
| exercise: the table was "touched" at a height | the tool touches when something pushes back with more than 0.5 N | a tool that swings can come near the table without touching it |
| exercise, 20 Ns/m: 13 to 17 N | 13 and 17 N in the table, 12.6 and 16.9 N before rounding, first touch 43 N instead of 16 N | exact values from `B2_part2_webots_results.json` |
