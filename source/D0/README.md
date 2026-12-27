# Lecture D0: code for all figures and animations

- `D0_How_Does_a_Robot_Learn_Anything.pptx` (111 slides) is built by `node D0/D0_deck.js`
- Chapter of the book: `book/chapters/D0.tex`, pictures in `book/fig/D0/` (copies of the pictures below; of animations one still picture; `D0_animations_2d.py back` writes `topic3_back.png` itself)
- Exercise: `webots_exercises/D0_sixteen_pixels` (Python and a browser, no Webots)

Run all scripts in the folder `source`. The drawing scripts use cairo and numpy. If Python does not find cairo on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. `D0_figures_2d.py` and `D0_animations_2d.py` draw everything, or only the parts that you name: `python D0/D0_figures_2d.py ruler blue`.

## Where the numbers come from

| Script | What it does |
| --- | --- |
| `D0_exercise_many_starts.py` | Trains with the program of the exercise, 30 random starts for each setting, and writes `D0_exercise_many_starts.json`. All numbers of the experiments come from here |
| `D0_world.py` | The same world and the same training with numpy, many networks at once. Compared with the program of the exercise |
| `D0_numbers.py` | All other numbers: two knobs, learning rates, 300 starts, leaks, filters, attention, double descent, calibration. Writes `D0_numbers.json` |
| `D0_exercise_runs.py`, `D0_test_panel.py` | Start the exercise without a window, run its experiments through the control panel, and compare |
| `D0_draw.py` | Colours and drawing helpers of this lecture |

