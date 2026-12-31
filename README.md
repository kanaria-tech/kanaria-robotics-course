<p align="center">
  <img src="docs/readme/banner.jpg" width="100%" alt="Introduction to Robotics. A painted evening in Adana: a robot grills kebap for other robots, one of them has eaten a hot pepper; behind them the stone bridge and the clock tower, and a swarm of drones that draws an orange in the sky.">
</p>

<p align="center">
  <b>A free robotics course for everybody: from the first motor to robots that learn.</b><br>
  More than 50 lectures. Each one has slides, a chapter in the book, and an exercise that runs on your own computer.
</p>

<p align="center">
  <img src="docs/readme/facts.png" width="100%" alt="More than 50 lectures, 5,900 slides, more than 800 animations, more than 50 exercises, 2,700 pages in the book, more than 1,900 sources">
</p>

<p align="center">
  <a href="#try-it-in-five-minutes">Try it</a> ·
  <a href="#one-course-many-sides-of-robotics">Topics</a> ·
  <a href="#coarse-to-fine">Coarse to fine</a> ·
  <a href="#slides-and-a-book">Slides and book</a> ·
  <a href="#an-exercise-for-every-lecture">Exercises</a> ·
  <a href="#the-state-of-the-art-explained-and-kept-up-to-date">State of the art</a> ·
  <a href="#how-to-cite">Cite</a>
</p>

<p align="center">
  <a href="https://github.com/kanaria-tech/kanaria-robotics-course/releases/latest/download/Introduction_to_Robotics_book.pdf"><img src="https://img.shields.io/badge/download_the_book-PDF,_129_MB-5B4FB8" alt="Download the book: PDF, 129 MB"></a>
  <a href="https://doi.org/10.5281/zenodo.25697703"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.25697703.svg" alt="DOI: 10.5281/zenodo.25697703"></a>
  <a href="LICENSE.md"><img src="https://img.shields.io/badge/licence-CC_BY_4.0_and_MIT-5B4FB8" alt="Licence: CC BY 4.0 and MIT"></a>
</p>

---

## One course, many sides of robotics

<p align="center">
  <img src="docs/readme/motion.gif" width="100%" alt="Ten small animations from the slides: gears and motors, soft arms, rovers, legs, under water, maps, finding a way, cars, from words to actions, swarms">
</p>

A robot is a machine, a computer program, and something that lives among people. This course looks at all three.

| Part | Some of its questions |
| --- | --- |
| **A: The body** | What can a robot sense? Where is the muscle? Why does it not fall over? |
| **B: Robot types** | How does it roll, walk, fly and swim? What can the hand feel? |
| **C: Software and autonomy** | How does it make a map, find a way, and decide what happens next? Can a car drive itself? |
| **D: Learning robots** | How does a robot learn by trying, by watching, and from words? What can it not do yet? |
| **E: People and systems** | Who goes first? What if it goes wrong? Who may move my robot? How do I build my own? |

**Open a part to see its lectures.** The name of an exercise leads you to it.

<!-- lectures: made by source/tools/lecture_table.py -->
<details>
<summary><b>A: The body</b> (11 lectures)</summary>

| | Lecture | What it is about | Exercise |
| --- | --- | --- | --- |
| A0 | How do you calculate with a robot? | School mathematics and the first lines of Python, slowly | [Where will the pencil stop?](source/webots_exercises/A0_pencil_arm/README.md) |
| A1 | What a robot is | The first lecture. It needs no knowledge at all | [Your first loop](source/webots_exercises/A1_first_loop/README.md) |
| A2_1 | Where is the hand? | Frames, rotations and the geometry of arms | [Teach an arm to draw](source/webots_exercises/A2_1_drawing_arm/README.md) |
| A2_2 | Making it move | Dynamics, trajectories and control | [Hold an arm against gravity](source/webots_exercises/A2_2_lifting_arm/README.md) |
| A3_1 | What can a robot sense? | Encoders, cameras, lasers, touch, satellites | [What does each sensor miss?](source/webots_exercises/A3_1_blind_spots/README.md) |
| A3_2 | Can you trust a number? | Sampling, buses, calibration, time, data sheets | [Stop ten centimetres before the wall](source/webots_exercises/A3_2_ten_centimetres/README.md) |
| A4_1 | Where is the muscle? | Motors, drivers, gears, and how to choose them | [Climb the ramp](source/webots_exercises/A4_1_climb_the_ramp/README.md) |
| A4_2 | Strong and gentle | Soft joints, muscles of oil and air, hands, and clever bars | [Gentle grip](source/webots_exercises/A4_2_gentle_grip/README.md) |
| A5_1 | Why does it not fall over? | Balance, ground, materials and wear | [The robot with the tall load](source/webots_exercises/A5_1_tall_load/README.md) |
| A5_2 | Ready for the real world? | Energy, people, weather, and one file | [Home in time](source/webots_exercises/A5_2_home_in_time/README.md) |
| A6 | Will it settle down? | Feedback and stability | [One controller, three loads](source/webots_exercises/A6_three_loads/README.md) |

