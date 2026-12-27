# Lecture E8: code for the deck, its pictures and its numbers

- Deck: `E8_How_Do_I_Build_My_Own_Robot.pptx` (116 slides), built by `E8/E8_deck.js` with the slides in `E8/E8_slides_*.js`
- Chapter: `book/chapters/E8.tex`, pictures in `book/fig/E8/` (the same pictures without `E8_` in the name; `hero.jpg` is the title picture)
- Exercise: `webots_exercises/E8_build_before_you_buy`, with seven sheets to fill in and three first programs for a real board

Nobody has built the robot of this lecture. Every number is calculated, simulated or from a source.

Run everything in the folder `source/`. The drawing scripts use cairo. If Python does not find it on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. The formulas need TeX, see `docs/HOWTO.md`.

## From the slide to the code

| Slide | Topic | Picture or animation | Script |
| --- | --- | --- | --- |
| 1, 4, 93 | Opening | `E8_title_picture.jpg` | `E8_pictures_3d.py` |
| 3 | Opening | `E8_opening_bookworm.png` | `E8_pictures_3d.py` |
| 7 | E8.1 | `E8_topic1_opener.gif` | `E8_pictures_3d.py` |
| 11 | E8.1 | `E8_topic1_versions.png` | `E8_pictures_2d.py` |
| 13 | E8.1 | `E8_topic3_simulator.jpg` | `E8_animations.py` |
| 16 | E8.1 | `E8_topic1_guess.png` | `E8_pictures_2d.py` |
| 17 | E8.1 | `E8_topic1_plan.png` | `E8_pictures_2d.py` |
| 18 | E8.1 | `E8_topic1_order.png` | `E8_pictures_2d.py` |
| 21 | E8.2 | `E8_topic2_opener.png` | `E8_pictures_2d.py` |
| 23 | E8.2 | `E8_topic2_weight.png` | `E8_pictures_2d.py` |
| 24 | E8.2 | `E8_topic2_ramp.png` | `E8_pictures_2d.py` |
| 25 | E8.2 | `E8_topic2_turns.png` | `E8_pictures_2d.py` |
| 29 | E8.2 | `E8_topic2_battery.png` | `E8_pictures_2d.py` |
| 30 | E8.2 | `E8_topic2_restart.gif` | `E8_animations.py` |
| 31 | E8.2 | `E8_topic2_sixty.png` | `E8_pictures_2d.py` |
| 32 | E8.2 | `E8_topic2_reserve.png` | `E8_pictures_2d.py` |
| 34 | E8.2 | `E8_topic2_volts.png` | `E8_pictures_2d.py` |
| 35 | E8.2 | `E8_topic2_tracks.png` | `E8_pictures_2d.py` |
| 40 | E8.3 | `E8_topic3_opener.png` | `E8_pictures_3d.py` |
| 41 | E8.3 | `E8_topic3_simulator.jpg` | `E8_animations.py` |
| 44 | E8.3 | `E8_topic3_wiring.png` | `E8_pictures_2d.py` |
| 45 | E8.3 | `E8_topic3_steps.png` | `E8_pictures_3d.py` |
| 47 | E8.3 | `E8_topic3_check.png` | `E8_pictures_2d.py` |
| 48 | E8.3 | `E8_topic3_wheels_up.gif` | `E8_animations.py` |
| 53 | E8.4 | `E8_topic4_opener.jpg` | `E8_animations.py` |
| 54 | E8.4 | `E8_topic4_left.gif` | `E8_animations.py` |
| 56 | E8.4 | `E8_topic4_tree.png` | `E8_pictures_2d.py` |
| 57 | E8.4 | `E8_topic4_push.jpg` | `E8_animations.py` |
| 58 | E8.4 | `E8_topic4_plug.png` | `E8_pictures_2d.py` |
| 61 | E8.4 | `E8_topic4_drift.png` | `E8_pictures_2d.py` |
| 62 | E8.4 | `E8_topic4_string.png` | `E8_pictures_2d.py` |
| 64 | E8.4 | `E8_topic4_back.png` | `E8_pictures_2d.py` |
| 66 | E8.5 | `E8_topic5_opener.gif` | `E8_animations.py` |
| 68 | E8.5 | `E8_topic5_curve.png` | `E8_pictures_2d.py` |
| 74 | E8.6 | `E8_topic6_opener.png` | `E8_pictures_2d.py` |
| 75 | E8.6 | `E8_topic6_folder.png` | `E8_pictures_2d.py` |
| 81 | Exercise | `E8_exercise.gif` | `E8_animations.py` |
| 95 | E8.G1 | `E8_G1_motor.png` | `E8_pictures_2d.py` |
| 98 | E8.G2 | `E8_G2_power.png` | `E8_pictures_2d.py` |
| 101 | E8.G3 | `E8_G3_methods.png` | `E8_pictures_2d.py` |
| 103 | E8.G4 | `E8_G4_loop.png` | `E8_pictures_2d.py` |
| 105 | E8.G5 | `E8_G5_earth.png` | `E8_pictures_2d.py` |
| 107 | E8.G6 | `E8_G6_chain.png` | `E8_pictures_2d.py` |
| 115 | E8.G10 | `E8_G10_job.png` | `E8_pictures_2d.py` |
| chapter | Opening | `E8_opening_exploded.png` | `E8_pictures_3d.py` |
| chapter | Exercise | `exercise_panel_experiments.png`, `exercise_panel_run.png` | `E8_panel_picture.py`, then `E8_book_figures.py` |
| not used | E8.3 | `E8_topic3_inside.png` | `E8_pictures_3d.py` |

