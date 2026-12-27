# Lecture B3: code for the deck, its pictures and its numbers

- Deck: `B3_What_Can_the_Hand_Feel.pptx` (114 slides), built by `B3/B3_deck.js` (with `B3_deck_b.js` for B3.3 to the end and `B3_deck_go_deeper.js`)
- Chapter: `book/chapters/B3.tex`, pictures in `book/fig/B3/`
- Exercise: `webots_exercises/B3_find_the_hole`

Run everything in the folder `source/`. The drawing scripts use cairo. If Python does not find it on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. The formulas need TeX, see `docs/HOWTO.md`.

## From the slide to the code

Give a script the name in the column "Part" to draw this picture alone, for example `.venv/bin/python B3/B3_figures_touch.py ruler`. Without a name it draws all.

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 | Opening | `B3_title_picture.jpg` | `B3_hand_and_key.py` | `title` |
| 2 | Opening | `B3_opening_three_feelings.png` | `B3_figures_touch.py` | `feelings` |
| 4 | Exercise | `B3_exercise_scene.jpg` | `B3_webots_recording_to_gif.py` |  |
| 7 | B3.1 | `B3_topic1_opener.gif` | `B3_hand_and_key.py` | `touch` |
| 8 | B3.1 | `B3_topic1_free_or_touch.png` | `B3_figures_touch.py` | `free` |
| 9 | B3.1 | `B3_topic1_four_states.gif` | `B3_figures_touch.py` | `states` |
| 10 | B3.1 | `B3_topic1_cone_question.png` | `B3_figures_touch.py` | `cone_question` |
| 11 | B3.1 | `B3_topic1_cone_answer.png` | `B3_figures_touch.py` | `cone_answer` |
| 12 | B3.1 | `B3_topic1_soft_hand.png` | `B3_figures_touch.py` | `soft` |
| 13 | B3.1 | `B3_topic1_stick_slip.gif` | `B3_figures_touch.py` | `slipstick` |
| 14 | B3.1 | `B3_topic1_first_touch.png` | `B3_figures_touch.py` | `first` |
| 16 | B3.1 | `B3_topic1_ruler.png` | `B3_figures_touch.py` | `ruler` |
| 17 | B3.1 | `B3_topic1_three_touches.gif` | `B3_figures_touch.py` | `three` |
| 19 | B3.1 | `B3_topic1_events.png` | `B3_figures_touch.py` | `events` |
| 20 | B3.2 | `B3_topic2_opener.gif` | `B3_hand_and_key.py` | `push` |
| 21 | B3.2 | `B3_topic2_key_to_edge.gif` | `B3_figures_pushing.py` | `edge` |
| 22 | B3.2 | `B3_topic2_which_way_question.png` | `B3_figures_pushing.py` | `question` |
| 23 | B3.2 | `B3_topic2_which_way_answer.png` | `B3_figures_pushing.py` | `answer` |
| 24 | B3.2 | `B3_topic2_votes.png` | `B3_figures_pushing.py` | `votes` |
| 25 | B3.2 | `B3_topic2_same_push.gif` | `B3_figures_pushing.py` | `same` |
| 27 | B3.2 | `B3_topic2_two_fingers.gif` | `B3_figures_pushing.py` | `fingers` |
| 28 | B3.2 | `B3_topic2_wall.gif` | `B3_figures_pushing.py` | `wall` |
| 29 | B3.2 | `B3_topic2_closing_fingers.gif` | `B3_figures_pushing.py` | `closing` |
| 31 | B3.3 | `B3_topic3_opener.gif` | `B3_hand_and_key.py` | `turn` |
| 32 | B3.3 | `B3_topic3_turning_force.png` | `B3_figures_slip_and_jam.py` | `turning` |
| 34 | B3.3 | `B3_topic3_edge_first.gif` | `B3_figures_slip_and_jam.py` | `edge` |
| 36 | B3.3 | `B3_topic3_three_signs.png` | `B3_figures_slip_and_jam.py` | `signs` |
| 38 | B3.3 | `B3_topic3_alarms.png` | `B3_figures_slip_and_jam.py` | `alarms` |
| 42 | B3.4 | `B3_topic4_opener.gif` | `B3_hand_and_key.py` | `drawer` |
| 43 | B3.4 | `B3_topic4_drawer_question.png` | `B3_figures_slip_and_jam.py` | `drawer_question` |
| 44 | B3.4 | `B3_topic4_drawer_forces.png` | `B3_figures_slip_and_jam.py` | `drawer_answer` |
| 45 | B3.4 | `B3_topic4_two_contacts.png` | `B3_figures_slip_and_jam.py` | `contacts` |
| 48 | B3.4 | `B3_topic4_jammed_or_wedged.png` | `B3_figures_slip_and_jam.py` | `jam_wedge` |
| 50 | B3.4 | `B3_topic4_soft_point.gif` | `B3_figures_slip_and_jam.py` | `soft_point` |
| 51 | Exercise | `B3_exercise_wrist_hand.jpg` | `B3_webots_recording_to_gif.py` |  |
| 51 | Exercise | `B3_exercise_wrist_stiff.jpg` | `B3_webots_recording_to_gif.py` |  |
| 51 | Exercise | `B3_exercise_wrist_tip.jpg` | `B3_webots_recording_to_gif.py` |  |
| 53 | B3.5 | `B3_topic5_opener.gif` | `B3_hand_and_key.py` | `search` |
| 55 | B3.5 | `B3_topic5_dots.png` | `B3_figures_search.py` | `dots` |
| 56 | B3.5 | `B3_topic5_rounded_edge.png` | `B3_figures_search.py` | `rounded` |
| 57 | B3.5 | `B3_topic5_spiral.gif` | `B3_figures_search.py` | `spiral` |
| 59 | B3.5 | `B3_topic5_over_the_hole.png` | `B3_figures_search.py` | `over` |
| 63 | B3.5 | `B3_topic5_story_question.png` | `B3_figures_search.py` |  |
| 64 | B3.5 | `B3_topic5_story.png` | `B3_figures_search.py` |  |
| 66 | B3.6 | `B3_topic6_opener.gif` | `B3_hand_and_key.py` | `again` |
| 68 | B3.6 | `B3_topic6_release.gif` | `B3_figures_search.py` | `release` |
| 72 | B3.6 | `B3_topic6_states.png` | `B3_figures_search.py` | `states` |
| 73 | Exercise | `B3_exercise_spiral.gif` | `B3_webots_recording_to_gif.py` |  |
| 74 | Exercise | `B3_exercise_panel.png` | `B3_panel_pictures.py` |  |
| 91 | B3.G1 | `B3_G1_modes.png` | `B3_pictures_go_deeper.py` | `modes` |
| 93 | B3.G3 | `B3_G3_stick_slip.png` | `B3_pictures_go_deeper.py` | `stick_slip` |
| 94 | B3.G4 | `B3_G4_smaller_circle.png` | `B3_pictures_go_deeper.py` | `circle` |
| 96 | B3.G6 | `B3_G6_limit_curves.png` | `B3_pictures_go_deeper.py` | `limit` |
| 98 | B3.G8 | `B3_G8_two_points.png` | `B3_pictures_go_deeper.py` | `votes` |
| 100 | B3.G10 | `B3_G10_rings.png` | `B3_pictures_go_deeper.py` | `rings` |
| 103 | B3.G13 | `B3_G13_jamming_diagram.png` | `B3_pictures_go_deeper.py` | `jamming` |
| 106 | B3.G16 | `B3_G16_corner.png` | `B3_pictures_go_deeper.py` | `corner` |
| 109 | B3.G19 | `B3_G19_support.png` | `B3_pictures_go_deeper.py` | `support` |
| 111 | B3.G21 | `B3_G21_pencil.gif` | `B3_pictures_go_deeper.py` | `pencil` |

