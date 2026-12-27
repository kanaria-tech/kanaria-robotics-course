# Lecture C0: code for all figures and animations

- `C0_Can_You_See_It_Without_a_Network.pptx` (106 slides) is built by `node C0/C0_deck.js`
- Chapter of the book: `book/chapters/C0.tex`, pictures in `book/fig/C0/`: copies of the pictures below, of animations one still picture, and two pictures drawn for the book; all made by `C0_book_pictures.py`. `hero.jpg` is made by `C0_title_picture.py`
- Exercise: `webots_exercises/C0_good_biscuits` (Webots, Python and a browser)

Run all scripts in the folder `source`. The drawing scripts use cairo, numpy and OpenCV. If Python does not find cairo on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. `C0_figures_1.py`, `_2.py`, `_3.py` and `C0_animations.py` draw everything, or only the parts that you name: `.venv/bin/python C0/C0_figures_2.py topic3_clean topic5_cost`. The title picture also needs MuJoCo.

Order for a new copy of the course: `C0_record_pictures.py`, `C0_webots_pictures.py` (also with the name `film`), `C0_panel_pictures.py`, `C0_numbers.py`, `C0_methods.py`, `C0_deeper.py`, `C0_network.py`, then the drawing scripts. The recordings in `recordings/C0/` are not stored in git. The first three scripts start Webots without a window.

## Where the numbers come from

