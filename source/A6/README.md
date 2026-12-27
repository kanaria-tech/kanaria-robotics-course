# Lecture A6: code for all figures and animations

- **A6**: `A6_Will_It_Settle_Down.pptx` (103 slides) is built by `A6/A6_deck.js`
- Chapter: `../book/chapters/A6.tex`, figures from `A6/A6_book_figures.py`
- Exercise: `webots_exercises/A6_three_loads`

File names: `A6_topic3_map_one.png` is used in topic A6.3, `A6_G5_safe_and_true.png` in the Go deeper item A6.G5.

The drawing scripts use cairo. If Python does not find it on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 |  | `A6_title_picture.jpg` | `A6_title_picture.py` | all |
| 2 | Opening | `A6_opening_three_arms.gif` | `A6_animations.py` | `opening` |
| 6 | Exercise | `A6_exercise_world.jpg` | `A6_webots_pictures.py` | see below |
| 7, 13, 22, 36, 43, 51 | A6.1 to A6.6 | `A6_topic1_opener.png` to `A6_topic6_opener.png` | `A6_pictures.py` | `openers` |
| 8 | A6.1 | `A6_topic1_three_rests.gif` | `A6_animations.py` | `rests` |
| 9 | A6.1 | `A6_topic1_motor_bowl.gif` | `A6_animations.py` | `bowl` |
| 12 | A6.1 | `A6_topic1_sticks.gif` | `A6_animations.py` | `sticks` |
| 14, 15 | A6.2 | `A6_topic2_speed_and_push.gif` | `A6_animations.py` | `speed` |
| 17 | A6.2 | `A6_topic2_read_curve.png` | `A6_pictures.py` | `read` |
| 20 | A6.2 | `A6_topic2_state.gif` | `A6_animations.py` | `state` |
| 23, 24 | A6.3 | `A6_topic3_shower.gif` | `A6_animations.py` | `shower` |
| 26 | A6.3 | `A6_topic3_late_look.gif` | `A6_animations.py` | `late` |
| 28 | A6.3 | `A6_topic3_ages.gif` | `A6_animations.py` | `ages` |
| 29 | A6.3 | `A6_topic3_map_one.png` | `A6_pictures.py` | `maps` |
| 31 | A6.3 | `A6_topic3_map_three.png` | `A6_pictures.py` | `maps` |
| 32 | A6.3 | `A6_topic3_slow_loop.png` | `A6_pictures.py` | `slow` |
| 37 | A6.4 | `A6_topic4_four_kinds.png` | `A6_pictures.py` | `kinds` |
| 38 | A6.4 | `A6_topic4_shaking.png` | `A6_pictures.py` | `shaking` |
| 39 | A6.4 | `A6_topic4_three_zones.png` | `A6_pictures.py` | `zones` |
| 40 | A6.4 | `A6_topic4_waterbed.png` | `A6_pictures.py` | `zones` |
| 45 | A6.5 | `A6_topic5_two_pushes.gif` | `A6_animations.py` | `pushes` |
| 46 | A6.5 | `A6_topic5_point_of_no_return.png` | `A6_pictures.py` | `edge` |
| 47 | A6.5 | `A6_topic5_start_map.png` | `A6_pictures.py` | `starts` |
| 53 | A6.6 | `A6_topic6_one_test.png` | `A6_pictures.py` | `maps` |
| 54 | A6.6 | `A6_topic6_margins.png` | `A6_pictures.py` | `margins` |
| 57 | A6.6 | `A6_topic6_random_arms.png` | `A6_pictures.py` | `random` |
| 64 | Exercise | `A6_exercise_panel_predict.png` | `A6_panel_pictures.py` | all |
| 68 | Exercise | `A6_exercise_panel_map.png` | `A6_panel_pictures.py` | all |
| 80 | A6.G1 | `A6_G1_line.png` | `A6_deeper_pictures.py` | `line` |
| 81 | A6.G1 | `A6_G1_cart.png` | `A6_deeper_pictures.py` | `cart` |
| 82 | A6.G2 | `A6_G2_pole_map.png` | `A6_deeper_pictures.py` | `polemap` |
| 83 | A6.G2 | `A6_G2_poles_arm.png` | `A6_deeper_pictures.py` | `poles` |
| 85 | A6.G3 | `A6_G3_open_loop.png` | `A6_deeper_pictures.py` | `bode` |
| 86 | A6.G3 | `A6_G3_distance.png` | `A6_deeper_pictures.py` | `nyquist` |
| 88 | A6.G4 | `A6_G4_two_poles.png` | `A6_deeper_pictures.py` | `twopoles` |
| 91 | A6.G5 | `A6_G5_bowl_with_rim.png` | `A6_deeper_pictures.py` | `rim` |
| 92 | A6.G5 | `A6_G5_safe_and_true.png` | `A6_deeper_pictures.py` | `safe` |
| 94 | A6.G6 | `A6_G6_caught.png` | `A6_deeper_pictures.py` | `caught` |
| 101 | A6.G9 | `A6_G9_gear_play.png` | `A6_deeper_pictures.py` | `teeth` |
| 10, 79 to 98 | all | `equations/A6_eq_*.png` | `A6_equations.py` | all |
| 10, 11, 16, 19, 21, 27, 35, 41, 42, 49, 58, 59, 61, 84, 87, 98, 102, 103 | all | charts that can be edited in PowerPoint | `A6_deck.js` with the numbers of `A6_slide_data.py` | |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 A6/A6_pictures.py maps zones
```

The world picture: `python3 A6/A6_webots_pictures.py shot pictures/A6_exercise_world.jpg 4.16` starts Webots and takes one picture 4.16 seconds after the start.

## Where the numbers come from

- The arm (motion, delay, limit of the motor, test of eight seconds, "works" or not): `A6/A6_model.py`. All other scripts use it.
- Main slides, notes and chapter: `python3 A6/A6_numbers.py` and `python3 A6/A6_more_numbers.py`. Go deeper: `python3 A6/A6_go_deeper_numbers.py`.
- The maps (8,211 arms for each load) and the 1,000 random arms: `python3 A6/A6_maps.py`.
- The measured tables of the exercise: `python3 A6/A6_webots_experiments.py` runs all experiments, 64 points of the map and three other functions `correct` (the rule of slide 60, fixed numbers, a known load) in Webots, one run at a time, and writes `A6_webots_results.json`. With names of runs behind it, it repeats only these.
- "Works" means: within 2 degrees of the target and moving by less than 0.5 degrees, in the last second before the push and in the last second of the run. This is "calm". The time "stays within 2 degrees after" is something else: the settling time, which asks only for the first part.
- Two kinds of borders: the ones in the maps, tables and notes are calculated in steps of 2 ms ("calculated"). In Webots the map was tried only in steps of 10 ms, and the rule of slide 60 in steps of 2 ms ("in Webots"). A largest delay or a margin is rounded down, a needed value is rounded up.

## Order

1. `A6_make_webots_world.py`, then `A6_webots_experiments.py`
2. `A6_maps.py`, `A6_numbers.py`, `A6_more_numbers.py`, `A6_go_deeper_numbers.py`, then `A6_slide_data.py`
3. `A6_title_picture.py`, `A6_animations.py`, `A6_pictures.py`, `A6_deeper_pictures.py`, `A6_equations.py`, `A6_webots_pictures.py`, `A6_panel_pictures.py`
4. `A6_deck.js` and `A6_book_figures.py`

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `A6_deck.js` | Builds the PowerPoint file | all pictures and `A6_*.json` |
| `A6_model.py` | The arm of the lecture and its test |  |
| `A6_maps.py` | Maps of strength and age of the data, starts that come back, random arms (`intermediate/A6_maps.npz`) |  |
| `A6_numbers.py` | Prints the numbers of the main slides, writes `A6_chart_data.json` |  |
| `A6_more_numbers.py` | Gear play, dry friction, wind-up, the rule of A6.6, cart and pole, loop time. Writes `A6_more_data.json` and `intermediate/A6_more.npz` |  |
| `A6_go_deeper_numbers.py` | State space, poles, margins, controllability, Lyapunov, LQR, delay. Writes `A6_go_deeper_data.json` |  |
| `A6_slide_data.py` | Curves of the charts, writes `A6_slide_data.json` |  |
| `A6_draw.py` | Helpers for drawing: arm, axes, colours |  |
| `A6_animations.py` | The ten animations |  |
| `A6_pictures.py` | Pictures of A6.1 to A6.6 | `A6_maps.py` |
| `A6_deeper_pictures.py` | Pictures of A6.G1 to A6.G9 | `A6_more_numbers.py` |
| `A6_equations.py` | All formulas as pictures (needs TeX) |  |
| `A6_title_picture.py` | Title picture, rendered with MuJoCo |  |
| `A6_make_webots_world.py` | Writes the world of the exercise |  |
| `A6_webots_experiments.py` | Runs the exercise and collects the results | the exercise |
| `A6_webots_pictures.py` | Pictures of the world | the exercise |
| `A6_panel_pictures.py` | Pictures of the control panel, taken with a browser without a window | the exercise |
| `A6_book_figures.py` | Figures of the chapter | all pictures and `A6_*.json` |
| `A6_facts_and_sources.md` | Facts, where they were checked, and what was left out |  |
