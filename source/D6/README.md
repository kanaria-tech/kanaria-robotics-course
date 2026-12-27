# Lecture D6: code for all figures and animations

- `D6_Can_a_Robot_Write_Its_Own_Program.pptx` (111 slides) is built by `node D6/D6_deck.js`
- Chapter of the book: `book/chapters/D6.tex`, pictures in `book/fig/D6/` (copies made by `D6_book_figures.py`; of animations the first frame; `hero.jpg` is made by `D6_title_picture.py`)
- Exercise: `webots_exercises/D6_dinner_for_two` (Webots, control panel in the browser)

Run all scripts in the folder `source`. The drawing scripts use cairo and numpy. If Python does not find cairo on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. `D6_figures_1.py`, `_2.py`, `_3.py` and `D6_animations.py` draw everything, or only the parts that you name: `.venv/bin/python D6/D6_figures_2.py scenes cat`. The pictures of the arm are photographs from the exercise. `D6_webots_pictures.py` takes them with a hidden Webots, so run it first.

## Where the numbers come from

| Script | What it does |
| --- | --- |
| `D6_many_scenes.py` | Runs the programs of the exercise without Webots, with the rules of the exercise itself (`table.py`): all scenes, all checks, limits, 20,000 random evenings for each program. Writes `D6_many_scenes.json` in about 20 seconds |
| `D6_numbers.py` | All other numbers: places in two frames, calls of skills, the tree, the five versions of the repaired program, tests and intervals of the reports. Writes `D6_numbers.json` in a second |
| `D6_test_interpreter.py` | 66 nasty programs for the small interpreter. Each has to end quickly, with a sentence |
| `D6_test_rules.py` | Tests the rules of the exercise: the skills, the limits, the judge, the interpreter, the scenes, and a program that solves experiment 9 |
| `D6_make_webots_world.py` | Writes the world of the exercise |
| `D6_webots_pictures.py` | Frames of the exercise from a hidden Webots, for pictures and animations |
| `D6_panel_pictures.py` | Photographs the window of Webots and the control panel, both without a window in front of you |
| `D6_draw.py` | Colours and drawing helpers of this lecture |

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 3 | Opening | `D6_opening_job.png` | `D6_figures_1.py` | `job` |
| 4 | Opening | `D6_opening_two.gif` | `D6_animations.py` | `two` |
| 5 | Opening | `D6_topic3_left_guess.png` | `D6_figures_2.py` | `guess` |
| 7 | D6.1 | `D6_topic1_opener.png` | `D6_figures_1.py` | `opener1` |
| 9 | D6.1 | `D6_topic1_in.png` | `D6_figures_1.py` | `in` |
| 11 | D6.1 | `D6_topic1_program.png` | `D6_figures_1.py` | `program` |
| 12 | D6.1 | `D6_topic1_run.gif` | `D6_animations.py` | `run` |
| 14 | D6.1 | `D6_topic1_same.png` | `D6_figures_1.py` | `same` |
| 15 | D6.1 | `D6_topic1_again.png` | `D6_figures_1.py` | `again` |
| 17 | D6.2 | `D6_topic2_opener.png` | `D6_figures_1.py` | `opener2` |
| 18 | D6.2 | `D6_topic2_three.png` | `D6_figures_1.py` | `three` |
| 19 | D6.2 | `D6_topic2_units.png` | `D6_figures_1.py` | `units` |
| 20 | D6.2 | `D6_topic2_frames.png` | `D6_figures_1.py` | `frames` |
| 21 | D6.2 | `D6_topic2_swing.png` | `D6_figures_1.py` | `swing` |
| 22 | D6.2 | `D6_topic2_invented.png` | `D6_figures_1.py` | `invented` |
| 23 | D6.2 | `D6_topic2_answer.png` | `D6_figures_1.py` | `answer` |
| 24 | D6.2 | `D6_topic2_wait.png` | `D6_figures_1.py` | `wait` |
| 25 | D6.2 | `D6_topic2_none.png` | `D6_figures_1.py` | `none` |
| 26 | D6.2 | `D6_topic2_order.png` | `D6_figures_1.py` | `order` |
| 27 | D6.2 | `D6_topic2_edge.png` | `D6_figures_1.py` | `edge` |
| 29 | D6.2 | `D6_topic2_people.png` | `D6_figures_1.py` | `people` |
| 30 | D6.3 | `D6_topic3_opener.png` | `D6_figures_2.py` | `opener3` |
| 32 | D6.3 | `D6_topic3_tree.png` | `D6_figures_2.py` | `tree` |
| 33 | D6.3 | `D6_topic3_walk.png` | `D6_figures_2.py` | `walk` |
| 35 | D6.3 | `D6_topic3_labels.png` | `D6_figures_2.py` | `labels` |
| 37 | D6.3 | `D6_topic3_result.png` | `D6_figures_2.py` | `result` |
| 38 | D6.3 | `D6_topic3_false.png` | `D6_figures_2.py` | `false` |
| 39 | D6.3 | `D6_topic3_sim.gif` | `D6_animations.py` | `sim` |
| 40 | D6.3 | `D6_topic3_scenes.png` | `D6_figures_2.py` | `scenes` |
| 41 | D6.3 | `D6_topic3_left.png` | `D6_figures_2.py` | `left` |
| 42 | D6.3 | `D6_topic3_cat_before.png` | `D6_figures_2.py` | `cat` |
| 43 | D6.3 | `D6_topic3_cat.png` | `D6_figures_2.py` | `cat` |
| 44 | D6.3 | `D6_topic3_same.png` | `D6_figures_2.py` | `same` |
| 46 | D6.4 | `D6_topic4_opener.png` | `D6_figures_2.py` | `opener4` |
| 47 | D6.4 | `D6_topic4_doors.png` | `D6_figures_2.py` | `doors` |
| 50 | D6.4 | `D6_topic4_limits.png` | `D6_figures_2.py` | `limits` |
| 52 | D6.4 | `D6_topic4_person.png` | `D6_figures_2.py` | `person` |
| 53 | D6.4 | `D6_topic4_hand_before.png` | `D6_figures_2.py` | `hand` |
| 54 | D6.4 | `D6_topic4_hand.gif` | `D6_animations.py` | `hand` |
| 55 | D6.4 | `D6_topic4_two_ways.png` | `D6_figures_2.py` | `two_ways` |
| 58 | D6.5 | `D6_topic5_opener.png` | `D6_figures_3.py` | `opener5` |
| 59 | D6.5 | `D6_topic5_loop.gif` | `D6_animations.py` | `loop` |
| 60 | D6.5 | `D6_topic5_message.png` | `D6_figures_3.py` | `message` |
| 61 | D6.5 | `D6_topic5_versions.png` | `D6_figures_3.py` | `versions` |
| 63 | D6.5 | `D6_topic5_kept.png` | `D6_figures_3.py` | `kept` |
| 64 | D6.5 | `D6_topic5_piles.png` | `D6_figures_3.py` | `piles` |
| 65 | D6.5 | `D6_topic5_cheat.png` | `D6_figures_3.py` | `cheat` |
| 67 | D6.6 | `D6_topic6_opener.png` | `D6_figures_3.py` | `opener6` |
| 68 | D6.6 | `D6_topic6_first.png` | `D6_figures_3.py` | `first` |
| 69 | D6.6 | `D6_topic6_kinds.png` | `D6_figures_3.py` | `kinds` |
| 70 | D6.6 | `D6_topic6_people.png` | `D6_figures_3.py` | `people6` |
| 71 | D6.6 | `D6_topic6_done.png` | `D6_figures_3.py` | `done` |
| 72 | D6.6 | `D6_topic6_cheat.png` | `D6_figures_3.py` | `cheat6` |
| 75 | Exercise | `D6_exercise_window.png` | `D6_panel_pictures.py` | `window` |
| 92 | D6.G2 | `D6_topic2_people.png` | `D6_figures_1.py` | `people` |
| 93 | D6.G3 | `D6_G3_halting.png` | `D6_figures_3.py` | `halting` |
| 95 | D6.G4 | `D6_G4_walls.png` | `D6_figures_3.py` | `walls` |
| 97 | D6.G5 | `D6_G5_contract.png` | `D6_figures_3.py` | `contract` |
| 99 | D6.G6 | `D6_G6_scenes.png` | `D6_figures_3.py` | `scenes6` |
| 101 | D6.G7 | `D6_G7_together.png` | `D6_figures_3.py` | `together` |
| 103 | D6.G8 | `D6_G8_monitor.png` | `D6_figures_3.py` | `monitor` |
| 105 | D6.G9 | `D6_G9_library.png` | `D6_figures_3.py` | `library` |
| 107 | D6.G10 | `D6_G10_graph.png` | `D6_figures_3.py` | `graph` |
| 108 | D6.G11 | `D6_G11_orders.png` | `D6_figures_3.py` | `orders` |

The four formulas `equations/D6_eq_*.png` are made by `D6_equations.py` (needs LaTeX). `D6_topic4_hand.png` and `D6_topic5_loop.png` are still pictures of two animations. `D6_exercise_panel_predict.png` is only in the book.
