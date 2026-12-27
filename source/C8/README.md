# Lecture C8: code for all figures and animations

- `C8_How_Sure_Is_Sure_Enough.pptx` (110 slides) is built by `node C8/C8_deck.js`
- Chapter of the book: `book/chapters/C8.tex`, pictures in `book/fig/C8/` (copies of the pictures below; of animations one still picture)
- Exercise: `webots_exercises/C8_left_or_right`

Run all scripts in the folder `source`. The drawing scripts use cairo and numpy. If Python does not find cairo on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. The scripts `C8_figures_1.py`, `C8_figures_2.py`, `C8_figures_deeper.py` and `C8_animations.py` draw everything, or only the parts that you name: `python C8/C8_figures_1.py topic3_lead topic3_fixed`.

## Where the numbers come from

| Script | What it does |
| --- | --- |
| `C8_model.py` | The evening in the museum, calculated exactly: rule of Bayes on the lead, average price, mistakes and looks of a rule, best rule by value iteration on beliefs, measures of risk |
| `C8_numbers.py` | All tables of C8.1 to C8.6 and of C8.G1 to C8.G7, C8.G11 and C8.G12. Writes `C8_numbers.json`. Parts: `museum where shortcuts wald lines search more sure wet guard`. The part `search` plays many simulated evenings and takes about four minutes |
| `C8_explore.py` | 100 random buildings, 300 random statues, and the way past the statue. Writes `C8_explore.json`. Parts: `buildings views coast` |
| `C8_webots_experiments.py` | Runs the experiments of the exercise in Webots through `tools/run_exercise.py` and writes `C8_webots_results.json` |
| `C8_code_on_slides.py` | Runs the program of slide 55 and the rule for `my_rule()` from the README of the exercise, also with a weak camera |
| `C8_draw.py` | Colours and drawing helpers of this lecture |