| Script | What it does |
| --- | --- |
| `C0_make_webots_world.py` | Writes the world of the exercise and draws the biscuits and the belt |
| `C0_record_pictures.py` | Takes the camera pictures of 40 shifts in a hidden Webots, once in each light. Also sad biscuits and a steel nut, which are not in the exercise |
| `C0_offline.py` | The exercise without Webots: the same program parts with the recorded pictures. For all 31 runs of the panel it was compared with Webots, and the numbers were the same |
| `C0_numbers.py` | All numbers about the pictures and the settings of the exercise. Writes `C0_numbers.json` |
| `C0_methods.py` | The other methods (votes for lines and circles, thresholds for neighbourhoods, edges, templates, an edge finer than a pixel), written out with numpy. Writes `C0_methods.json` |
| `C0_deeper.py` | Numbers for Go deeper. Writes `C0_deeper.json` |
| `C0_network.py` | The small network against the rules. Needs PyTorch in an environment of its own, about 40 minutes. Writes `C0_network.json` |
| `C0_webots_pictures.py` | Photos and the film from a hidden Webots |
| `C0_panel_pictures.py` | Photographs the window of Webots and the control panel without a window in front |
| `C0_draw.py` | Colours and drawing helpers of this lecture |

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 3 | Opening | `C0_opening_job.png` | `C0_figures_1.py` | `opening_job` |
| 4 | Opening | `C0_opening_steps.gif` | `C0_animations.py` | `opening_steps` |
| 6 | C0.1 | `C0_topic1_opener.png` | `C0_figures_1.py` | `topic1_opener` |
| 7 | C0.1 | `C0_topic1_table.png` | `C0_figures_1.py` | `topic1_table` |
| 8 | C0.1 | `C0_topic1_rgb.png` | `C0_figures_1.py` | `topic1_rgb` |
| 9 | C0.1 | `C0_topic1_fill.gif` | `C0_animations.py` | `topic1_fill` |
| 11 | C0.1 | `C0_topic1_hidden.png` | `C0_figures_1.py` | `topic1_hidden` |
| 12 | C0.1 | `C0_topic1_exposure.png` | `C0_figures_1.py` | `topic1_exposure` |
| 13 | C0.1 | `C0_topic1_full.png` | `C0_figures_1.py` | `topic1_full` |
| 14 | C0.1 | `C0_topic1_sun.png` | `C0_figures_1.py` | `topic1_sun` |
| 15 | C0.1 | `C0_topic1_lights.png` | `C0_figures_1.py` | `topic1_lights` |
| 17 | C0.2 | `C0_topic2_opener.png` | `C0_figures_1.py` | `topic2_opener` |
| 18 | C0.2 | `C0_topic2_threshold.gif` | `C0_animations.py` | `topic2_threshold` |
| 20 | C0.2 | `C0_topic2_three.png` | `C0_figures_1.py` | `topic2_three` |
| 21 | C0.2 | `C0_topic2_otsu.png` | `C0_figures_1.py` | `topic2_otsu` |
| 22 | C0.2 | `C0_topic2_nothing.png` | `C0_figures_1.py` | `topic2_nothing` |
| 23 | C0.2 | `C0_topic2_colour.png` | `C0_figures_1.py` | `topic2_colour` |
| 24 | C0.2 | `C0_topic2_hsv.png` | `C0_figures_1.py` | `topic2_hsv` |
| 25 | C0.2 | `C0_topic2_sun.png` | `C0_figures_1.py` | `topic2_sun` |
| 26 | C0.2 | `C0_topic2_local.png` | `C0_figures_1.py` | `topic2_local` |
| 27 | C0.2 | `C0_topic2_difference.png` | `C0_figures_1.py` | `topic2_difference` |
| 29 | C0.3 | `C0_topic3_opener.png` | `C0_figures_2.py` | `topic3_opener` |
| 30 | C0.3 | `C0_topic3_noise.png` | `C0_figures_2.py` | `topic3_noise` |
| 31 | C0.3 | `C0_topic3_nine.png` | `C0_figures_2.py` | `topic3_nine` |
| 32 | C0.3 | `C0_topic3_edge.png` | `C0_figures_2.py` | `topic3_edge` |
| 33 | C0.3 | `C0_topic3_open.gif` | `C0_animations.py` | `topic3_open` |
| 34 | C0.3 | `C0_topic3_close.gif` | `C0_animations.py` | `topic3_close` |
| 36 | C0.3 | `C0_topic3_clean.png` | `C0_figures_2.py` | `topic3_clean` |
| 37 | C0.3 | `C0_topic3_label.gif` | `C0_animations.py` | `topic3_label` |
| 38 | C0.3 | `C0_topic3_crumbs.png` | `C0_figures_2.py` | `topic3_crumbs` |
| 39 | C0.4 | `C0_topic4_opener.png` | `C0_figures_2.py` | `topic4_opener` |
| 40 | C0.4 | `C0_topic4_numbers.png` | `C0_figures_2.py` | `topic4_numbers` |
| 41 | C0.4 | `C0_topic4_middle.png` | `C0_figures_2.py` | `topic4_middle` |
| 42 | C0.4 | `C0_topic4_direction.png` | `C0_figures_2.py` | `topic4_direction` |
| 43 | C0.4 | `C0_topic4_round.png` | `C0_figures_2.py` | `topic4_round` |
| 45 | C0.4 | `C0_topic4_full.png` | `C0_figures_2.py` | `topic4_full` |
| 46 | C0.4 | `C0_topic4_edges.png` | `C0_figures_2.py` | `topic4_edges` |
| 47 | C0.4 | `C0_topic4_gauge.gif` | `C0_animations.py` | `topic4_gauge` |
| 48 | C0.4 | `C0_topic4_circle.png` | `C0_figures_2.py` | `topic4_circle` |
| 50 | C0.5 | `C0_topic5_opener.png` | `C0_figures_2.py` | `topic5_opener` |
| 51 | C0.5 | `C0_topic5_scale.png` | `C0_figures_2.py` | `topic5_scale` |
| 52 | C0.5 | `C0_topic5_height.png` | `C0_figures_2.py` | `topic5_height` |
| 53 | C0.5 | `C0_topic5_subpixel.png` | `C0_figures_2.py` | `topic5_subpixel` |
| 54 | C0.5 | `C0_topic5_thirty.png` | `C0_figures_2.py` | `topic5_thirty` |
| 55 | C0.5 | `C0_topic5_slide.gif` | `C0_animations.py` | `topic5_slide` |
| 57 | C0.5 | `C0_topic5_limit.png` | `C0_figures_2.py` | `topic5_limit` |
| 58 | C0.5 | `C0_topic5_cost.png` | `C0_figures_2.py` | `topic5_cost` |
| 59 | C0.5 | `C0_topic5_shifts.png` | `C0_figures_2.py` | `topic5_shifts` |
| 61 | C0.6 | `C0_topic6_opener.png` | `C0_figures_3.py` | `topic6_opener` |
| 63 | C0.6 | `C0_topic6_examples.png` | `C0_figures_3.py` | `topic6_examples` |
| 64 | C0.6 | `C0_topic6_sun.png` | `C0_figures_3.py` | `topic6_sun` |
| 65 | C0.6 | `C0_topic6_wish.png` | `C0_figures_3.py` | `topic6_wish` |
| 66 | C0.6 | `C0_topic6_nut.png` | `C0_figures_3.py` | `topic6_nut` |
| 67 | C0.6 | `C0_topic6_both.png` | `C0_figures_3.py` | `topic6_both` |
| 70 | Exercise | `C0_exercise_world.png` | `C0_figures_3.py` | `exercise_world` |
| 71 | Exercise | `C0_exercise_board.png` | cut from a photo of the Webots window (`C0_panel_pictures.py`), the blue frame of the window part painted over | by hand |
| 72 | Exercise | `C0_exercise_panel_predict.png` | `C0_panel_pictures.py` | all |
| 75 | Exercise | `C0_exercise_film.gif` | `C0_animations.py` | `exercise_film` |
| 90 | C0.G1 | `C0_G1_weights.png` | `C0_figures_3.py` | `G1_weights` |
| 92 | C0.G2 | `C0_G2_variance.png` | `C0_figures_3.py` | `G2_variance` |
| 93 | C0.G2 | `C0_G2_share.png` | `C0_figures_3.py` | `G2_share` |
| 94 | C0.G3 | `C0_G3_stages.png` | `C0_figures_3.py` | `G3_stages` |
| 96 | C0.G4 | `C0_G4_distance.png` | `C0_figures_3.py` | `G4_distance` |
| 97 | C0.G5 | `C0_G5_moments.png` | `C0_figures_3.py` | `G5_moments` |
| 98 | C0.G6 | `C0_G6_votes.png` | `C0_figures_3.py` | `G6_votes` |
| 99 | C0.G6 | `C0_G6_circles.png` | `C0_figures_3.py` | `G6_circles` |
| 100 | C0.G7 | `C0_G7_template.png` | `C0_figures_3.py` | `G7_template` |
| 101 | C0.G8 | `C0_G8_hue.png` | `C0_figures_3.py` | `G8_hue` |
| 102 | C0.G9 | `C0_G9_lens.png` | `C0_figures_3.py` | `G9_lens` |
| 103 | C0.G9 | `C0_G9_smear.png` | `C0_figures_3.py` | `G9_smear` |
| 104 | C0.G10 | `C0_G10_guard.png` | `C0_figures_3.py` | `G10_guard` |
| 106 | C0.G11 | `C0_G11_scratch.png` | `C0_figures_3.py` | `G11_scratch` |

The 20 formulas `equations/C0_eq_*.png` are made by `C0_equations.py` (needs LaTeX); `C0_eq_g5_spread.png` is not on a slide. The title picture is made by `C0_title_picture.py`. Not on a slide: `C0_exercise_window.png` (the whole window), `C0_exercise_panel_histogram.png` (in the chapter) and `C0_exercise_panel_map.png`.