`intermediate/net_four_1.npy` holds the weights of the network that is drawn on the slides of D0.4 and D0.5.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 3 | Opening | `D0_opening_job.png` | `D0_figures_2d.py` | `job` |
| 4 | Opening | `D0_opening_learning.gif` | `D0_animations_2d.py` | `learning` |
| 6 | D0.1 | `D0_topic1_opener.png` | `D0_figures_2d.py` | `openers` |
| 8 | D0.1 | `D0_topic1_rule.png` | `D0_figures_2d.py` | `rule` |
| 10 | D0.1 | `D0_topic1_examples.png` | `D0_figures_2d.py` | `examples` |
| 11 | D0.1 | `D0_topic1_nearest.png` | `D0_figures_2d.py` | `nearest` |
| 14 | D0.1 | `D0_topic1_knobs.gif` | `D0_animations_2d.py` | `knobs` |
| 15 | D0.1 | `D0_topic1_loop.png` | `D0_figures_2d.py` | `loop` |
| 17 | D0.1 | `D0_topic1_outside.png` | `D0_figures_2d.py` | `outside` |
| 18 | D0.2 | `D0_topic2_opener.png` | `D0_figures_2d.py` | `openers` |
| 19 | D0.2 | `D0_topic2_errors.png` | `D0_figures_2d.py` | `errors` |
| 20 | D0.2 | `D0_topic2_cancel.png` | `D0_figures_2d.py` | `cancel` |
| 23 | D0.2 | `D0_topic2_squares.png` | `D0_figures_2d.py` | `squares` |
| 24 | D0.2 | `D0_topic2_outlier.png` | `D0_figures_2d.py` | `outlier` |
| 25 | D0.2 | `D0_topic2_valley.png` | `D0_figures_2d.py` | `valley` |
| 26 | D0.3 | `D0_topic3_opener.png` | `D0_figures_2d.py` | `openers` |
| 27 | D0.3 | `D0_topic3_nudge.png` | `D0_figures_2d.py` | `nudge` |
| 28 | D0.3 | `D0_topic3_slope.png` | `D0_figures_2d.py` | `slope` |
| 31 | D0.3 | `D0_topic3_step.png` | `D0_figures_2d.py` | `step` |
| 32 | D0.3 | `D0_topic3_way_down.gif` | `D0_animations_2d.py` | `way` |
| 34 | D0.3 | `D0_topic3_rates.png` | `D0_figures_2d.py` | `rates` |
| 35 | D0.3 | `D0_topic3_batch.png` | `D0_figures_2d.py` | `batch` |
| 37 | D0.4 | `D0_topic4_opener.png` | `D0_figures_2d.py` | `openers` |
| 38 | D0.4 | `D0_topic4_neuron.png` | `D0_figures_2d.py` | `neuron` |
| 39 | D0.4 | `D0_topic4_edge.gif` | `D0_animations_2d.py` | `edge` |
| 40 | D0.4 | `D0_topic4_straight.png` | `D0_figures_2d.py` | `straight` |
| 41 | D0.4 | `D0_topic4_corners.png` | `D0_figures_2d.py` | `corners` |
| 42 | D0.4 | `D0_topic4_network.png` | `D0_figures_2d.py` | `network` |
| 44 | D0.4 | `D0_topic3_back.gif` | `D0_animations_2d.py` | `back` |
| 45 | D0.4 | `D0_topic3_starts.png` | `D0_figures_2d.py` | `starts` |
| 47 | D0.4 | `D0_topic4_history.png` | `D0_figures_2d.py` | `history` |
| 48 | D0.5 | `D0_topic5_opener.png` | `D0_figures_2d.py` | `openers` |
| 49 | D0.5 | `D0_topic5_48_numbers.png` | `D0_figures_2d.py` | `numbers48` |
| 50 | D0.5 | `D0_topic5_weights.gif` | `D0_animations_2d.py` | `weights` |
| 51 | D0.5 | `D0_topic5_ruler.png` | `D0_figures_2d.py` | `ruler` |
| 52 | D0.5 | `D0_topic5_sum.png` | `D0_figures_2d.py` | `sum` |
| 53 | D0.5 | `D0_topic5_blue_question.png` | `D0_figures_2d.py` | `blue` |
| 54 | D0.5 | `D0_topic5_blue.png` | `D0_figures_2d.py` | `blue` |
| 55 | D0.5 | `D0_topic5_colours.png` | `D0_figures_2d.py` | `colours` |
| 56 | D0.5 | `D0_topic5_neurons.png` | `D0_figures_2d.py` | `neurons` |
| 57 | D0.5 | `D0_topic5_hand.png` | `D0_figures_2d.py` | `hand` |
| 58 | D0.5 | `D0_topic5_threshold.png` | `D0_figures_2d.py` | `threshold` |
| 59 | D0.5 | `D0_topic5_filter.gif` | `D0_animations_2d.py` | `filter` |
| 60 | D0.5 | `D0_topic5_filter_bars.png` | `D0_figures_2d.py` | `filter_bars` |
| 61 | D0.5 | `D0_topic5_sizes.png` | `D0_figures_2d.py` | `sizes` |
| 62 | D0.6 | `D0_topic6_opener.png` | `D0_figures_2d.py` | `openers` |
| 64 | D0.6 | `D0_topic6_by_heart.png` | `D0_figures_2d.py` | `by_heart` |
| 65 | D0.6 | `D0_topic6_examples.png` | `D0_figures_2d.py` | `gap` |
| 66 | D0.6 | `D0_topic6_boxes.png` | `D0_figures_2d.py` | `boxes` |
| 68 | D0.6 | `D0_topic6_shortcut.png` | `D0_figures_2d.py` | `shortcut` |
| 69 | D0.6 | `D0_topic6_left_half.png` | `D0_figures_2d.py` | `left` |
| 70 | D0.6 | `D0_topic6_variety.png` | `D0_figures_2d.py` | `variety` |
| 71 | D0.6 | `D0_topic6_films.png` | `D0_figures_2d.py` | `films` |
| 74 | Exercise | `D0_exercise_panel_cup.png` | `D0_panel_pictures.py` | all |
| 90 | D0.G1 | `D0_G1_logistic.png` | `D0_figures_2d.py` | `logistic` |
| 91 | D0.G1 | `D0_G1_softmax.png` | `D0_figures_2d.py` | `softmax` |
| 93 | D0.G2 | `D0_G2_losses.png` | `D0_figures_2d.py` | `losses` |
| 95 | D0.G3 | `D0_G3_valleys.png` | `D0_figures_2d.py` | `valleys` |
| 97 | D0.G3 | `D0_G3_rates.png` | `D0_figures_2d.py` | `g3rates` |
| 98 | D0.G4 | `D0_G4_forward.png` | `D0_figures_2d.py` | `small` |
| 99 | D0.G4 | `D0_G4_backward.png` | `D0_figures_2d.py` | `small` |
| 101 | D0.G5 | `D0_G5_shift.png` | `D0_figures_2d.py` | `shift` |
| 103 | D0.G6 | `D0_G6_attention.png` | `D0_figures_2d.py` | `attention` |
| 105 | D0.G6 | `D0_G6_sequence.png` | `D0_figures_2d.py` | `sequence` |
| 108 | D0.G7 | `D0_G7_double.png` | `D0_figures_2d.py` | `double` |
| 110 | D0.G8 | `D0_G8_calibration.png` | `D0_figures_2d.py` | `calibration` |

The 27 formulas `equations/D0_eq_*.png` are made by `D0_equations.py` (needs LaTeX). The pictures `D0_exercise_panel_inside.png`, `_predict`, `_results` and `_run` are not on a slide; `_run` is in the chapter.
