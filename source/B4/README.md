# Lecture B4: code for the deck, its pictures and its numbers

- Deck: `B4_Through_the_Door.pptx` (117 slides), built by `B4/B4_deck.js`
- Chapter: `book/chapters/B4.tex`, pictures in `book/fig/B4/` (the same pictures without `B4_` in the name; `hero.jpg` is the title picture)
- Exercise: `webots_exercises/B4_through_the_door`

Run everything in the folder `source/`. The drawing scripts use cairo. If Python does not find it on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. The formulas need TeX, see `docs/HOWTO.md`.

## From the slide to the code

| Slide | Topic | Picture or animation | Script |
| --- | --- | --- | --- |
| 1 | Opening | `B4_title_picture.jpg` | `B4_pictures_humanoid.py` |
| 2 | Opening | `B4_opening_child.png` | `B4_figures_2d.py` |
| 3 | Opening | `B4_opening_four_failures.jpg` | `B4_webots_recording_to_gif.py` |
| 7 | B4.1 | `B4_topic1_opener.jpg` | `B4_webots_recording_to_gif.py` |
| 8 | B4.1 | `B4_topic1_circle.png` | `B4_figures_2d.py` |
| 9 | B4.1 | `B4_topic1_arm_only.png` | `B4_figures_2d.py` |
| 10 | B4.1 | `B4_topic1_wheels_only.png` | `B4_figures_2d.py` |
| 11 | B4.1 | `B4_topic1_together.gif` | `B4_webots_recording_to_gif.py` |
| 12 | B4.1 | `B4_topic1_count.png` | `B4_figures_2d.py` |
| 13 | B4.1 | `B4_topic1_push_pull.png` | `B4_figures_2d.py` |
| 14 | B4.1 | `B4_topic1_forces.png` | `B4_figures_2d.py` |
| 17 | B4.2 | `B4_topic2_opener.jpg` | `B4_webots_recording_to_gif.py` |
| 19 | B4.2 | `B4_topic2_comfort.png` | `B4_figures_2d.py` |
| 20 | B4.2 | `B4_topic2_rule.gif` | `B4_animations.py` |
| 21 | B4.2 | `B4_topic2_pull.gif` | `B4_webots_recording_to_gif.py` |
| 22 | B4.2 | `B4_topic2_wheels.png` | `B4_figures_2d.py` |
| 23 | B4.2 | `B4_topic2_hand_stays.gif` | `B4_animations.py` |
| 24 | B4.2 | `B4_topic2_directions.png` | `B4_figures_2d.py` |
| 27 | B4.3 | `B4_topic3_opener.gif` | `B4_webots_recording_to_gif.py` |
| 28 | B4.3 | `B4_topic3_office_chair.png` | `B4_figures_2d.py` |
| 29 | B4.3 | `B4_topic3_two_turns.png` | `B4_figures_2d.py` |
| 32 | B4.3 | `B4_topic3_ramp.gif` | `B4_animations.py` |
| 33 | B4.3 | `B4_topic3_reserve.png` | `B4_figures_2d.py` |
| 34 | B4.3 | `B4_topic3_lean.png` | `B4_figures_2d.py` |
| 35 | B4.3 | `B4_topic3_fall_and_lean.gif` | `B4_webots_recording_to_gif.py` |
| 36 | B4.3 | `B4_topic3_map_lean.png` | `B4_figures_2d.py` |
| 37 | B4.3 | `B4_topic3_wet.jpg` | `B4_webots_recording_to_gif.py` |
| 38 | B4.3 | `B4_topic3_map_grip.png` | `B4_figures_2d.py` |
| 39 | B4.3 | `B4_topic3_load.png` | `B4_figures_2d.py` |
| 43 | B4.4 | `B4_topic4_opener.png` | `B4_pictures_humanoid.py` |
| 44 | B4.4 | `B4_topic4_feet.png` | `B4_figures_2d.py` |
| 45 | B4.4 | `B4_topic4_lean_back.png` | `B4_figures_2d.py` |
| 46 | B4.4 | `B4_topic4_free.png` | `B4_figures_2d.py` |
| 47 | B4.4 | `B4_topic4_late.png` | `B4_figures_2d.py` |
| 48 | B4.4 | `B4_topic4_three_ways.png` | `B4_figures_2d.py` |
| 49 | B4.4 | `B4_topic4_third_foot.png` | `B4_figures_2d.py` |
| 50 | B4.4 | `B4_topic4_footsteps.png` | `B4_figures_2d.py` |
| 52 | B4.5 | `B4_topic5_opener.jpg` | `B4_webots_recording_to_gif.py` |
| 54 | B4.5 | `B4_topic5_compromise.png` | `B4_figures_2d.py` |
| 64 | B4.6 | `B4_topic6_opener.png` | `B4_pictures_humanoid.py` |
| 65 | B4.6 | `B4_topic6_g1.jpg` | `B4_pictures_humanoid.py` |
| 66, 98 | B4.6 | `B4_topic6_air.jpg` | `B4_pictures_humanoid.py` |
| 69 | B4.6 | `B4_topic6_studies.png` | `B4_figures_2d.py` |
| 76 | Exercise | `B4_exercise.jpg` | `B4_webots_recording_to_gif.py` |
| 96 | B4.G2 | `B4_G2_null.png` | `B4_figures_2d.py` |
| 99 | B4.G4 | `B4_G4_contacts.png` | `B4_figures_2d.py` |
| 107 | B4.G6 | `B4_G6_weights.png` | `B4_figures_2d.py` |
| 109 | B4.G7 | `B4_G7_schedule.png` | `B4_figures_2d.py` |
| 114 | B4.G9 | `B4_G9_hinge.png` | `B4_figures_2d.py` |
| 116 | B4.G10 | `B4_G10_sleep.png` | `B4_figures_2d.py` |
| chapter | B4.1 | `B4_book_strip.jpg` | `B4_webots_recording_to_gif.py` |
| chapter | B4.3 | `B4_topic3_pressure.png` | `B4_figures_2d.py` |
| chapter | Exercise | `B4_exercise_panel_experiments.png` | `B4_panel_pictures.py` |
| chapter | Exercise | `B4_exercise_panel_run.png` | `B4_panel_pictures.py` |