The same pictures are in the book, in `book/fig/B3/`: `B3_book_figures.py` takes single frames of the animations and draws the charts again as vector graphics. `hero.jpg` comes from `B3_hand_and_key.py title`.

## Pictures of the exercise

1. `B3_webots_pictures.py` runs a copy of the exercise in a hidden Webots and saves pictures at given times. The commands stand at the top of `B3_webots_recording_to_gif.py`.
2. `B3_webots_recording_to_gif.py FOLDER` cuts them and makes the film.
3. `B3_panel_pictures.py` takes the pictures of the control panel with a browser without a window.

## Where the numbers come from

- Calculated numbers of slides, notes and chapter: `.venv/bin/python B3/B3_numbers.py`, or one block with its name: `topic1` to `topic6`, `brake`, `deep`. It writes `B3_numbers.json`.
- `B3_model.py` is a small model of the pushed block and of the search, without Webots. It is the second opinion about the results of the simulator (B3.G24). Its friction holds the pin until the limit is reached, and then the pin slides. The results are the same with half the time step.
- Measurements in Webots: `python3 B3/B3_webots_experiments.py`, stored in `B3_webots_results.json`. Each value has ten sets of 20 pins (200 pins), the first two experiments also 100 sets. The groups `experiments`, `same way`, `scans`, `more`, `race`, `race test`, `luck`, `checks` and `wait` can be run alone, and so can a single case, for example `"experiments:camera 4 looks 3"`. Webots runs hidden, one at a time. `wait` changes one line of the loop: the plan runs with a tenth of its speed as soon as the pin sinks (slide 62).
- **Two versions of the exercise program.** On 27 December 2026 the program was corrected: stop if the pin does not come out or if there is no block, hold the hand at the end, order of measuring and ordering, weight of the wrist, camera errors of later looks. Repeated with the new program, ten sets each: all lines of the groups `experiments`, `same way` and `race test`, and `stiffness 10000`, `tilt 0 hand`, `tilt 0 tip`, `tilt 4 stiff press 40`, `wait, stiffness 20000`. In the twelve settings with one look, a straight pin and a stiff wrist the number of pins was the same in 119 of 120 sets, and one pin differed in the other one. The means of the time changed by 0.01 s at most, and those of the force by 0.5 N at most. So the other lines (one look, straight pin, stiff wrist) were not repeated. Their rows have six values, the new rows have a seventh one (the number of looks). The lines `tilt 2.0 tip`, `tilt 3 tip`, `tilt 5 tip` and `tilt 6.0 tip` belong to the old program and are not published.
- Place, tilt and forces in every step of single runs: `.venv/bin/python B3/B3_webots_pictures.py records`, the run `spiral` is stored in `B3_webots_records.npz`. The other runs print their greatest depth.
- Facts from other people: `B3_facts_and_sources.md`, with all references in `lib/references.d/B3.json`.