</details>

<details>
<summary><b>B: Robot types</b> (6 lectures)</summary>

| | Lecture | What it is about | Exercise |
| --- | --- | --- | --- |
| B1_1 | How does it roll? | Wheeled bases, odometry, path tracking | [Follow the path](source/webots_exercises/B1_1_follow_the_path/README.md) |
| B1_2 | Legs, wings and fins | Walking, flying, swimming, floating in space, grasping | [First flight](source/webots_exercises/B1_2_first_flight/README.md) |
| B2_1 | What can an arm do? | Arm types, motion planning, pick and place, factories | [Around the post](source/webots_exercises/B2_1_around_the_post/README.md) |
| B2_2 | What changes at contact? | Force, teleoperation, looking while moving, two hands | [Wipe the glass](source/webots_exercises/B2_2_wipe_the_glass/README.md) |
| B3 | What can the hand feel? | Touch and contact: sticking, slipping, pushing, jamming, and finding a hole | [Find the hole](source/webots_exercises/B3_find_the_hole/README.md) |
| B4 | Through the door | Whole-body motion: base, arm and legs together | [Through the door](source/webots_exercises/B4_through_the_door/README.md) |

</details>

<details>
<summary><b>C: Software and autonomy</b> (16 lectures)</summary>

| | Lecture | What it is about | Exercise |
| --- | --- | --- | --- |
| C0 | Can you see it without a network? | Light, thresholds, shapes, limits, and a boxing glove for bad biscuits | [Only good biscuits](source/webots_exercises/C0_good_biscuits/README.md) |
| C1_1 | How do robot programs talk? | ROS 2: nodes, frames, recordings | [The mail robot](source/webots_exercises/C1_1_mail_robot/README.md) |
| C1_2 | Why does it fail in the building? | ROS 2: motors, radio, small chips, tests | [The bad radio](source/webots_exercises/C1_2_bad_radio/README.md) |
| C2_1 | What is inside a simulator? | Small steps, contacts, and a first robot | [Your simulator against Webots](source/webots_exercises/C2_1_your_simulator/README.md) |
| C2_2 | Can you trust a simulation? | From the simulation to the robot, invented pictures, digital twins | [Trained here, used there](source/webots_exercises/C2_2_two_worlds/README.md) |
| C3_1 | From pixels to positions | Depth, markers, moving pictures, detectors | [Find the charging station](source/webots_exercises/C3_1_find_the_dock/README.md) |
| C3_2 | How sure are you? | Filters: how a robot combines weak information | [How sure are you?](source/webots_exercises/C3_2_how_sure/README.md) |
| C4_1 | A map from nothing | Maps, SLAM, finding the place, keeping a distance | [The museum at night](source/webots_exercises/C4_1_museum_at_night/README.md) |
| C4_2 | Eyes, lasers and words | Moving without wheels, asking with words | [The long corridor](source/webots_exercises/C4_2_long_corridor/README.md) |
| C5_1 | How do you find a way? | Search on a map, random trees, and the planner that watches the cat | [Through the labyrinth](source/webots_exercises/C5_1_through_the_labyrinth/README.md) |
| C5_2 | Ways for real machines | Cars, smooth paths, whole floors, long roads, and planners that learn | [Clean the room](source/webots_exercises/C5_2_clean_the_room/README.md) |
| C6_1 | Who decides what happens next? | Layers, behaviour trees, delays, and what to do when something breaks | [Room service with obstacles](source/webots_exercises/C6_1_room_service/README.md) |
| C6_2 | Thinking ahead | How a robot finds the steps for a new wish, and who checks them | [Tea time](source/webots_exercises/C6_2_tea_time/README.md) |
| C7 | Which movement is the best? | A price list, a plan for the next seconds, and what to do when the plan fails | [The full bowl](source/webots_exercises/C7_full_bowl/README.md) |
| C8 | How sure is sure enough? | Beliefs, prices, one more look, and when to ask somebody | [Left or right?](source/webots_exercises/C8_left_or_right/README.md) |
| C9 | Can a car drive itself? | Self-driving cars | [Take the gap](source/webots_exercises/C9_take_the_gap/README.md) |

