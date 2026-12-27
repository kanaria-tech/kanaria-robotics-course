# B4 facts and sources (checked 27 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

Details of all references: `lib/references.d/B4.json` ("supports" says what was read). Everything that is not listed here was calculated in `B4_numbers.py` or measured in Webots (`B4_webots_*.py`).

## Doors
- Rules of the USA for accessible doors (`accessboard_doors`): hinged doors inside a building at most 5 lbf = 22.2 N for the continuous motion until the door is fully open. Not counted: the first push against a seal and the force that frees a latch. Fire doors are an exception; a closer needs at least 5 s from 90 to 12 degrees; clear width 815 mm. For hinged doors to the outside no maximum force. The closer of our simulated door (30 N) needs 5.1 s when it starts from rest (`B4_webots_checks.py --shut`). These are rules of the USA. We did not check the Turkish rules.
- 29 doors and 15 drawers in homes and an office were measured (`jain2010doors`, paper read). A door without a closer needs its largest force at the start, a door with a spring needs a large force all the way.
- Base and soft arm pull together: 37 of 40 tries (`jain2010pull`, abstract read).
- Legged robot with an arm (`zhang2024doors`, paper read): one door with a spring: opened in all 40 tries, opened and passed in 20 of 20 pull and 18 of 20 push tries. The place of handle and doorway came from motion capture, in other tests from tags and a camera outside the robot. Both failures: stuck in the doorway after opening. Conference in November 2024, proceedings published in January 2025, so the year of the source is 2025 (the id keeps its old name).
- Humanoid G1 with one colour camera, joint angles and body rotation (`xue2025`, preprint read), no measured place of the door from outside: 83% in the real world. Success means that the robot is 1 m behind the frame; with remote control 80% (experts) and 60% (beginners). The number of tries is not stated, so no interval can be calculated. The computer stands beside the robot.
- Humanoids Nadia and Alex (`calvert2026`, sections 3.3, 5 and 7 read): spring-loaded push door in 14 s without stopping (Nadia); 11 of 11 push and 12 of 12 pull openings (Alex).
- DARPA finals of June 2015 (`atkeson2015`, pages read): most humanoids fell, no biped that fell got up again, no robot used walls, railings or door frames as a support.

## People
- First answer of the muscles after a sudden motion of the floor: 73 to 110 ms (`horak1986`, abstract read). We write "0.07 to 0.11 seconds" and say that a door is another situation.
- Ankles and hips in people (`horak1986`), all three ways for robots (`stephens2007`, abstract read).
- Foot of a person: 25 cm long, mass 60 kg, centre of mass 0.9 m high: our round numbers, not a measurement.

## Methods
- `kuindersma2016` (section 4.5 read): about 0.2 ms for the quadratic program, 1 ms with its preparation, about 800 rounds per second.
- `yamamoto1994`, `siciliano1991`, `sentis2005`, `escande2014`, `koolen2016`, `deits2014`, `sleiman2023`, `fu2022`: abstracts read. `nakamura1987`, `chiaverini1997`, `orin2013`, `chitta2010`: publication data checked with Crossref, content known from textbooks; the texts were not opened.
- Numbers of rounds for the three layers of a humanoid (1 to 50, 200 to 1,000, more than 1,000 per second): typical sizes, said so on the slide. `kuindersma2016` and `figure2026` are two examples.

## Statements of companies about their own products (none was tested by us)
| Company | Statement | Reference |
| --- | --- | --- |
| Agility Robotics | Digit moved more than 100,000 totes in one warehouse, 20 November 2025 | `agility2025` |
| Boston Dynamics | Atlas: 1.9 m, 90 kg, 56 degrees of freedom, 30 kg "sustained", 50 kg "instant", battery 4 h, "with heavy lifting" 2 h (data sheet of 15 October 2026) | `atlas_spec` |
| Figure | Helix 02, 27 January 2026: four minutes of work at a dishwasher; networks with 200 and 1,000 rounds per second | `figure2026` |
| Unitree | G1, basic version with 23 joints (EDU: 23 to 43 joints, about 3 kg for one arm): 1.32 m, about 35 kg, about 2 kg for one arm, about 2 h, from 13,500 US dollars | `g1_page` |

Alphabetical order, no ranking, no pictures of the companies. The G1 is our example because its model is public, and the slide says that this is no recommendation.

## Standard
- ISO 25785-1: committee draft in December 2026. The page of ISO refuses automatic readers (tried again on 27 December: 403). So we use only the entry of lecture E3 (`isocd25785-1`, seen on 26 December). Its title speaks of "dynamically stable industrial mobile robots (legged, wheeled, or other forms of locomotion)": the standard is not about a number of legs or wheels. The text of the scope was not read.

## Robot model
- Unitree G1 from MuJoCo Menagerie (`menagerie`), licence BSD-3-Clause, HangZhou YuShu Technology. 29 motors, 33.3 kg, contact points of a foot 17 cm apart. The postures in our pictures were calculated by us and do not show what the real robot can do.

## Not used, and why
- News about Agility and GXO of October 2026, and the LocoMan benchmark: not opened.
- Prices of other humanoids: no price list of the makers found that we could open.
- "Films show it": never used as a proof.