## Is it physics or an effect of the simulator?

`B3_webots_experiments.py checks` repeats six experiments with five sets in seven changed worlds: half and double time step, softer and harder contact, finer shapes, less and more friction. `B3_numbers.py brake` tests what the brake of the simulated hand does: it holds the pin back by about 1 mm more than the friction alone. The large differences that the lecture teaches stay the same (no search, soft hand, fast search, spiral), the numbers change. The peak of the first touch depends on the time step, so the lecture uses the formula for it.

## Order

1. `B3_make_webots_world.py`, then `B3_webots_experiments.py` and `B3_webots_pictures.py records`
2. `B3_numbers.py`
3. `B3_equations.py`, `B3_hand_and_key.py`, `B3_figures_touch.py`, `B3_figures_pushing.py`, `B3_figures_slip_and_jam.py`, `B3_figures_search.py`, `B3_pictures_go_deeper.py`, the pictures of the exercise, `B3_book_figures.py`
4. `B3_deck.js`, then `../book/build.sh chapter B3`

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `B3_deck.js`, `B3_deck_b.js`, `B3_deck_go_deeper.js` | Build the PowerPoint file | all pictures, `B3_numbers.json`, `B3_webots_results.json` |
| `B3_numbers.py`, `B3_numbers.json` | Every number that does not come from the simulated robot | `B3_model.py` |
| `B3_model.py` | Pushed block on random pressures; spiral search of a pin on a spring | |
| `B3_draw.py` | Helpers for flat drawings: pin, block, hand, arrows, texts | |
| `B3_figures_touch.py`, `B3_figures_pushing.py`, `B3_figures_slip_and_jam.py`, `B3_figures_search.py` | Flat pictures and animations of the main slides | `B3_model.py`, `B3_webots_records.npz` |
| `B3_pictures_go_deeper.py` | Pictures of B3.G1 to B3.G21 | `B3_model.py` |
| `B3_hand_and_key.py` | Title picture and the opening animations of the topics, in three dimensions | the model `shadow_hand` of the MuJoCo Menagerie |
| `B3_equations.py` | Formulas as pictures | TeX |
| `B3_make_webots_world.py` | Writes the world of the exercise | |
| `B3_webots_experiments.py`, `B3_webots_results.json` | Runs every setting many times in a hidden Webots | the exercise |
| `B3_webots_pictures.py`, `B3_webots_records.npz` | Pictures and records of single runs | the exercise |
| `B3_webots_recording_to_gif.py` | Cuts these pictures and makes the film | `B3_webots_pictures.py` |
| `B3_panel_pictures.py` | Pictures of the control panel | the exercise |
| `B3_book_figures.py` | Pictures and charts of the chapter | all pictures |
| `B3_facts_and_sources.md` | Facts from others, where they were checked, and what was left out | |

## Licence of the hand

The hand is the Shadow Hand (Shadow Robot Company) from the MuJoCo Menagerie, Apache License 2.0. The model itself is not in this folder; only pictures of it are used.