</details>

<details>
<summary><b>D: Learning robots</b> (11 lectures)</summary>

| | Lecture | What it is about | Exercise |
| --- | --- | --- | --- |
| D0 | How does a robot learn anything? | Examples, errors, steps, neurons, and when to believe the result | [Find the cup with sixteen pixels](source/webots_exercises/D0_sixteen_pixels/README.md) |
| D1_1 | Which points are the cup? | Point clouds, hand-eye calibration, ICP, and finding things by words | [Clear the table](source/webots_exercises/D1_1_clear_the_table/README.md) |
| D1_2 | Where do I hold it? | Friction, good grasps, learned grasping, heaps, glass and towels | [Where do I hold it?](source/webots_exercises/D1_2_hold_it/README.md) |
| D2_1 | Learning by trying | Rewards, walking robots, networks, imagined worlds | [Too weak](source/webots_exercises/D2_1_too_weak/README.md) |
| D2_2 | Learning by watching | Copying a teacher, collecting examples, testing | [Stay on the road](source/webots_exercises/D2_2_stay_on_the_road/README.md) |
| D3_1 | From words to actions | How a program that was trained on text and pictures can move an arm | [The birthday cake](source/webots_exercises/D3_1_birthday_cake/README.md) |
| D3_2 | What they cannot do yet | Why it fails in my kitchen, and how to find out before you trust it | [Three networks for sale](source/webots_exercises/D3_2_honest_test/README.md) |
| D4_1 | Which computer runs which loop? | Small computers, small models, answers in time | [A small brain for a wobbly robot](source/webots_exercises/D4_1_small_brain/README.md) |
| D4_2 | One model, a thousand robots | Where to think, what is slow, how to notice faults | [Read the sign in time](source/webots_exercises/D4_2_sign_reader/README.md) |
| D5 | How does a robot keep learning at work? | Changes, alarms, new examples, new versions, and a way back | [The first year at work](source/webots_exercises/D5_first_year_at_work/README.md) |
| D6 | Can a robot write its own program? | Skills, mistakes, checks, a safe place to run, repair, and what the reports say | [Dinner for two](source/webots_exercises/D6_dinner_for_two/README.md) |

</details>

<details>
<summary><b>E: People and systems</b> (9 lectures)</summary>

| | Lecture | What it is about | Exercise |
| --- | --- | --- | --- |
| E1_1 | Many robots without a boss | Teams, swarms, shared maps, and robots that learn together | [A flock with a bad radio](source/webots_exercises/E1_1_flock_with_bad_radio/README.md) |
| E1_2 | Many robots in one hall | Who fetches what, which way, and who speaks with the lift | [A small warehouse](source/webots_exercises/E1_2_small_warehouse/README.md) |
| E2 | Who goes first? | People and robots: distance, traffic, talking, steering together, helping, and asking | [After you](source/webots_exercises/E2_after_you/README.md) |
| E3 | What if it goes wrong? | Risk, tests, people, laws, and evidence that a protection works | [The guardian](source/webots_exercises/E3_guardian/README.md) |
| E4 | Does it all fit together? | Budgets, cables, parts lists, failures, tests and versions | [One small wish](source/webots_exercises/E4_one_small_wish/README.md) |
| E5 | Where do robots work? | Fields, factories, hospitals, other planets, and your first job | [Which weed? (lecture E5)](source/webots_exercises/E5_which_weed/README.md) |
| E6 | Who may move my robot? | Names, keys, signed updates, a lowest layer that holds, and a plan for the bad day | [Who said "drive"?](source/webots_exercises/E6_who_said_drive/README.md) |
| E7 | Does it really help? | Machines on, in and beside the body | [Help at the elbow](source/webots_exercises/E7_help_at_the_elbow/README.md) |
| E8 | How do I build my own robot? | From the idea to the demonstration | [Build before you buy](source/webots_exercises/E8_build_before_you_buy/README.md) |