`E8_pictures_2d.py`, `E8_pictures_3d.py` and `E8_animations.py` draw one picture alone when you give its name, for example `.venv/bin/python E8/E8_pictures_2d.py topic4_drift`.

## Where the numbers come from

- Calculated numbers of slides, notes and chapter: `.venv/bin/python E8/E8_numbers.py`. It writes `E8_chart_data.json`.
- Runs in Webots, 60 random robots for each list of parts: `python3 E8/E8_webots_experiments.py`, stored in `E8_webots_results.json`. `--table` prints them again without a run, `--robots 10` drives only robots 1 to 10 of each list again. Runs with `"program": 2` belong to the program of today: all single runs and robots 1 to 10 of each list. Robots 11 to 60 were driven with the program before; the first ten had the same end with both.
- The program of the exercise without Webots, in a simple world without slip: `python3 E8/E8_test_tools.py`. It tests restarts, energy, faults and all tests of experiment 7. `E8_test_tools.py 60 real` compares with the stored runs of Webots.
- The ways of the robots seen from above: `python3 E8/E8_webots_experiments.py --tracks "real d"` (and other job names, for example `"sick 4 drive"`), stored in `E8_webots_tracks.json`.
- Facts from other people: `E8_facts_and_sources.md`, with all references in `lib/references.d/E8.json`.

## Recordings for the animations

`python3 E8/E8_webots_recording.py <name> <every> NAME=value ...` writes pictures to `/tmp/robotics/recordings/E8_<name>/`. "good list" means `MOTOR=middle WHEEL=80 BATTERY=pack11 GUIDE=tape`.

| Name | Every | Values | Used by |
| --- | --- | --- | --- |
| `ramp_cheap` | 12 | `VIEW=ramp TASK=whole` | `topic2_restart` |
| `ramp_good` | 12 | `VIEW=ramp`, good list, `TASK=whole` | `topic3_simulator` |
| `up2` | 5 | `VIEW=close`, good list, `TEST="wheels up"` | `topic3_wheels_up` |
| `good_long` | 25 | `VIEW=long`, good list, `TASK=whole` | `exercise` |
| `table2` | 10 | `VIEW=table`, good list, `TASK=whole` | `topic5_opener` |
| `push` | 10 | `VIEW=side`, good list, `TEST=push` | `topic4_push` |
| `left4`, `left1` | 10 | `VIEW=left SICK=4`, `VIEW=left SICK=1` | `topic4_opener`, `topic4_left` |
| `behind4` | 10 | `VIEW=behind SICK=4` | `topic4_opener` |

## Order

1. `E8_make_webots_world.py`, `E8_make_sheets.py`, then `E8_webots_experiments.py` (first without words, then `--tracks "real d" "real e" "2 cheapest" "sick 1 drive" "sick 4 drive" "sick 6 drive"` for the pictures)
2. `E8_numbers.py`
3. `E8_equations.py`, `E8_pictures_3d.py`, `E8_pictures_2d.py`, the recordings, `E8_animations.py`
4. `E8_deck.js`; then `E8_panel_picture.py`, `E8_book_figures.py` and `../book/build.sh chapter E8`

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `E8_deck.js`, `E8_slides_1_wish.js` to `E8_slides_8_go_deeper.js` | Build the PowerPoint file | all pictures |
| `E8_numbers.py` | Calculates every number that does not come from Webots | `parts.py` of the exercise |
| `E8_bookworm_model.py` | The robot as a 3D model for the pictures |  |
| `E8_pictures_3d.py` | Title picture, robot in pieces, eight building steps | `E8_bookworm_model.py` |
| `E8_draw.py`, `E8_pictures_2d.py` | Flat pictures and charts | `E8_numbers.py`, the results of Webots |
| `E8_equations.py` | Formulas as pictures | TeX |
| `E8_make_webots_world.py` | Writes the world of the exercise |  |
| `E8_make_sheets.py` | Writes the seven sheets of the exercise |  |
| `E8_webots_experiments.py` | Runs all settings many times in one hidden Webots | the exercise |
| `E8_webots_recording.py`, `E8_animations.py` | Pictures of the world, made into animations and stills | the exercise |
| `E8_test_first_programs.py` | Tests the three programs for a real board with a stand-in for the board, with an error in each output, and compares the code on slides and in the chapter | the exercise, slides and chapter |
| `E8_test_tools.py` | Tests the program of the exercise without Webots, in a simple world without slip | the exercise |
| `E8_test_sheets.py` | Fills in, saves and prints the seven sheets in a browser without a window | the sheets |
| `E8_panel_picture.py` | Two pictures of the control panel: the experiments, and a run with own values that are in no experiment | the exercise |
| `E8_book_figures.py` | Copies and cuts the pictures for the chapter | all pictures |
| `E8_facts_and_sources.md` | Facts from others, where they were checked, and what was left out |  |
