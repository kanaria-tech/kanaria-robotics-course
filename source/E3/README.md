# Lecture E3: code for all figures and animations

- **E3**: `E3_What_If_It_Goes_Wrong.pptx` (118 slides) is built by `E3/E3_deck.js`
- Chapter: `../book/chapters/E3.tex`, figures in `../book/fig/E3/`, made by `E3/E3_book_figures.py`
- Exercise: `webots_exercises/E3_guardian`

File names: `E3_topic5_name.gif` belongs to topic E3.5, `E3_G6_name.png` to the Go deeper item E3.G6. Older files have a slide number in the name (`E3_slide14_topic2_name.gif`). This is the number of the first version of the deck, not of the present one.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 |   | `E3_title_picture.jpg` | `E3_title_picture_and_opener_animations.py` | `hero` |
| 3 | Opening | `E3_slide03_opening_helper.png` | `E3_title_picture_and_opener_animations.py` | `port` |
| 5 | E3.1 Risk and standards | `E3_slide04_topic1_opener.gif` | `E3_title_picture_and_opener_animations.py` | `o1` |
| 8 | E3.1 Risk and standards | `E3_topic1_risk_map.gif` | `E3_figures_risk_and_protection.py` | `riskmap` |
| 9 | E3.1 Risk and standards | `E3_topic1_three_questions.png` | `E3_figures_risk_and_protection.py` | `questions` |
| 11 | E3.1 Risk and standards | `E3_slide08_topic1_stop.gif` | `E3_animations_stopping_and_testing.py` | `stop` |
| 12 | E3.1 Risk and standards | `E3_slide09_topic1_walk.gif` | `E3_animations_stopping_and_testing.py` | `walk` |
| 13 | E3.1 Risk and standards | `E3_topic1_soft_cover.gif` | `E3_figures_risk_and_protection.py` | `cover` |
| 18 | E3.2 Testing | `E3_slide14_topic2_opener.gif` | `E3_animations_learning_privacy_shield_recording.py` | `o2` |
| 22 | E3.2 Testing | `E3_topic2_three_crossings.gif` | `E3_figures_risk_and_protection.py` | `crossings` |
| 23 | E3.2 Testing | `E3_slide17_topic2_scen.gif` | `E3_animations_stopping_and_testing.py` | `scen` |
| 24 | E3.2 Testing | `E3_slide18_topic2_hunt.gif` | `E3_animations_learning_privacy_shield_recording.py` | `hunt` |
| 26 | E3.2 Testing | `E3_slide20_topic2_tempe.gif` | `E3_animations_stopping_and_testing.py` | `tempe` |
| 29 | E3.2 Testing | `E3_slide21_topic2_cheese.gif` | `E3_animations_stopping_and_testing.py` | `cheese` |
| 31 | E3.3 Ethics | `E3_slide23_topic3_opener.gif` | `E3_animations_learning_privacy_shield_recording.py` | `o3` |
| 35 | E3.3 Ethics | `E3_slide25_topic3_priv.gif` | `E3_animations_learning_privacy_shield_recording.py` | `priv` |
| 37 | E3.3 Ethics | `E3_topic3_average.png` | `E3_figures_risk_and_protection.py` | `average` |
| 42 | E3.4 Law | `E3_slide29_topic4_opener.gif` | `E3_title_picture_and_opener_animations.py` | `o4` |
| 44 | E3.4 Law | `E3_slide03_opening_helper.png` | `E3_title_picture_and_opener_animations.py` | `port` |
| 45 | E3.4 Law | `E3_topic4_timeline.png` | `E3_figures_risk_and_protection.py` | `timeline` |
| 51 | E3.5 Can the protection fail? | `E3_topic5_opener.gif` | `E3_figures_risk_and_protection.py` | `o5` |
| 53 | E3.5 Can the protection fail? | `E3_topic5_broken_wire.gif` | `E3_figures_risk_and_protection.py` | `wire` |
| 54 | E3.5 Can the protection fail? | `E3_topic5_hidden_fault.gif` | `E3_figures_risk_and_protection.py` | `hidden` |
| 56 | E3.5 Can the protection fail? | `E3_topic5_common_cause.gif` | `E3_figures_risk_and_protection.py` | `common` |
| 59 | E3.5 Can the protection fail? | `E3_topic5_claim.png` | `E3_figures_risk_and_protection.py` | `claim` |
| 61 | E3.6 Who watches the network? | `E3_slide36_topic6_opener.gif` | `E3_title_picture_and_opener_animations.py` | `o6` |
| 64 | E3.6 Who watches the network? | `E3_slide38_topic6_heat.png` | `E3_pictures.py` | `heat` |
| 67 | E3.6 Who watches the network? | `E3_slide41_topic6_cbf.gif` | `E3_animations_learning_privacy_shield_recording.py` | `cbf` |
| 72 | Exercise and end | `E3_exercise_world.png` | `E3_panel_pictures.py` | `world` |
| 76 | Exercise and end | `E3_slide45_simulation_rec.gif` | `E3_animations_learning_privacy_shield_recording.py` | `rec` |
| 77 | Exercise and end | `E3_slide47_simulation_trips.png` | `E3_pictures.py` | `trips` |
| 97 | E3.G4 Required and achieved level | `E3_G4_levels.png` | `E3_figures_risk_and_protection.py` | `levels` |
| 100 | E3.G5 One, two and tested channels | `E3_G5_architectures.png` | `E3_figures_risk_and_protection.py` | `archi` |
| 104 | E3.G6 Validation and a safety case | `E3_G6_safety_case.png` | `E3_figures_risk_and_protection.py` | `case` |
| 110 | E3.G8 Safety filters without a solution | `E3_G8_no_solution.png` | `E3_figures_risk_and_protection.py` | `nosol` |

