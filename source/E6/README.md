# Lecture E6: code for all figures and animations

- `E6_Who_May_Move_My_Robot.pptx` (114 slides) is built by `node E6/E6_deck.js`
- Chapter of the book: `book/chapters/E6.tex`, pictures in `book/fig/E6/` (made by `E6_book_figures.py`)
- Exercise: `webots_exercises/E6_who_said_drive` (Webots, with a control panel in the browser)

This lecture is about protection only. Facts and their sources, and what was left out: `E6_facts_and_sources.md`.

Run all scripts in the folder `source`, with `.venv/bin/python`. The drawing scripts use cairo. If Python does not find cairo on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. `E6_pictures.py`, `E6_deeper_pictures.py` and `E6_animations.py` draw everything, or only the parts that you name: `.venv/bin/python E6/E6_pictures.py zones keys`.

## Where the numbers come from

| Script | What it does |
| --- | --- |
| `E6_webots_experiments.py` | The exercise in Webots without a window: 24 settings, 30 days each. Writes `E6_webots_runs.json`. All results of the experiments come from here |
| `E6_webots_traces.py` | Day 1 in Webots with the whole way of the cart and every refused message. Writes `E6_webots_traces.json` |
| `E6_webots_first_touch.py` | When does the cart touch something for the first time, before or after the sleeve? Writes `E6_webots_first_touch.json` |
| `E6_exercise_without_webots.py`, `E6_fake_webots/` | The program of the exercise with a simplified cart, 200 days for each setting. Writes `E6_days.json`. With `both 200`: another rule for the sensors, which stops both wheels (no touch, tea in time on 39 of 200 days with only the lowest layer) |
| `E6_exercise_messages.py` | Only the messages and the checks, without a cart: wrong commands in the first 40 seconds, the sets of checks for experiment 9, the time of the call for the limits 3, 10 and 30 |
| `E6_numbers.py` | All other numbers: seals, the small signature, windows, the limit for the alarm, bytes. With `times` also the time that each method takes on your computer. Writes `E6_numbers.json` |
| `E6_rights_example.py` | The table of rights as a program, with its seven tests |
| `E6_make_webots_world.py` | Writes the world of the exercise |
| `E6_draw.py` | Colours and drawing helpers of this lecture |

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 | Opening | `E6_title_picture.jpg` | `E6_title_picture.py` |  |
| 2 | Opening | `E6_opening_who_sent_it.gif` | `E6_animations.py` | `opening` |
| 6 | E6.1 | `E6_topic1_opener.png` | `E6_pictures.py` | `openers` |
| 7 | E6.1 | `E6_topic1_four_things.png` | `E6_pictures.py` | `four` |
| 8 | E6.1 | `E6_topic1_safety_and_security.png` | `E6_pictures.py` | `safety` |
| 10 | E6.1 | `E6_topic1_all_doors.png` | `E6_pictures.py` | `doors` |
| 13 | E6.1 | `E6_topic1_zones.png` | `E6_pictures.py` | `zones` |
| 14 | E6.1 | `E6_topic1_layers.gif` | `E6_animations.py` | `layers` |
| 16 | E6.2 | `E6_topic2_opener.png` | `E6_pictures.py` | `openers` |
| 17 | E6.2 | `E6_topic2_name_is_no_proof.png` | `E6_pictures.py` | `name` |
| 21 | E6.2 | `E6_topic2_one_key_or_own_keys.png` | `E6_pictures.py` | `keys` |
| 23 | E6.2 | `E6_topic2_least_rights.png` | `E6_pictures.py` | `least` |
| 24 | E6.2 | `E6_topic2_a_right_ends.png` | `E6_pictures.py` | `ends` |
| 26 | E6.3 | `E6_topic3_opener.png` | `E6_pictures.py` | `openers` |
| 28 | E6.3 | `E6_topic3_checksum.png` | `E6_pictures.py` | `checksum` |
| 29 | E6.3 | `E6_topic3_seal.gif` | `E6_animations.py` | `seal` |
| 31 | E6.3 | `E6_topic3_old_command.png` | `E6_pictures.py` | `old` |
| 32 | E6.3 | `E6_topic3_seal_first.png` | `E6_pictures.py` | `order` |
| 33 | E6.3 | `E6_topic3_new_battery.png` | `E6_pictures.py` | `battery` |
| 34 | E6.3 | `E6_topic3_two_keys.png` | `E6_pictures.py` | `twokeys` |
| 39 | E6.4 | `E6_topic4_opener.png` | `E6_pictures.py` | `openers` |
| 41 | E6.4 | `E6_topic4_update.gif` | `E6_animations.py` | `update` |
| 42 | E6.4 | `E6_topic4_versions.png` | `E6_pictures.py` | `versions` |
| 43 | E6.4 | `E6_topic4_chain.png` | `E6_pictures.py` | `chain` |
| 46 | E6.5 | `E6_topic5_opener.png` | `E6_pictures.py` | `openers` |
| 48 | E6.5 | `E6_topic5_lowest_layer.png` | `E6_pictures.py` | `layers` |
| 56 | E6.6 | `E6_topic6_opener.png` | `E6_pictures.py` | `openers` |
| 57 | E6.6 | `E6_topic6_long_life.png` | `E6_pictures.py` | `life` |
| 63 | E6.6 | `E6_topic6_report_clock.png` | `E6_pictures.py` | `clock` |
| 65 | Exercise | `E6_exercise_world.jpg` | `E6_webots_pictures.py` |  |
| 66 | Exercise | `E6_exercise_day.png` | `E6_pictures.py` | `day` |
| 68 | Exercise | `E6_exercise_panel_predict.png` | `E6_panel_pictures.py` |  |
| 68 | Exercise | `E6_exercise_panel_map.png` | `E6_panel_pictures.py` |  |
| 69 | Exercise | `E6_exercise_two_runs.gif` | `E6_animations.py` | `runs` |
| 88 | E6.G2 | `E6_G2_zones.png` | `E6_deeper_pictures.py` | `zones` |
| 92 | E6.G4 | `E6_G4_clock_of_33.png` | `E6_deeper_pictures.py` | `clock33` |
| 95 | E6.G5 | `E6_G5_chain_of_certificates.png` | `E6_deeper_pictures.py` | `cert` |
| 98 | E6.G6 | `E6_G6_window.png` | `E6_deeper_pictures.py` | `window` |
| 106 | E6.G9 | `E6_G9_key_roles.png` | `E6_deeper_pictures.py` | `roles` |
| 108 | E6.G10 | `E6_G10_way_of_a_report.png` | `E6_deeper_pictures.py` | `report` |
| 110 | E6.G11 | `E6_G11_chain_of_lines.png` | `E6_deeper_pictures.py` | `hash` |
| 112 | E6.G12 | `E6_G12_dates.png` | `E6_deeper_pictures.py` | `dates` |

The formulas on the slides come from `E6_equations.py`, the charts are made by `E6_deck.js` from the files above.
