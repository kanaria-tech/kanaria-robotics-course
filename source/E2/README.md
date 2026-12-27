# Lecture E2: code for all figures and animations

- **E2**: `E2_Who_Goes_First.pptx` (123 slides, 31 of them Go deeper) is built by `E2/E2_deck.js`
- Exercise: `webots_exercises/E2_after_you`

File names: older files have a slide number in their name (`E2_slide14_topic2_name.gif`), which belongs to an earlier version of the deck. New files have none (`E2_topic2_name.gif`), because slides move.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 |  | `E2_title_picture.jpg` | `E2_title_picture_and_opener_animations.py` | `hero` |
| 3 | Opening | `E2_slide03_opening_two.gif` | `E2_animations_space_and_prediction.py` | `two` |
| 4 | Opening | `E2_slide04_opening_day1.png` | `E2_title_picture_and_opener_animations.py` | `day` |
| 4 | Opening | `E2_slide04_opening_day2.png` | `E2_title_picture_and_opener_animations.py` | `day` |
| 4 | Opening | `E2_slide04_opening_day3.png` | `E2_title_picture_and_opener_animations.py` | `day` |
| 4 | Opening | `E2_slide04_opening_day4.png` | `E2_title_picture_and_opener_animations.py` | `day` |
| 4 | Opening | `E2_slide04_opening_day5.png` | `E2_title_picture_and_opener_animations.py` | `day` |
| 4 | Opening | `E2_slide04_opening_day6.png` | `E2_title_picture_and_opener_animations.py` | `day` |
| 6 | E2.1 | `E2_slide05_topic1_opener.gif` | `E2_title_picture_and_opener_animations.py` | `op1` |
| 7 | E2.1 | `E2_slide06_topic1_hall.png` | `E2_title_picture_and_opener_animations.py` | `hall` |
| 9 | E2.1 | `E2_slide07_topic1_zone.gif` | `E2_animations_space_and_prediction.py` | `zone` |
| 10 | E2.1 | `E2_slide08_topic1_legible.gif` | `E2_animations_space_and_prediction.py` | `legible` |
| 16 | E2.2 | `E2_slide13_topic2_opener.gif` | `E2_title_picture_and_opener_animations.py` | `op2` |
| 18 | E2.2 | `E2_topic2_discomfort.png` | `E2_figures_december.py` | `discomfort` |
| 19 | E2.2 | `E2_topic2_lanes_question.png` | `E2_figures_december.py` | `lanes` |
| 20 | E2.2 | `E2_topic2_lanes_result.png` | `E2_figures_december.py` | `lanes` |
| 21 | E2.2 | `E2_slide16_topic2_predict.gif` | `E2_animations_space_and_prediction.py` | `predict` |
| 23 | E2.2 | `E2_slide18_topic2_dance.gif` | `E2_animations_space_and_prediction.py` | `dance` |
| 24 | E2.2 | `E2_topic2_freeze.gif` | `E2_animations_handover_and_understanding.py` | `freeze` |
| 26 | E2.2 | `E2_topic2_people_react.gif` | `E2_figures_december.py` | `react` |
| 27 | E2.2 | `E2_slide20_topic2_six.png` | `E2_animations_handover_and_understanding.py` | `six` |
| 30 | E2.2 | `E2_slide22_topic2_table.gif` | `E2_animations_handover_and_understanding.py` | `table` |
| 31 | E2.2 | `E2_slide23_topic2_hand.gif` | `E2_animations_handover_and_understanding.py` | `hand` |
| 32 | E2.3 | `E2_slide24_topic3_opener.gif` | `E2_title_picture_and_opener_animations.py` | `op3` |
| 36 | E2.3 | `E2_slide27_topic3_turn.gif` | `E2_animations_handover_and_understanding.py` | `turn` |
| 39 | E2.3 | `E2_slide28_topic3_point.gif` | `E2_animations_handover_and_understanding.py` | `point` |
| 45 | E2.4 | `E2_slide31_topic4_opener.gif` | `E2_title_picture_and_opener_animations.py` | `op4` |
| 47 | E2.4 | `E2_slide33_topic4_blend.gif` | `E2_animations_teleoperation_and_assistance.py` | `blend` |
| 49 | E2.4 | `E2_slide34_topic4_goal.gif` | `E2_animations_teleoperation_and_assistance.py` | `goal` |
| 51 | E2.4 | `E2_slide35_topic4_delay.gif` | `E2_animations_teleoperation_and_assistance.py` | `delay` |
| 54 | E2.5 | `E2_slide38_topic5_opener.gif` | `E2_title_picture_and_opener_animations.py` | `op5` |
| 57 | E2.5 | `E2_topic5_arm_seven.png` | `E2_figures_december.py` | `seven` |
| 59 | E2.5 | `E2_slide41_topic5_rehab.gif` | `E2_animations_teleoperation_and_assistance.py` | `rehab` |
| 61 | E2.6 | `E2_slide47_topic6_opener.gif` | `E2_title_picture_and_opener_animations.py` | `op6` |
| 68 | E2.6 | `E2_topic6_pairs.png` | `E2_figures_december.py` | `pairs` |
| 69 | E2.6 | `E2_slide52_topic6_perm.gif` | `E2_animations_teleoperation_and_assistance.py` | `perm` |
| 74 | Exercise and end | `E2_simulation_two_carts.gif` | `E2_webots_recording.py` | all |
| 98 | Go deeper | `E2_slide17_topic2_vo.gif` | `E2_animations_space_and_prediction.py` | `vo` |
| 106 | Go deeper | `E2_slide25_topic3_wer.gif` | `E2_animations_handover_and_understanding.py` | `wer` |
| 115 | Go deeper | `E2_slide37_topic4_wall.gif` | `E2_animations_teleoperation_and_assistance.py` | `wall` |
| 93 to 118 | Go deeper | `equations/E2_eq_*.png` (16 files) | `E2_equations.py` | all |