Not on a slide any more: `E3_notonslide_fleet.gif` (part `fleet`) and `E3_notonslide_o5.gif` (part `o5`) of `E3_animations_learning_privacy_shield_recording.py`, a robot under attack. They are kept for lecture E6; the files themselves have to be made again with these part names.

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 E3/E3_figures_risk_and_protection.py wire hidden
```

## The numbers

`E3_numbers.py` calculates every number of the deck and the chapter that does not come from a source, and prints it with its formula: stopping distances, the walking person, the force of a contact, the rule of three, miles, hidden faults, two channels, the safety filter. Results: `E3_numbers.json` and `E3_chart_data.json`. Change an assumption there first, then the text.

`E3_webots_experiments.py` runs the exercise with all settings of the table "What we measured" and writes `E3_webots_results.json`. With the word `trips` it runs a temporary copy that also writes place and speed of the cart, for the picture of slide 77 (`E3_webots_trips.json`). It starts Webots without a window, through `tools/run_exercise.py`. The exercise itself is not changed.

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `E3_deck.js` | Builds the PowerPoint file | `E3_chart_data.json`, pictures, animations |
| `E3_numbers.py` | All calculated numbers of deck and chapter |  |
| `E3_numbers.json`, `E3_chart_data.json` | Its results |  |
| `E3_figures_risk_and_protection.py` | Risk map, three questions, soft cover, three crossings, average, timeline, all pictures of E3.5, pictures of G4, G5, G6, G8 | `E3_numbers.py` |
| `E3_animations_stopping_and_testing.py` | Stopping, walking person, scenario maps, Tempe, layers | `E3_numbers.py` |
| `E3_animations_learning_privacy_shield_recording.py` | Search, privacy, safety filter, two openers, the recording of the exercise | `E3_scenario_search.py` |
| `E3_title_picture_and_opener_animations.py` | Title picture, helper robot, three openers | `E3_helper_robot_model.py` |
| `E3_pictures.py` | Heat maps of the network, trips of the exercise | `E3_learned_driver.json`, `E3_webots_trips.json` |
| `E3_book_figures.py` | Frames of the animations and three charts for the book | all animations |
| `E3_equations.py` | Equations in LaTeX, saved as pictures |  |
| `E3_helper_robot_model.py` | The helper: Menagerie model `pal_tiago` with a tray, and a person made of simple shapes |  |
| `E3_scenario_test.py` | A cart at 1.5 m/s, a person steps out of a door: one crossing, calculated for many settings at once |  |
| `E3_scenario_search.py` | Random tests and a search near the worst crossings |  |
| `E3_train_learned_driver.py` | Trains the small network that copies a simulated driver and learns a wrong habit at door 3 |  |
| `E3_learned_driver.json` | The trained network |  |
| `E3_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `E3_panel_pictures.py` | Pictures of the control panel, `E3_exercise_panel_first.png` and `_run.png` |  |
| `E3_exercise_without_webots.py`, `E3_fake_webots/` | The exercise in plain Python, with a stand-in for the Webots library |  |
| `E3_exercise_many_runs.py`, `E3_exercise_many_runs.json` | The exercise with ten other sets of random numbers, without Webots |  |
| `E3_webots_experiments.py`, `E3_webots_results.json`, `E3_webots_trips.json` | All experiments of the exercise and the speed along the lane, measured in Webots |  |
| `E3_facts_and_sources.md` | Facts with their sources, and what was not opened |  |
