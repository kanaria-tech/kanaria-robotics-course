# Lecture E7: code for all figures and animations

- **E7**: `E7_Does_It_Really_Help.pptx` (118 slides) is built by `E7/E7_deck.js`
- Chapter: `../book/chapters/E7.tex`, figures from `E7/E7_book_figures.py`
- Exercise: `webots_exercises/E7_help_at_the_elbow`
- Sources and checked facts: `E7/E7_facts_and_sources.md`

File names: `E7_topic3_share.png` is used in topic E7.3, `E7_G4_map.png` in the Go deeper item E7.G4 (`E7_G7_ankle.png` is also on a slide of E7.3).

The drawing scripts use cairo. If Python does not find it on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 |  | `E7_title_picture.jpg` | `E7_title_picture.py` | all |
| 2 | Opening | `E7_opening_three_arms.gif` | `E7_animations.py` | `two_arms` |
| 7 | E7.1 | `E7_topic1_four_places.png` | `E7_pictures.py` | `four_places` |
| 8 | E7.1 | `E7_topic1_sleeve.png` | `E7_pictures.py` | `sleeve` |
| 9 | E7.1 | `E7_topic1_lever.png` | `E7_pictures.py` | `lever` |
| 11 | E7.1 | `E7_topic1_skin.png` | `E7_pictures.py` | `skin_force` |
| 12 | E7.1 | `E7_topic1_cuff.gif` | `E7_animations.py` | `cuff` |
| 13 | E7.1 | `E7_topic1_who_leads.png` | `E7_pictures.py` | `who_leads` |
| 15 | E7.2 | `E7_topic2_four_ways.png` | `E7_pictures.py` | `four_ways` |
| 16 | E7.2 | `E7_topic2_timeline.png` | `E7_pictures.py` | `timeline` |
| 17 | E7.2 | `E7_topic2_signal.gif` | `E7_animations.py` | `signal` |
| 19 | E7.2 | `E7_topic2_twelve_signals.png` | `E7_pictures.py` | `twelve_signals` |
| 20 | E7.2 | `E7_topic2_same_movement.png` | `E7_pictures.py` | `same_movement` |
| 21 | E7.2 | `E7_topic2_step.gif` | `E7_animations.py` | `step` |
| 22 | E7.2 | `E7_topic2_two_signals.png` | `E7_pictures.py` | `two_signals` |
| 23 | E7.2 | `E7_topic2_patterns.png` | `E7_pictures.py` | `patterns` |
| 24 | E7.2 | `E7_topic2_two_mistakes.png` | `E7_pictures.py` | `two_mistakes` |
| 26 | E7.3 | `E7_topic3_share.png` | `E7_pictures.py` | `share` |
| 27 | E7.3 | `E7_topic3_per_lift.png` | `E7_pictures.py` | `per_lift` |
| 28 | E7.3 | `E7_topic3_first_lift.gif` | `E7_animations.py` | `first_lift` |
| 29 | E7.3 | `E7_topic3_share_curve.png` | `E7_pictures.py` | `curves` |
| 30 | E7.3 | `E7_topic3_too_much.png` | `E7_pictures.py` | `too_much` |
| 32 | E7.3 | `E7_topic3_late_story.png` | `E7_pictures.py` | `late_story` |
| 33 | E7.3 | `E7_topic3_late_curve.png` | `E7_pictures.py` | `curves` |
| 34 | E7.G7 | `E7_G7_ankle.png` | `E7_deeper_pictures.py` | `ankle` |
| 35 | E7.3 | `E7_topic3_training.png` | `E7_pictures.py` | `training` |
| 36 | E7.3 | `E7_topic3_needed.gif` | `E7_animations.py` | `needed` |
| 38 | E7.4 | `E7_topic4_console.png` | `E7_pictures.py` | `console` |
| 39 | E7.4 | `E7_topic4_pivot.gif` | `E7_animations.py` | `pivot` |
| 40 | E7.4 | `E7_topic4_mirror.png` | `E7_pictures.py` | `mirror` |
| 41 | E7.4 | `E7_topic4_wrist.png` | `E7_pictures.py` | `wrist` |
| 42 | E7.4 | `E7_topic4_tremor.gif` | `E7_animations.py` | `tremor` |
| 43 | E7.4 | `E7_topic4_filter_price.png` | `E7_pictures.py` | `filter_price` |
| 44 | E7.4 | `E7_topic4_feel.png` | `E7_pictures.py` | `feel` |
| 45 | E7.4 | `E7_topic4_far.png` | `E7_pictures.py` | `far` |
| 46 | E7.4 | `E7_topic4_levels.png` | `E7_pictures.py` | `levels` |
| 47 | E7.4 | `E7_topic4_conversion.png` | `E7_pictures.py` | `conversion` |
| 49 | E7.5 | `E7_topic5_against_what.png` | `E7_pictures.py` | `against_what` |
| 50 | E7.5 | `E7_topic5_ankle_study.png` | `E7_pictures.py` | `ankle_study` |
| 51 | E7.5 | `E7_topic5_twelve.png` | `E7_pictures.py` | `twelve` |
| 52 | E7.5 | `E7_topic5_two_groups.png` | `E7_pictures.py` | `two_groups` |
| 53 | E7.5 | `E7_topic5_groups.gif` | `E7_animations.py` | `groups` |
| 54 | E7.5 | `E7_topic5_order.png` | `E7_pictures.py` | `order` |
| 56 | E7.5 | `E7_topic5_ratuls.png` | `E7_pictures.py` | `ratuls` |
| 57 | E7.5 | `E7_topic5_small_effect.png` | `E7_pictures.py` | `small_effect` |
| 61 | E7.6 | `E7_topic6_cupboard.png` | `E7_pictures.py` | `cupboard` |
| 62 | E7.6 | `E7_topic6_reasons.png` | `E7_pictures.py` | `reasons` |
| 63 | E7.6 | `E7_topic6_weight.png` | `E7_pictures.py` | `weight_places` |
| 64 | E7.6 | `E7_topic6_empty.png` | `E7_pictures.py` | `empty` |
| 65 | E7.6 | `E7_topic6_purpose.png` | `E7_pictures.py` | `purpose` |
| 66 | E7.6 | `E7_topic6_path.png` | `E7_pictures.py` | `path_` |
| 67 | E7.6 | `E7_topic6_access.png` | `E7_pictures.py` | `access` |
| 69 | Exercise | `E7_exercise_panel.png` | `E7_panel_pictures.py` | all |
| 70 | Exercise | `E7_exercise_world.jpg` | `E7_webots_pictures.py` | see below |
| 89 | E7.G1 | `E7_G1_mechanisms.png` | `E7_deeper_pictures.py` | `mechanisms` |
| 91 | E7.G1 | `E7_G1_drift.png` | `E7_deeper_pictures.py` | `drift` |
| 92 | E7.G2 | `E7_G2_lag.png` | `E7_deeper_pictures.py` | `lag` |
| 94 | E7.G2 | `E7_G2_subtract.png` | `E7_deeper_pictures.py` | `subtract` |
| 96 | E7.G3 | `E7_G3_limit.png` | `E7_deeper_pictures.py` | `limit` |
| 98 | E7.G4 | `E7_G4_loop.png` | `E7_deeper_pictures.py` | `loop` |
| 99 | E7.G4 | `E7_G4_map.png` | `E7_deeper_pictures.py` | `map` |
| 100 | E7.G4 | `E7_G4_two_kinds.png` | `E7_deeper_pictures.py` | `two_kinds` |
| 102 | E7.G5 | `E7_G5_together.png` | `E7_deeper_pictures.py` | `together` |
| 104 | E7.G6 | `E7_G6_steps.png` | `E7_deeper_pictures.py` | `steps` |
| 105 | E7.G6 | `E7_G6_windows.png` | `E7_deeper_pictures.py` | `windows` |
| 106 | E7.G6 | `E7_G6_days.png` | `E7_deeper_pictures.py` | `days` |
| 108 | E7.G7 | `E7_G7_search.png` | `E7_deeper_pictures.py` | `search` |
| 110 | E7.G8 | `E7_G8_axis.png` | `E7_deeper_pictures.py` | `axis` |
| 112 | E7.G9 | `E7_G9_pairs.png` | `E7_deeper_pictures.py` | `pairs` |
| 113 | E7.G9 | `E7_G9_order.png` | `E7_deeper_pictures.py` | `order` |
| 115 | E7.G9 | `E7_G9_next.png` | `E7_deeper_pictures.py` | `next` |
| 9, 11, 26, 36, 40, 90, 93, 95, 98, 100, 101, 105, 110, 112, 113, 114, 115 | all | `equations/E7_eq_*.png` | `E7_equations.py` | all |
| 10, 18, 59, 109 | all | charts that can be edited in PowerPoint | `E7_deck.js` | |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 E7/E7_pictures.py share late_story
```

The world picture: `python3 E7/E7_webots_pictures.py shot pictures/E7_exercise_world.jpg 4.6` starts Webots and takes one picture 4.6 seconds
after the start.

## Where the numbers come from

- The person, the sleeve and the test are in the exercise itself: `people.py`, `device.py`, `tools.py`. `E7_model.py` uses the same files with a few lines
  in place of Webots, so that thousands of people can be calculated.
- Measured tables of the exercise: `python3 E7/E7_webots_experiments.py` runs every experiment five times in Webots and writes `E7_webots.json`. With names it runs only
  these, for example `"twelve own"`: the second rule of experiment 9. It uses one hidden Webots for all runs and loads the world again before each run.
- Main slides, notes and chapter: `python3 E7/E7_numbers.py`. Go deeper: `python3 E7/E7_deeper_numbers.py`.
- `E7_deck.js` reads the three JSON files, so the numbers on the slides follow the runs. In the chapter they are written by hand: after new runs compare
  `book/chapters/E7.tex` with the JSON files.

## Order

1. `E7_make_webots_world.py`, then `E7_webots_experiments.py`
2. `E7_numbers.py`, `E7_deeper_numbers.py`
3. `E7_title_picture.py`, `E7_animations.py`, `E7_pictures.py`, `E7_deeper_pictures.py`, `E7_equations.py`, `E7_webots_pictures.py`, `E7_panel_pictures.py`
4. `E7_deck.js` and `E7_book_figures.py`

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `E7_deck.js` | Builds the PowerPoint file | all pictures and `E7_*.json` |
| `E7_model.py` | The exercise without Webots | the files of the exercise |
| `E7_numbers.py` | Numbers of the main slides, writes `E7_numbers.json`. Parts for single questions: `onset` (when the motor pulls with 2 Nm), `exercise_filter` (trembling of the signal in the exercise), `own_rule` (experiment 9), `reference` (12,000 other people) |  |
| `E7_deeper_numbers.py` | Fixed point, tremor, force and delay, loop, help as needed, muscle patterns, search, axes, statistics. Writes `E7_deeper_numbers.json` |  |
| `E7_draw.py` | Helpers for drawing: people, sleeve, axes, colours |  |
| `E7_animations.py` | The nine animations |  |
| `E7_pictures.py` | Pictures of E7.1 to E7.6 | the JSON files |
| `E7_deeper_pictures.py` | Pictures of E7.G1 to E7.G9 | the JSON files |
| `E7_equations.py` | All formulas as pictures (needs TeX) |  |
| `E7_title_picture.py` | Title picture, rendered with MuJoCo |  |
| `E7_make_webots_world.py` | Writes the world of the exercise |  |
| `E7_webots_experiments.py` | Runs the exercise and collects the results | the exercise |
| `E7_webots_pictures.py` | Pictures of the world | the exercise |
| `E7_panel_pictures.py` | Pictures of the control panel, taken with a browser without a window | the exercise |
| `E7_book_figures.py` | Figures of the chapter in `../book/fig/E7/` | all pictures |