`B4_figures_2d.py` draws one picture alone when you give its name, for example `.venv/bin/python B4/B4_figures_2d.py topic3_lean`.

## Where the numbers come from

- Calculated numbers of slides, notes and chapter: `.venv/bin/python B4/B4_numbers.py`, or one block with its name, for example `balance`, `person`, `g1`, `qp`, `priorities`, `momentum`, `support`, `hinge`, `chain`, `example`.
- Tables of the exercise, 10 tries for each line (`TRY` = 1 to 10): `python3 B4/B4_webots_experiments.py`, stored in `B4_webots_results.json`. `--table` prints them again without a run. The run with `TRY` = 0 (start, door and floor as planned) is stored too, but it is printed in a table of its own and is not counted in the 10 tries.
- The two maps with 340 and 400 tries, 5 for each field: `python3 B4/B4_webots_experiments.py --maps`, stored in `B4_webots_maps.json`. `first` says what came first: "slide" (the wheels had slid by more than 2 cm) or "tilt" (the robot was tilted by more than 1 degree).
- "Is it physics or an artefact?": `.venv/bin/python B4/B4_webots_checks.py`, stored in `B4_webots_checks.json`. Single tests: `--hinge` (the first wrist), `--push` (a second estimate of the push along the circle and of the reserve), `--shut` (time of the closer), `--steps` (time steps of 2, 4 and 8 ms). The parts `ramp`, `sleep` and `hinge` do not use the program of the exercise. They need no new run when only this program changes.
- Curves over time: `python3 B4/B4_webots_series.py`, stored in `B4_webots_series.json`.
- Facts from other people: `B4_facts_and_sources.md`, with all references in `lib/references.d/B4.json`.

## Order

1. `B4_make_webots_world.py`, then `B4_webots_checks.py`, `B4_webots_experiments.py` (also with `--maps`) and `B4_webots_series.py`
2. `B4_numbers.py`
3. `B4_equations.py`, `B4_figures_2d.py`, `B4_animations.py`, `B4_pictures_humanoid.py`, `B4_webots_recording_to_gif.py --record`, then the same without `--record`, `B4_panel_pictures.py`. Copy changed pictures to `book/fig/B4/` without `B4_` in the name
4. `B4_deck.js`, then `../book/build.sh chapter B4`

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `B4_deck.js` | Builds the PowerPoint file | all pictures |
| `B4_numbers.py` | Calculates every number that does not come from the simulated robot, writes `B4_chart_data.json` | MuJoCo Menagerie for the G1 |
| `B4_draw.py` | Helpers: robot and door as flat drawings, with the measures of the exercise |  |
| `B4_figures_2d.py` | Flat pictures and charts | `B4_webots_maps.json`, `B4_webots_series.json`, `B4_numbers.py` |
| `B4_animations.py` | Drawn animations |  |
| `B4_pictures_humanoid.py` | Title picture, openers and stills with the humanoid | the model `unitree_g1` (BSD-3-Clause) |
| `B4_equations.py` | Formulas as pictures | TeX |
| `B4_make_webots_world.py` | Writes the world of the exercise |  |
| `B4_webots_experiments.py` | Runs all settings many times in one hidden Webots | the exercise |
| `B4_webots_checks.py` | Tests against pencil and paper, sleep, time step, first wrist, time of the closer, a second estimate of push and reserve | the exercise |
| `B4_webots_series.py` | Curves over time | the exercise |
| `B4_webots_recording.py`, `B4_webots_recording_to_gif.py` | Pictures of the world, made into animations and stills | the exercise |
| `B4_panel_pictures.py` | Pictures of the control panel, taken with a browser without a window | the exercise |
| `B4_facts_and_sources.md` | Facts from others, where they were checked, and what was left out |  |