</details>

<!-- end of lectures -->

### Where do I begin?

You do not have to read everything. Choose the line that fits you.

| You are … | Your way through the course |
| --- | --- |
| **new to all this** | A1, A0, C2_1, A3_1, B1_1, A3_2, A4, A5, A2, A6, and then whatever you are curious about. School mathematics is enough, and A0 repeats it. |
| **a student of engineering** | Part A, then B, C0 to C7, and D0 |
| **at home in machine learning** | A2, A3_2, D0 to D6, and E3 before a network moves something heavy |
| **a software developer** | C1, C2, C4, C5, C6, D4, D6, E4 and E6 |
| **building a robot** | A1 to A6, one of B1 to B4, C1, E4 and E8. The project of E8 can start in the first week. |
| **deciding about robots at work** | A1, A5_2, E2, E3, E6 and E7: people, safety, laws and security |
| **a teacher** | Take single lectures. The notes under the slides give the time for each slide, and most lectures describe a shorter version. |

## Coarse to fine

Every lecture and every chapter has **two layers**.

- **The main part is for everybody.** It uses plain words, pictures and small numbers that you can check with a pencil. A new word is explained where it comes first.
- **"Go deeper" is for specialists.** Formulas, proofs, more algorithms, standards and research wait at the end. A link in the main part takes you there, and another one brings you back.

<p align="center">
  <img src="docs/readme/layers.png" width="100%" alt="Two slides about the same idea. Left, the main part: D is a brake that grows with the speed, with an arm, a spring and a shock absorber. Right, Go deeper: the equation of the arm, its natural frequency and its damping ratio.">
</p>

So a newcomer and an engineer can sit in the same room and use the same material.

## Slides and a book

