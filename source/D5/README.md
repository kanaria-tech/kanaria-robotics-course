# Lecture D5: code for all figures and animations

- `D5_How_Does_a_Robot_Keep_Learning_at_Work.pptx` (109 slides) is built by `node D5/D5_deck.js`
- Chapter of the book: `book/chapters/D5.tex`, pictures in `book/fig/D5/` (copies of the pictures below; of animations one still picture; `hero.jpg` is made by `D5_title_picture.py`)
- Exercise: `webots_exercises/D5_first_year_at_work` (Python and a browser, no Webots)

Run all scripts in the folder `source`. The drawing scripts use cairo and numpy. If Python does not find cairo on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. `D5_figures_1.py`, `_2.py`, `_3.py` and `D5_animations.py` draw everything, or only the parts that you name: `.venv/bin/python D5/D5_figures_2.py mix when`. The title picture also needs MuJoCo.

## Where the numbers come from

| Script | What it does |
| --- | --- |
| `D5_exercise_many_years.py` | Runs the program of the exercise for 32 kinds of year with 30 robots each, and writes `D5_exercise_many_years.json`. All numbers about a whole year come from here |
| `D5_world.py` | The same world and the same training with numpy, many networks at once. Compared with the program of the exercise |
| `D5_numbers.py` | All other numbers: changes, signals, limits and sums, choices of examples, forgetting and remedies, exams, shadow mode, fleets, federated averaging, loops. Writes `D5_numbers.json`. It runs everything, or only the parts that you name |
| `D5_exercise_runs.py`, `D5_test_panel.py` | Start the exercise without a window, run its experiments through the control panel, and compare |
| `D5_panel_pictures.py` | Photographs the control panel without a window |
| `D5_draw.py` | Colours and drawing helpers of this lecture |

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 3 | Opening | `D5_opening_job.png` | `D5_figures_1.py` | `job` |
| 4 | Opening | `D5_opening_year.gif` | `D5_animations.py` | `year` |
| 6 | D5.1 | `D5_topic1_opener.png` | `D5_figures_1.py` | `opener1` |
| 7 | D5.1 | `D5_topic1_four.png` | `D5_figures_1.py` | `four` |
| 8 | D5.1 | `D5_topic1_result.png` | `D5_figures_1.py` | `result` |
| 9 | D5.1 | `D5_topic1_errors.png` | `D5_figures_1.py` | `errors` |
| 11 | D5.1 | `D5_topic1_wheel.png` | `D5_figures_1.py` | `wheel` |
| 12 | D5.1 | `D5_topic1_time.png` | `D5_figures_1.py` | `time` |
| 13 | D5.1 | `D5_topic1_fading.png` | `D5_figures_1.py` | `fading` |
| 16 | D5.2 | `D5_topic2_opener.png` | `D5_figures_1.py` | `opener2` |
| 19 | D5.2 | `D5_topic2_table.png` | `D5_figures_1.py` | `table` |
| 20 | D5.2 | `D5_topic2_limits.png` | `D5_figures_1.py` | `limits` |
| 21 | D5.2 | `D5_topic2_tradeoff.png` | `D5_figures_1.py` | `tradeoff` |
| 22 | D5.2 | `D5_topic2_sum.gif` | `D5_animations.py` | `sum` |
| 23 | D5.2 | `D5_topic2_reference.png` | `D5_figures_1.py` | `reference` |
| 25 | D5.3 | `D5_topic3_opener.png` | `D5_figures_2.py` | `opener3` |
| 26 | D5.3 | `D5_topic3_free.png` | `D5_figures_2.py` | `free` |
| 28 | D5.3 | `D5_topic3_forty.png` | `D5_figures_2.py` | `forty` |
| 29 | D5.3 | `D5_topic3_loop.png` | `D5_figures_2.py` | `loop` |
| 31 | D5.3 | `D5_topic3_takeover.png` | `D5_figures_2.py` | `takeover` |
| 33 | D5.3 | `D5_topic3_entry.png` | `D5_figures_2.py` | `entry` |
| 34 | D5.3 | `D5_topic3_people.png` | `D5_figures_2.py` | `people` |
| 36 | D5.4 | `D5_topic4_opener.png` | `D5_figures_2.py` | `opener4` |
| 37 | D5.4 | `D5_topic4_forget.gif` | `D5_animations.py` | `forget` |
| 38 | D5.4 | `D5_topic4_shared.png` | `D5_figures_2.py` | `shared` |
| 39 | D5.4 | `D5_topic4_mix.png` | `D5_figures_2.py` | `mix` |
| 41 | D5.4 | `D5_topic4_wrong.png` | `D5_figures_2.py` | `wrong` |
| 43 | D5.4 | `D5_topic4_five.png` | `D5_figures_2.py` | `five` |
| 45 | D5.4 | `D5_topic4_when.png` | `D5_figures_2.py` | `when` |
| 46 | D5.5 | `D5_topic5_opener.png` | `D5_figures_2.py` | `opener5` |
| 47 | D5.5 | `D5_topic5_flips.png` | `D5_figures_2.py` | `flips` |
| 48 | D5.5 | `D5_topic5_exams.png` | `D5_figures_2.py` | `exams` |
| 51 | D5.5 | `D5_topic5_size.png` | `D5_figures_2.py` | `size` |
| 52 | D5.5 | `D5_topic5_shadow.gif` | `D5_animations.py` | `shadow` |
| 54 | D5.5 | `D5_topic5_recorded.png` | `D5_figures_2.py` | `recorded` |
| 55 | D5.5 | `D5_topic5_amazon.png` | `D5_figures_2.py` | `amazon` |
| 56 | D5.5 | `D5_topic5_stairs.png` | `D5_figures_2.py` | `stairs` |
| 57 | D5.6 | `D5_topic6_opener.png` | `D5_figures_2.py` | `opener6` |
| 60 | D5.6 | `D5_topic6_fleet.png` | `D5_figures_2.py` | `fleet` |
| 62 | D5.6 | `D5_topic6_ten.png` | `D5_figures_2.py` | `ten` |
| 63 | D5.6 | `D5_topic6_steps.gif` | `D5_animations.py` | `steps` |
| 64 | D5.6 | `D5_G7_scheme.png` | `D5_figures_3.py` | `scheme` |
| 67 | D5.6 | `D5_topic6_circle.png` | `D5_figures_2.py` | `circle` |
| 68 | Exercise | `D5_exercise_panel_year.png` | `D5_panel_pictures.py` | all |
| 85 | D5.G1 | `D5_G1_worlds.png` | `D5_figures_3.py` | `worlds` |
| 87 | D5.G2 | `D5_G2_chain.png` | `D5_figures_3.py` | `chain` |
| 88 | D5.G2 | `D5_G2_curves.png` | `D5_figures_3.py` | `curves` |
| 89 | D5.G2 | `D5_G2_weights.png` | `D5_figures_3.py` | `weights` |
| 91 | D5.G3 | `D5_G3_scores.png` | `D5_figures_3.py` | `scores` |
| 94 | D5.G4 | `D5_G4_map.png` | `D5_figures_3.py` | `map` |
| 100 | D5.G6 | `D5_G6_path.png` | `D5_figures_3.py` | `path` |
| 103 | D5.G7 | `D5_G7_curve.png` | `D5_figures_3.py` | `fed` |
| 106 | D5.G8 | `D5_G8_ways.png` | `D5_figures_3.py` | `ways` |
| 108 | D5.G10 | `D5_G10_offset.png` | `D5_figures_3.py` | `offset` |

The 14 formulas `equations/D5_eq_*.png` are made by `D5_equations.py` (needs LaTeX). The title picture is made by `D5_title_picture.py`. The other pictures `D5_exercise_panel_*.png` are not on a slide; the chapter shows two of them.