Figures of the book chapter: `E2_book_figures.py` takes single frames of these animations and draws the charts again for paper (`book/fig/E2/`).

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib
.venv/bin/python E2/E2_figures_december.py pairs react
```

Not used by the deck any more, kept for lecture E7 (see `work/handover_E7_from_E2.md`): `E2_slide42_topic5_exo.gif`, `E2_slide43_topic5_scale.gif`, `E2_slide44_topic5_pivot.gif`, `E2_slide39_topic5_job2.png`, `E2_slide39_topic5_job3.png`. `E2_slide40_topic5_arm.png` is the base of `E2_topic5_arm_seven.png`. From the first edition: `E2_slide15_topic2_rows.png`, `E2_slide19_topic2_freeze.gif`, `E2_slide36_topic4_fan.png`, `E2_slide54_simulation_sim.gif`.

## All files

| File | What it is |
| --- | --- |
| `E2_deck.js` | builds the PowerPoint file |
| `E2_slides_1_people_and_motion.js` | slides of the opening, E2.1 and E2.2 |
| `E2_slides_2_talking_steering_touching.js` | slides of E2.3, E2.4 and E2.5 |
| `E2_slides_3_study_and_end.js` | slides of E2.6, the exercise, summary, questions, words, sources |
| `E2_slides_4_go_deeper.js` | slides of E2.G1 to E2.G14 |
| `E2_numbers.py` | all numbers of the text and the charts, in `E2_numbers_d.json` |
| `E2_numbers_a.json`, `_b.json`, `_c.json` | numbers that the animation scripts write while they draw |
| `E2_exercise_measured_again.py`, `.json` | all runs of the exercise in Webots, compared with the plain copy, December 2026 |
| `E2_exercise_without_webots.py` | the exercise in plain Python, with the same `tools.py` |
| `E2_webots_experiments.py`, `E2_webots_results.txt` | first edition, replaced by `E2_exercise_measured_again.py` |
| `E2_make_webots_world.py` | writes the world of the exercise |
| `E2_panel_pictures.py` | pictures of the control panel, `E2_exercise_panel_first.png` and `_run.png` |
| `E2_people_models.py` | the small models of walking people: meeting, shares of the work |
| `E2_figures_december.py` | new pictures and animations of December 2026 |
| `E2_animations_space_and_prediction.py` | computed 2D animations of E2.1 and E2.2 |
| `E2_animations_handover_and_understanding.py` | computed 2D animations of E2.2 (freeze, table, handover, situations) and E2.3 |
| `E2_animations_teleoperation_and_assistance.py` | computed 2D animations of E2.4, E2.5 and E2.6 |
| `E2_title_picture_and_opener_animations.py` | title picture, scenes of the day, animations of the topic openers |
| `E2_people_and_cart_3d.py`, `E2_drawing_helpers.py` | people, cart and shelves in 3D with MuJoCo; helpers for drawing |
| `E2_book_figures.py` | figures of the book chapter |
| `E2_equations.py` | equations in LaTeX, saved as pictures |
| `E2_facts_and_sources.md` | facts with their sources, and what was checked again |
