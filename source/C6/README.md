# Lecture C6: code for all figures and animations

- **C6, part 1**: `C6_1_Who_Decides_What_Happens_Next.pptx` (116 slides) is built by `C6/C6_part1_deck.js`
- **C6, part 2**: `C6_2_Thinking_Ahead.pptx` (103 slides) is built by `C6/C6_part2_deck.js`
- Exercises: `webots_exercises/C6_1_room_service`, `webots_exercises/C6_2_tea_time`

File names: `C6_part1_topic2_name.gif` belongs to lecture C6, part 1, topic C6.2; `C6_part1_G7_name.png` to the Go deeper item C6.G7. Older files have a slide number in the name (`C6_part1_slide14_topic2_name.gif`). This is the number of the first version; the table has the present one.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |   | `C6_part1_title_picture.jpg` | `C6_shared_title_pictures.py` | `h1` |
| part 1, 3 | Opening | `C6_part1_opening_robot.png` | `C6_part1_pictures_and_animations.py` | `robot` |
| part 1, 7 | C6.1 Architectures | `C6_part1_slide05_topic1_opener.gif` | `C6_shared_opener_animations_part1_and_recordings.py` | `o1` |
| part 1, 9 | C6.1 Architectures | `C6_part1_topic1_thinking_and_walking.gif` | `C6_part1_pictures_and_animations.py` | `think` |
| part 1, 11 | C6.1 Architectures | `C6_part1_slide08_topic1_archi.gif` | `C6_part1_animations_layers_and_behaviour_trees.py` | `archi` |
| part 1, 13 | C6.1 Architectures | `C6_part1_topic1_three_clocks.gif` | `C6_part1_pictures_and_animations.py` | `clocks` |
| part 1, 22 | C6.2 State machines and behaviour trees | `C6_part1_slide14_topic2_opener.gif` | `C6_shared_opener_animations_part1_and_recordings.py` | `o2` |
| part 1, 24 | C6.2 State machines and behaviour trees | `C6_part1_topic2_state_machine.gif` | `C6_part1_pictures_and_animations.py` | `machine` |
| part 1, 25 | C6.2 State machines and behaviour trees | `C6_part1_topic2_more_arrows.gif` | `C6_part1_pictures_and_animations.py` | `arrows` |
| part 1, 31 | C6.2 State machines and behaviour trees | `C6_part1_slide19_topic2_tick.gif` | `C6_part1_animations_layers_and_behaviour_trees.py` | `tick` |
| part 1, 33 | C6.2 State machines and behaviour trees | `C6_part1_topic2_battery_guard.gif` | `C6_part1_pictures_and_animations.py` | `guard` |
| part 1, 37 | C6.2 State machines and behaviour trees | `C6_part1_topic2_more_branches.gif` | `C6_part1_pictures_and_animations.py` | `branches` |
| part 1, 42 | C6.3 One reading on its way | `C6_part1_slide25_topic3_opener.gif` | `C6_shared_opener_animations_part1_and_recordings.py` | `o3` |
| part 1, 44 | C6.3 One reading on its way | `C6_part1_topic3_guest.gif` | `C6_part1_pictures_and_animations.py` | `guest` |
| part 1, 46 | C6.3 One reading on its way | `C6_part1_topic3_half_a_period.png` | `C6_part1_pictures_and_animations.py` | `wait` |
| part 1, 58 | C6.7 Faults and recovery | `C6_part1_slide33_topic7_opener.gif` | `C6_shared_opener_animations_part1_and_recordings.py` | `o7` |
| part 1, 63 | C6.7 Faults and recovery | `C6_part1_topic7_ladder.gif` | `C6_part1_pictures_and_animations.py` | `ladder` |
| part 1, 68 | C6.7 Faults and recovery | `C6_part1_topic7_thousand_orders.png` | `C6_part1_pictures_and_animations.py` | `orders` |
| part 1, 72 |  This week in simulation | `C6_part1_slide41_simulation_sim1.gif` | `C6_shared_opener_animations_part1_and_recordings.py` | `sim1` |
| part 1, 105 | C6.G7 The delay of a chain, exactly | `C6_part1_G7_four_clocks.png` | `C6_part1_pictures_and_animations.py` | `chain` |
| part 2, 1 |   | `C6_part2_title_picture.jpg` | `C6_shared_title_pictures.py` | `h2` |
| part 2, 3 | Opening | `C6_part2_opening_kitchen.png` | `C6_part2_pictures_and_animations.py` | `kitchen` |
| part 2, 6 | C6.4 Warehouse robot and self-driving car | `C6_part2_slide04_topic4_opener.gif` | `C6_part2_opener_animations.py` | `o4` |
| part 2, 7 | C6.4 Warehouse robot and self-driving car | `C6_part2_topic4_ware.gif` | `C6_part2_pictures_and_animations.py` | `ware` |
| part 2, 8 | C6.4 Warehouse robot and self-driving car | `C6_part2_topic4_reserved_squares.gif` | `C6_part2_pictures_and_animations.py` | `reserve` |
| part 2, 11 | C6.4 Warehouse robot and self-driving car | `C6_part2_topic4_wifi_off.gif` | `C6_part2_pictures_and_animations.py` | `wifi` |
| part 2, 14 | C6.4 Warehouse robot and self-driving car | `C6_part2_topic4_futures.gif` | `C6_part2_pictures_and_animations.py` | `futures` |
| part 2, 15 | C6.4 Warehouse robot and self-driving car | `C6_part2_topic4_average.png` | `C6_part2_pictures_and_animations.py` | `average` |
| part 2, 16 | C6.4 Warehouse robot and self-driving car | `C6_part2_topic4_sample.gif` | `C6_part2_pictures_and_animations.py` | `sample` |
| part 2, 20 | C6.5 Task planning | `C6_part2_slide17_topic5_opener.gif` | `C6_part2_opener_animations.py` | `o5` |
| part 2, 23 | C6.5 Task planning | `C6_part2_topic5_sentences.gif` | `C6_part2_pictures_and_animations.py` | `sentences` |
| part 2, 26 | C6.5 Task planning | `C6_part2_topic5_search.gif` | `C6_part2_pictures_and_animations.py` | `search` |
| part 2, 27 | C6.5 Task planning | `C6_part2_topic5_walk.png` | `C6_part2_pictures_and_animations.py` | `kitchen` |
| part 2, 34 | C6.5 Task planning | `C6_part2_topic5_replan.gif` | `C6_part2_pictures_and_animations.py` | `replan` |
| part 2, 35 | C6.5 Task planning | `C6_part2_topic5_geometry.gif` | `C6_part2_pictures_and_animations.py` | `geom` |
| part 2, 38 | C6.6 Language models as planners | `C6_part2_slide26_topic6_opener.gif` | `C6_part2_opener_animations.py` | `o6` |
| part 2, 43 | C6.6 Language models as planners | `C6_part2_topic6_tools.gif` | `C6_part2_pictures_and_animations.py` | `tools` |
| part 2, 48 | C6.6 Language models as planners | `C6_part2_topic6_check.gif` | `C6_part2_pictures_and_animations.py` | `check` |
| part 2, 58 |  This week in simulation | `C6_part2_exercise_tea_time.gif` | `C6_part2_pictures_and_animations.py` | `exercise` |
| part 2, 59 |  This week in simulation | `C6_part2_exercise_panel_first.png`, `C6_part2_exercise_panel_run.png` | `C6_shared_exercise_pictures.py` | `panel2` |
| part 2, 87 | C6.G15 Task and motion planning with samples | `C6_part2_G15_shelf.png` | `C6_part2_pictures_and_animations.py` | `shelf` |
| part 2, 90 | C6.G16 Watching a running plan | `C6_part2_G16_what_matters.png` | `C6_part2_pictures_and_animations.py` | `matters` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 C6/C6_shared_title_pictures.py h1
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `C6_facts_and_sources.md` | Facts with their sources |  |
| `C6_part1_animations_layers_and_behaviour_trees.py` | Pictures and animations |  |
| `C6_part1_animations_reaction_time_and_fault_ladder.py` | Pictures and animations |  |
| `C6_part1_book_figures.py` | Figures of the book chapter C6_1 | results of `C6_part1_numbers.py` and the animations |
| `C6_part1_chart_data.json` | Calculates numbers for charts and text |  |
| `C6_part1_chart_data.py` | Calculates numbers for charts and text | `C6_part1_latency_simulation.py` |
| `C6_part1_deck.js` | Builds the PowerPoint file |  |
| `C6_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C6_part1_latency_simulation.json` | Results |  |
| `C6_part1_latency_simulation.py` | Simulation or calculation. one reading on its way from the laser to the wheels: 10,000 random moments. All numbers of C6.3 come from here. |  |
| `C6_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `C6_part1_numbers.py`, `C6_part1_numbers.json` | All numbers of part 1: delays, stopping ways, alarms, reliability, two robots, fleet. The assumptions stand in the file. |  |
| `C6_part1_pictures_and_animations.py`, `C6_part1_chattering.json` | New pictures and animations of part 1; the measured run with a reactive Fallback |  |
| `C6_part1_webots_variants.py` | The trees of the six experiments of C6_1, run without Webots (all) or in a hidden Webots (`real 3`: experiment 3) | `tools/run_exercise.py` |
| `C6_part2_book_figures.py` | Figures of the book chapter C6_2 | results of `C6_part2_numbers.py`, the pictures and animations |
| `C6_part2_car.py` | Calculation: thirty ideas, five times a second; the person at the kerb with three futures |  |
| `C6_part2_deck.js` | Builds the PowerPoint file |  |
| `C6_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C6_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `C6_part2_measure_exercise.py`, `C6_part2_webots_results.json` | Runs all variants of the exercise C6_2_tea_time without Webots (option `webots`: compares with a hidden Webots); what the program prints | `C6_fake_webots/` |
| `C6_part2_numbers.py`, `C6_part2_numbers.json` | All numbers of part 2: plans, states, estimates, stages, shelves, beliefs, prices, the SayCan example. With Fast Downward if it is installed (see the first lines of the file) | `C6_part2_planners.py`, `C6_part2_car.py` |
| `C6_part2_opener_animations.py` | Title picture, animations of the topic openers |  |
| `C6_part2_pictures_and_animations.py` | All other pictures and animations of part 2 | `C6_part2_planners.py`, `C6_part2_car.py` |
| `C6_part2_planners.py` | The planner of the exercise with other estimates and with stages, the checker, regression, a behaviour tree built backwards from the goal, the shelf with task and motion planning, the PDDL files |  |
| `C6_shared_equations.py` | Equations of part 1 in LaTeX, saved as pictures (part 2: `C6_part2_equations.py`) |  |
| `C6_shared_exercise_pictures.py` | Pictures of the control panels of both exercises, from a hidden Webots | `C5/C5_shared_exercise_pictures.py`, `tools/run_exercise.py` |
| `C6_shared_opener_animations_part1_and_recordings.py` | Title picture, animations of the topic openers |  |
| `C6_shared_title_pictures.py` | Title picture, animations of the topic openers |  |
| `C6_shared_webots_batch.py` | Runs the Webots exercise with other settings. many variants in ONE Webots session: after each report the controller file is changed and the world reloaded. Old: it starts Webots outside the queue; use `tools/run_exercise.py`. |  |
| `C6_fake_webots/` | Stand-in for the Webots library and the control panel, so that the exercise runs in plain Python | |