| | What you get | Where |
| --- | --- | --- |
| **Slides** | One PowerPoint file for each lecture, with more than 800 animations and with notes for the teacher. There is enough text to learn from them alone. | [Releases](../../releases) |
| **Book** | One PDF with 2,700 pages. It follows the lectures and has more room: the reasons, the calculations, worked examples, answers, a glossary with Turkish terms | [Download the PDF](https://github.com/kanaria-tech/kanaria-robotics-course/releases/latest/download/Introduction_to_Robotics_book.pdf) (129 MB) |
| **Exercises** | One for each lecture, with a control panel in the browser | [`source/webots_exercises`](source/webots_exercises) |
| **Sources** | More than 1,900 papers, standards and web pages, listed at the end of each lecture and chapter | in the slides and the book |

<p align="center">
  <img src="docs/readme/book.png" width="100%" alt="The cover of the book, and two open pages of the chapter Making it move">
</p>

The sections have the same numbers everywhere. Section A2.5 of the book is topic A2.5 on the slides.

## An exercise for every lecture

Read about it, then let it drive, fall over, or get lost. Most exercises run in [Webots](https://cyberbotics.com), a free simulator for robots. Three of them need only Python. You do not need a robot or an account.

<p align="center">
  <img src="docs/readme/exercise.gif" width="100%" alt="An exercise. Left the control panel in the browser with a question and three answers, right the simulator: a small robot drives through a museum at night and draws a map with its laser.">
</p>

Every exercise works in the same way:

1. **Guess.** The control panel asks what will happen. Choose an answer.
2. **Run.** Move a slider, press Run, and watch the robot.
3. **Compare.** The panel shows curves and results next to your guess.

At the start you do not write any code. Later you change a few lines of Python, if you like. Your answers stay on your computer.

<p align="center">
  <img src="docs/readme/worlds.gif" width="100%" alt="Six exercises in the simulator: a robot in a labyrinth, a drone, a kitchen robot, an arm that draws a heart, a small warehouse, and a car at a junction">
</p>

### Try it in five minutes

You need [Python 3.8 or newer](https://www.python.org) and [Webots R2027a](https://cyberbotics.com). Both are free. After you have installed them:

```
cd source/webots_exercises
python3 start.py
```

A page opens in your browser. It checks your computer, shows all exercises, and opens the one that you choose. Begin with A1, "Your first loop". More help: [INSTALL.md](INSTALL.md).

## The state of the art, explained and kept up to date

<p align="center">
  <img src="docs/readme/today.gif" width="100%" alt="Four animations from the slides: a diffusion policy turns noise into a movement, a world model imagines many futures, a dinosaur made of Gaussian blobs, and a pole that stands in simulation and falls in reality">
</p>

New methods get the same plain words as a gear or a spring. For example:

- **Models that see, read and act** (vision-language-action models), and an honest look at what they cannot do yet: D3
- **Diffusion policies and learning from demonstrations:** D2_2
- **Learning to walk, world models, and the step from simulation to reality:** D2_1, D3_2, C2_2
- **Maps made of Gaussian blobs, and robots that you can ask with words:** C4_2, D1_1
- **Language models that plan, and who checks them:** C6_2
- **Whole-body motion of robots with wheels, arms and legs:** B4
- **Robots that keep learning at work:** D5
- **Programs written by AI, and how to check them:** D6
- **New laws for machines, AI and security in Europe:** E3, E6

**This is a living course.** Levers and feedback loops do not grow old, but robot models, prices and laws do. So there is a plan that says how often somebody looks at each lecture again:

<!-- visits: made by source/tools/lecture_table.py -->
| How often | Lectures | What grows old there |
| --- | --- | --- |
| Twice a year | 3 | Robot models, and programs written by AI |
| Once a year | 26 | Laws, prices, products, versions, new results |
| Every two years | 9 | Settings of free programs, data of devices |
| Every five years | 15 | Geometry, forces, feedback, learning, planning |
<!-- end of visits -->

The book lists the exact sections in "What grows old, and when to look again". The facts of this first edition are from December 2026.

## What to believe

- The robots, arms and rooms of the exercises are simulated. We calculated or measured their numbers for this course, and the programs are here. You can run them again.
- The text, the programs and the figures were written by an AI system (Claude) and checked by a second one (Codex), by calculation and by tests. The author is responsible for the content.
- Mistakes are still possible. If you find one, please open an issue or write an email. This helps the next reader.
- We tested the exercises on macOS. They should also run on Windows and Linux; reports are welcome.
- The programs are for learning. None of them protects people near a real robot. Lecture E3 explains what does.

## Folders

| Folder | Content |
| --- | --- |
| `source/webots_exercises` | The exercises, and `start.py` |
| `source/A0` ... `source/E8` | One folder for each lecture: the script of the slides, the figures, the numbers |
| `source/lib`, `source/tools` | Shared drawing programs, the list of all sources, checks |
| `book` | The LaTeX source of the book |
| `docs` | How to work on the course, the style, the map of all lectures |

You want to change slides, figures or the book? See the second part of [INSTALL.md](INSTALL.md) and [docs/HOWTO.md](docs/HOWTO.md).

## How to cite

Slides, book, exercises and programs are saved together at Zenodo: https://doi.org/10.5281/zenodo.25697703

```bibtex
@misc{yilmaz_introduction_to_robotics,
  author    = {Yılmaz, Özgür},
  title     = {Introduction to Robotics: Slides, Book and Exercises},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25697703}
}
```

## Author, acknowledgements and licence

**Özgür Yılmaz, Assoc. Prof.**, Adana Alparslan Türkeş Science and Technology University.
Write to ozguryilmaz@atu.edu.tr or yilmazozgur.kaan@gmail.com.

**Acknowledgements.** Two AI systems did a large part of the work. Claude (Anthropic) wrote the text, the programs and the figures, under the direction of the author. Codex (OpenAI) checked the slides, the book and the exercises, found many mistakes, and painted the picture on the cover. They are not named as authors, because an author must answer for the content, and a program cannot do that. The course also stands on the work of many people: the researchers whose papers we cite, and everybody who makes free programs such as Webots, MuJoCo and Python, and open robot models.

**Licence:** © 2026 Özgür Yılmaz. Slides, book, figures and texts: [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Programs: [MIT](LICENSES/MIT.txt). In short: use it, change it, share it, and name the source. [LICENSE.md](LICENSE.md) says this in plain words. Robot models, symbols and photos by other people keep their own licences; [THIRD_PARTY.md](THIRD_PARTY.md) lists them.

The painting shows one evening in Adana and is a story, not a photo. It was made with the image generator of Codex, after an idea of the author.