`C8_make_webots_world.py` writes the world of the exercise. `C8_webots_pictures.py` runs one evening and saves the camera pictures into a folder; the animation `evening` is made from this folder.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 | Opening | `C8_title_picture.jpg` | `C8_title_picture.py` | all |
| 3 | Opening | `C8_opening_job.png` | `C8_figures_1.py` | `opening_job` |
| 4 | Opening | `C8_opening_loop.png` | `C8_figures_1.py` | `opening_loop` |
| 6 | C8.1 | `C8_topic1_opener.png` | `C8_figures_1.py` | `topic1_opener` |
| 7 | C8.1 | `C8_topic1_scan.png` | `C8_figures_1.py` | `topic1_scan` |
| 8 | C8.1 | `C8_topic1_start.png` | `C8_figures_1.py` | `topic1_start` |
| 10 | C8.1 | `C8_topic1_count.png` | `C8_figures_1.py` | `topic1_count` |
| 11 | C8.1 | `C8_topic1_second.png` | `C8_figures_1.py` | `topic1_second` |
| 12 | C8.1 | `C8_topic1_lead.png` | `C8_figures_1.py` | `topic1_lead` |
| 13 | C8.1 | `C8_topic1_evening.gif` | `C8_animations.py` | `evening FOLDER` |
| 14 | C8.1 | `C8_topic1_same_answer.png` | `C8_figures_1.py` | `topic1_same_answer` |
| 15 | C8.2 | `C8_topic2_opener.png` | `C8_figures_1.py` | `topic2_opener` |
| 17 | C8.2 | `C8_topic2_expected.png` | `C8_figures_1.py` | `topic2_expected` |
| 19 | C8.2 | `C8_topic2_ask.png` | `C8_figures_1.py` | `topic2_ask` |
| 21 | C8.2 | `C8_topic2_unlikely.png` | `C8_figures_1.py` | `topic2_unlikely` |
| 22 | C8.2 | `C8_topic2_who.png` | `C8_figures_1.py` | `topic2_who` |
| 24 | C8.3 | `C8_topic3_opener.png` | `C8_figures_1.py` | `topic3_opener` |
| 25 | C8.3 | `C8_topic3_once.png` | `C8_figures_1.py` | `topic3_once` |
| 27 | C8.3 | `C8_topic3_nothing.png` | `C8_figures_1.py` | `topic3_nothing` |
| 29 | C8.3 | `C8_topic3_three.png` | `C8_figures_1.py` | `topic3_three` |
| 30 | C8.3 | `C8_topic3_lead.png` | `C8_figures_1.py` | `topic3_lead` |
| 31 | C8.3 | `C8_topic3_walks.gif` | `C8_animations.py` | `walks` |
| 32 | C8.3 | `C8_topic3_fixed.png` | `C8_figures_1.py` | `topic3_fixed` |
| 33 | C8.3 | `C8_topic3_dear.png` | `C8_figures_1.py` | `topic3_dear` |
| 34 | C8.3 | `C8_topic3_camera.png` | `C8_figures_1.py` | `topic3_camera` |
| 35 | C8.3 | `C8_topic3_hidden.png` | `C8_figures_1.py` | `topic3_hidden` |
| 36 | C8.4 | `C8_topic4_opener.png` | `C8_figures_2.py` | `topic4_opener` |
| 37 | C8.4 | `C8_topic4_wall.png` | `C8_figures_2.py` | `topic4_wall` |
| 38 | C8.4 | `C8_topic4_bits.png` | `C8_figures_2.py` | `topic4_bits` |
| 40 | C8.4 | `C8_topic4_mix.png` | `C8_figures_2.py` | `topic4_mix` |
| 41 | C8.4 | `C8_topic4_eight.png` | `C8_figures_2.py` | `topic4_eight` |
| 42 | C8.4 | `C8_topic4_help.png` | `C8_figures_2.py` | `topic4_help` |
| 43 | C8.4 | `C8_topic4_way.png` | `C8_figures_2.py` | `topic4_way` |
| 44 | C8.4 | `C8_topic4_views.png` | `C8_figures_2.py` | `topic4_views` |
| 45 | C8.4 | `C8_topic4_explore.gif` | `C8_animations.py` | `explore` |
| 46 | C8.4 | `C8_topic4_compare.png` | `C8_figures_2.py` | `topic4_compare` |
| 47 | C8.4 | `C8_topic4_enough.png` | `C8_figures_2.py` | `topic4_enough` |
| 48 | C8.5 | `C8_topic5_opener.png` | `C8_figures_2.py` | `topic5_opener` |
| 49 | C8.5 | `C8_topic5_list.png` | `C8_figures_2.py` | `topic5_list` |
| 50 | C8.5 | `C8_topic5_tree.png` | `C8_figures_2.py` | `topic5_tree` |
| 51 | C8.5 | `C8_topic5_grow.png` | `C8_figures_2.py` | `topic5_grow` |
| 52 | C8.5 | `C8_topic5_meet.png` | `C8_figures_2.py` | `topic5_meet` |
| 53 | C8.5 | `C8_topic5_ruler.png` | `C8_figures_2.py` | `topic5_ruler` |
| 54 | C8.5 | `C8_topic5_borders.gif` | `C8_animations.py` | `borders` |
| 56 | C8.5 | `C8_topic5_closed.png` | `C8_figures_2.py` | `topic5_closed` |
| 57 | C8.5 | `C8_topic5_closed_answer.png` | `C8_figures_2.py` | `topic5_closed_answer` |
| 59 | C8.5 | `C8_topic5_bt.png` | `C8_figures_2.py` | `topic5_bt` |
| 60 | C8.6 | `C8_topic6_opener.png` | `C8_figures_2.py` | `topic6_opener` |
| 61 | C8.6 | `C8_topic6_map.png` | `C8_figures_2.py` | `topic6_map` |
| 62 | C8.6 | `C8_topic6_guard.png` | `C8_figures_2.py` | `topic6_guard` |
| 65 | C8.6 | `C8_topic6_same.png` | `C8_figures_2.py` | `topic6_same` |
| 66 | C8.6 | `C8_topic6_calibration.png` | `C8_figures_2.py` | `topic6_calibration` |
| 67 | C8.6 | `C8_topic6_search.png` | `C8_figures_2.py` | `topic6_search` |
| 69 | Exercise | `C8_exercise_panel_predict.png` | `C8_panel_pictures.py` | all |
| 70 | Exercise | `C8_exercise_panel_map.png`, `C8_exercise_panel_curve.png` | `C8_panel_pictures.py` | all |
| 87 | C8.G1 | `C8_G1_deadline.png` | `C8_figures_deeper.py` | `G1_deadline` |
| 89 | C8.G2 | `C8_G2_lines.png` | `C8_figures_deeper.py` | `G2_lines` |
| 92 | C8.G3 | `C8_G3_wald.png` | `C8_figures_deeper.py` | `G3_wald` |
| 93 | C8.G4 | `C8_G4_gain.png` | `C8_figures_deeper.py` | `G4_gain` |
| 100 | C8.G7 | `C8_G7_samples.png` | `C8_figures_deeper.py` | `G7_samples` |
| 104 | C8.G9 | `C8_G9_views.png` | `C8_figures_deeper.py` | `G9_views` |
| 105 | C8.G10 | `C8_G10_width.png` | `C8_figures_deeper.py` | `G10_width` |
| 107 | C8.G11 | `C8_G11_risk.png` | `C8_figures_deeper.py` | `G11_risk` |
| 109 | C8.G12 | `C8_G12_equal.png` | `C8_figures_deeper.py` | `G12_equal` |

The formulas `equations/C8_eq_*.png` are made by `C8_equations.py` (needs LaTeX). The pictures `C8_exercise_panel_run.png` and `C8_exercise_panel_results.png` are not on a slide.
