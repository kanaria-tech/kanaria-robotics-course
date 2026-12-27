# Lecture C5: code for all figures and animations

- **C5, part 1**: `C5_1_How_Do_You_Find_a_Way.pptx` (105 slides) is built by `C5/C5_part1_deck.js`
- **C5, part 2**: `C5_2_Ways_for_Real_Machines.pptx` (111 slides) is built by `C5/C5_part2_deck.js`
- Exercises: `webots_exercises/C5_1_through_the_labyrinth`, `webots_exercises/C5_2_clean_the_room`

File names: `C5_part1_topic2_name.gif` is used in lecture C5, part 1, topic C5.2, and `C5_part1_G4_name.png` in the Go deeper item C5.G4. New files have no slide number, because slides move. A few older files still carry the slide number of an earlier version; the table below has the current numbers.

Part 1 in this order: `C5_part1_numbers_all.py` (all numbers, writes the `.json` file that the deck reads), the three scripts `C5_part1_pictures_*.py`, `C5_part1_equations.py`, `C5_part1_deck.js`, `C5_part1_book_figures.py`. `C5_part1_code_test.py` tests the two programs that are printed on slides and in the book.

Part 2 in this order: `C5_part2_learned_planning.py` (trains the small networks, needed only once, results in `intermediate/`), `C5_part2_numbers_all.py` (all numbers, writes the `.json` file that the deck reads), the five scripts `C5_part2_pictures_*.py`, `C5_shared_equations.py`, `C5_part2_deck.js`, `C5_part2_book_figures.py`. `C5_part2_code_on_slides.py` holds the five programs that are printed on slides and in the book, and tests them; the deck reads them from this file.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |   | `C5_part1_title_picture.jpg` | `C5_part1_title_picture.py` | all |
| part 1, 6 | C5.1 The shortest way on a map | `C5_part1_slide05_topic1_opener.gif` | `C5_part1_pictures_grid_search.py` | `o1` |
| part 1, 7 | C5.1 The shortest way on a map | `C5_part1_slide06_topic1_fat.gif` | `C5_part1_pictures_grid_search.py` | `fat` |
| part 1, 8 | C5.1 The shortest way on a map | `C5_part1_topic1_sofa.gif` | `C5_part1_pictures_grid_search.py` | `sofa` |
| part 1, 9 | C5.1 The shortest way on a map | `C5_part1_topic1_angles.png` | `C5_part1_pictures_grid_search.py` | `angles` |
| part 1, 10 | C5.1 The shortest way on a map | `C5_part1_topic1_graph.png` | `C5_part1_pictures_grid_search.py` | `graph` |
| part 1, 11 | C5.1 The shortest way on a map | `C5_part1_slide08_topic1_cells.png` | `C5_part1_pictures_grid_search.py` | `cells` |
| part 1, 12 | C5.1 The shortest way on a map | `C5_part1_topic1_neighbours.png` | `C5_part1_pictures_grid_search.py` | `nb` |
| part 1, 13 | C5.1 The shortest way on a map | `C5_part1_topic1_cost_safe.png` | `C5_part1_pictures_grid_search.py` | `cost` |
| part 1, 14 | C5.1 The shortest way on a map | `C5_part1_topic1_cost_quiet.png` | `C5_part1_pictures_grid_search.py` | `cost` |
| part 1, 15 | C5.1 The shortest way on a map | `C5_part1_topic1_water.gif` | `C5_part1_pictures_grid_search.py` | `water` |
| part 1, 16 | C5.1 The shortest way on a map | `C5_part1_topic1_wave.png` | `C5_part1_pictures_grid_search.py` | `wave` |
| part 1, 17 | C5.1 The shortest way on a map | `C5_part1_slide12_topic1_hand.gif` | `C5_part1_pictures_grid_search.py` | `hand` |
| part 1, 19 | C5.1 The shortest way on a map | `C5_part1_topic1_lists.png` | `C5_part1_pictures_grid_search.py` | `byhand` |
| part 1, 21 | C5.1 The shortest way on a map | `C5_part1_topic1_byhand_two.png` | `C5_part1_pictures_grid_search.py` | `byhand` |
| part 1, 22 | C5.1 The shortest way on a map | `C5_part1_topic1_byhand.gif` | `C5_part1_pictures_grid_search.py` | `byhand` |
| part 1, 23 | C5.1 The shortest way on a map | `C5_part1_topic1_byhand_compare.png` | `C5_part1_pictures_grid_search.py` | `byhand` |
| part 1, 24 | C5.1 The shortest way on a map | `C5_part1_topic1_astar.gif` | `C5_part1_pictures_grid_search.py` | `astar` |
| part 1, 25 | C5.1 The shortest way on a map | `C5_part1_slide15_topic1_adm.png` | `C5_part1_pictures_grid_search.py` | `adm` |
| part 1, 26 | C5.1 The shortest way on a map | `C5_part1_topic1_guesses.png` | `C5_part1_pictures_grid_search.py` | `guesses` |
| part 1, 29 | C5.1 The shortest way on a map | `C5_part1_topic1_trap.gif` | `C5_part1_pictures_grid_search.py` | `trap` |
| part 1, 30 | C5.1 The shortest way on a map | `C5_part1_topic1_string.gif` | `C5_part1_pictures_grid_search.py` | `string` |
| part 1, 31 | C5.1 The shortest way on a map | `C5_part1_topic1_string_robot.png` | `C5_part1_pictures_grid_search.py` | `string` |
| part 1, 32 | C5.1 The shortest way on a map | `C5_part1_topic1_repair.gif` | `C5_part1_pictures_grid_search.py` | `repair` |
| part 1, 34 | C5.2 Throw random points | `C5_part1_slide21_topic2_opener.gif` | `C5_part1_pictures_sampling_planners.py` | `o2` |
| part 1, 36 | C5.2 Throw random points | `C5_part1_topic2_prm.gif` | `C5_part1_pictures_sampling_planners.py` | `prm` |
| part 1, 37 | C5.2 Throw random points | `C5_part1_topic2_step.png` | `C5_part1_pictures_sampling_planners.py` | `step` |
| part 1, 38 | C5.2 Throw random points | `C5_part1_topic2_rrt.gif` | `C5_part1_pictures_sampling_planners.py` | `rrt` |
| part 1, 39 | C5.2 Throw random points | `C5_part1_topic2_empty.gif` | `C5_part1_pictures_sampling_planners.py` | `empty` |
| part 1, 40 | C5.2 Throw random points | `C5_part1_topic2_many.png` | `C5_part1_pictures_sampling_planners.py` | `many` |
| part 1, 42 | C5.2 Throw random points | `C5_part1_topic2_star_step.png` | `C5_part1_pictures_sampling_planners.py` | `star_step` |
| part 1, 43 | C5.2 Throw random points | `C5_part1_topic2_star.gif` | `C5_part1_pictures_sampling_planners.py` | `star` |
| part 1, 45 | C5.2 Throw random points | `C5_part1_topic2_cut.png` | `C5_part1_pictures_sampling_planners.py` | `cut` |
| part 1, 46 | C5.2 Throw random points | `C5_part1_topic2_doors.png` | `C5_part1_pictures_sampling_planners.py` | `doors` |
| part 1, 47 | C5.2 Throw random points | `C5_part1_topic2_tests.png` | `C5_part1_pictures_sampling_planners.py` | `tests` |
| part 1, 49 | C5.3 The map does not know the cat | `C5_part1_slide31_topic3_opener.gif` | `C5_part1_pictures_local_planner.py` | `o3` |
| part 1, 51 | C5.3 The map does not know the cat | `C5_part1_topic3_cat.gif` | `C5_part1_pictures_local_planner.py` | `cat` |
| part 1, 52 | C5.3 The map does not know the cat | `C5_part1_topic3_movements.png` | `C5_part1_pictures_local_planner.py` | `movements` |
| part 1, 53 | C5.3 The map does not know the cat | `C5_part1_topic3_fan.png` | `C5_part1_pictures_local_planner.py` | `fan` |
| part 1, 54 | C5.3 The map does not know the cat | `C5_part1_topic3_fan.png` | `C5_part1_pictures_local_planner.py` | `fan` |
| part 1, 55 | C5.3 The map does not know the cat | `C5_part1_topic3_weights.png` | `C5_part1_pictures_local_planner.py` | `weights` |
| part 1, 56 | C5.3 The map does not know the cat | `C5_part1_topic3_person.gif` | `C5_part1_pictures_local_planner.py` | `person` |
| part 1, 57 | C5.3 The map does not know the cat | `C5_part1_topic3_stuck.gif` | `C5_part1_pictures_local_planner.py` | `stuck` |
| part 1, 58 | C5.3 The map does not know the cat | `C5_part1_topic3_newplan.gif` | `C5_part1_pictures_local_planner.py` | `stuck` |
| part 1, 62 | Exercise and summary | `C5_part1_simulation_labyrinth.gif` | `C5_shared_exercise_pictures.py` | `film1` |
| part 1, 63 | Exercise and summary | `C5_part1_exercise_panel_first.png`, `C5_part1_exercise_panel_run.png` | `C5_shared_exercise_pictures.py` | `panel1` |
| part 1, 67 | Exercise and summary | `C5_part1_exercise_corner.png` | `C5_part1_pictures_local_planner.py` | `corner` |
| part 1, 83 | C5.G1 The search as a program | `C5_part1_G1_ties.png` | `C5_part1_pictures_grid_search.py` | `ties` |
| part 1, 86 | C5.G2 When may A* trust its guess? | `C5_part1_G2_reopen.png` | `C5_part1_pictures_grid_search.py` | `reopen` |
| part 1, 91 | C5.G4 Paths at any angle | `C5_part1_G4_any_angle.png` | `C5_part1_pictures_grid_search.py` | `any` |
| part 1, 93 | C5.G5 Vehicles that cannot turn on the spot | `C5_part1_G5_lattice.png` | `C5_part1_pictures_grid_search.py` | `lattice` |
| part 1, 99 | C5.G7 When does RRT* reach the shortest path? | `C5_part1_G7_two_ways.png` | `C5_part1_pictures_sampling_planners.py` | `two` |
| part 1, 100 | C5.G8 Narrow passages | `C5_part1_G8_samplers.png` | `C5_part1_pictures_sampling_planners.py` | `samplers` |
| part 1, 103 | C5.G9 The dynamic window in formulas | `C5_part1_G9_window.png` | `C5_part1_pictures_local_planner.py` | `window` |
| part 1, 105 | C5.G9 The dynamic window in formulas | `C5_part1_G9_time.png` | `C5_part1_pictures_local_planner.py` | `time` |
| part 2, 1 |   | `C5_part2_title_picture.jpg` | `C5_part2_title_picture.py` | all |
| part 2, 5 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_opener.gif` | `C5_part2_pictures_cars.py` | `opener` |
| part 2, 6 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_corners.png` | `C5_part2_pictures_cars.py` | `corners` |
| part 2, 7 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_circle.gif` | `C5_part2_pictures_cars.py` | `circle` |
| part 2, 8 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_predict.png` | `C5_part2_pictures_cars.py` | `predict` |
| part 2, 9 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_two_metres.gif` | `C5_part2_pictures_cars.py` | `two` |
| part 2, 10 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_pieces.png` | `C5_part2_pictures_cars.py` | `pieces` |
| part 2, 11 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_boxes.png` | `C5_part2_pictures_cars.py` | `boxes` |
| part 2, 12 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_carpark.gif` | `C5_part2_pictures_cars.py` | `carpark` |
| part 2, 13 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_guesses.png` | `C5_part2_pictures_cars.py` | `guesses` |
| part 2, 15 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_street.png` | `C5_part2_pictures_cars.py` | `street` |
| part 2, 16 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_prices.png` | `C5_part2_pictures_cars.py` | `prices` |
| part 2, 17 | C5.4 How does a car get into a parking space? | `C5_part2_topic4_between.gif` | `C5_part2_pictures_cars.py` | `between` |
| part 2, 19 | C5.5 How does a way become a smooth movement? | `C5_part2_topic5_opener.gif` | `C5_part2_pictures_smooth.py` | `opener` |
| part 2, 20 | C5.5 How does a way become a smooth movement? | `C5_part2_topic5_improve.gif` | `C5_part2_pictures_smooth.py` | `improve` |
| part 2, 21 | C5.5 How does a way become a smooth movement? | `C5_part2_topic5_wishes.png` | `C5_part2_pictures_smooth.py` | `wishes` |
| part 2, 22 | C5.5 How does a way become a smooth movement? | `C5_part2_topic5_distance.png` | `C5_part2_pictures_smooth.py` | `distance` |
| part 2, 23 | C5.5 How does a way become a smooth movement? | `C5_part2_topic5_stuck.png` | `C5_part2_pictures_smooth.py` | `tries` |
| part 2, 24 | C5.5 How does a way become a smooth movement? | `C5_part2_topic5_tries.gif` | `C5_part2_pictures_smooth.py` | `tries` |
| part 2, 27 | C5.5 How does a way become a smooth movement? | `C5_part2_topic5_speed.gif` | `C5_part2_pictures_smooth.py` | `speed` |
| part 2, 29 | C5.5 How does a way become a smooth movement? | `C5_part2_topic5_ways.png` | `C5_part2_pictures_smooth.py` | `ways` |
| part 2, 31 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_opener.gif` | `C5_part2_pictures_cover.py` | `opener` |
| part 2, 33 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_cleaners.gif` | `C5_part2_pictures_cover.py` | `cleaners` |
| part 2, 35 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_direction.png` | `C5_part2_pictures_cover.py` | `direction` |
| part 2, 36 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_pieces.gif` | `C5_part2_pictures_cover.py` | `pieces` |
| part 2, 37 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_round_trip_start.png` | `C5_part2_pictures_cover.py` | `round_trip` |
| part 2, 38 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_round_trip.gif` | `C5_part2_pictures_cover.py` | `round_trip` |
| part 2, 39 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_overlap.png` | `C5_part2_pictures_cover.py` | `overlap` |
| part 2, 41 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_where.png` | `C5_part2_pictures_cover.py` | `where` |
| part 2, 42 | C5.6 How do you cover the whole floor? | `C5_part2_topic6_field_steps.gif` | `C5_part2_pictures_cover.py` | `field_steps` |
| part 2, 43 | C5.7 How do you plan a route of a thousand kilometres? | `C5_part2_topic7_opener.gif` | `C5_part2_pictures_roads.py` | `opener` |
| part 2, 44 | C5.7 How do you plan a route of a thousand kilometres? | `C5_part2_topic7_building.png` | `C5_part2_pictures_roads.py` | `building` |
| part 2, 45 | C5.7 How do you plan a route of a thousand kilometres? | `C5_part2_topic7_two_answers.png` | `C5_part2_pictures_roads.py` | `two_answers` |
| part 2, 47 | C5.7 How do you plan a route of a thousand kilometres? | `C5_part2_topic7_by_hand.png` | `C5_part2_pictures_roads.py` | `by_hand` |
| part 2, 48 | C5.7 How do you plan a route of a thousand kilometres? | `C5_part2_topic7_shortcuts.gif` | `C5_part2_pictures_roads.py` | `shortcuts` |
| part 2, 49 | C5.7 How do you plan a route of a thousand kilometres? | `C5_part2_topic7_three_plans.png` | `C5_part2_pictures_roads.py` | `three_plans` |
| part 2, 50 | C5.7 How do you plan a route of a thousand kilometres? | `C5_part2_topic7_campus.png` | `C5_part2_pictures_roads.py` | `campus` |
| part 2, 52 | C5.8 Can a network learn to plan? | `C5_part2_topic8_opener.gif` | `C5_part2_pictures_learning.py` | `opener` |
| part 2, 53 | C5.8 Can a network learn to plan? | `C5_part2_topic8_training.png` | `C5_part2_pictures_learning.py` | `training` |
| part 2, 54 | C5.8 Can a network learn to plan? | `C5_part2_topic8_arrows.gif` | `C5_part2_pictures_learning.py` | `arrows` |
| part 2, 55 | C5.8 Can a network learn to plan? | `C5_part2_topic8_wet.png` | `C5_part2_pictures_learning.py` | `wet` |
| part 2, 56 | C5.8 Can a network learn to plan? | `C5_part2_topic8_guess.png` | `C5_part2_pictures_learning.py` | `guess` |
| part 2, 58 | C5.8 Can a network learn to plan? | `C5_part2_topic8_walker.gif` | `C5_part2_pictures_learning.py` | `walker` |
| part 2, 64 | Exercise and summary | `C5_part2_simulation_lanes.gif` | `C5_shared_exercise_pictures.py` | `film2` |
| part 2, 65 | Exercise and summary | `C5_part2_exercise_panel_first.png`, `C5_part2_exercise_panel_run.png` | `C5_shared_exercise_pictures.py` | `panel2` |
| part 2, 83 | C5.G10 The shortest curves for a car | `C5_part2_G10_words.png` | `C5_part2_pictures_cars.py` | `words` |
| part 2, 90 | C5.G12 Testing the whole movement | `C5_part2_G12_swept.png` | `C5_part2_pictures_cars.py` | `swept` |
| part 2, 91 | C5.G12 Testing the whole movement | `C5_part2_G12_steps.png` | `C5_part2_pictures_cars.py` | `steps` |
| part 2, 100 | C5.G15 The best direction for lanes | `C5_part2_G15_width.png` | `C5_part2_pictures_cover.py` | `width` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 C5/C5_part1_pictures_grid_search.py o1
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `C5_facts_and_sources.md` | Facts with their sources |  |
| `C5_part1_book_figures.py` | Figures of the book chapter: frames of the animations, pairs, charts | pictures and animations of part 1, `C5_part1_numbers_all.json` |
| `C5_part1_code_test.py` | Tests the two printed programs (search and local planner) on random maps |  |
| `C5_part1_deck.js` | Builds the PowerPoint file | `C5_part1_numbers_all.json`, pictures, equations |
| `C5_part1_equations.py` | Equations of part 1 in LaTeX, saved as pictures |  |
| `C5_part1_local_planner.py` | Simulation: the local planner with the cat, the person, the shelves |  |
| `C5_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `C5_part1_numbers_all.json` | Results of `C5_part1_numbers_all.py` |  |
| `C5_part1_numbers_all.py` | Calculates all numbers of part 1: searches, trees, repair, samplers, local planner |  |
| `C5_part1_pictures_grid_search.py` | Pictures and animations of C5.1, C5.G1, G2, G4, G5 |  |
| `C5_part1_pictures_local_planner.py` | Pictures and animations of C5.3, C5.G9 and the corner in the exercise |  |
| `C5_part1_pictures_sampling_planners.py` | Pictures and animations of C5.2, C5.G7, G8 |  |
| `C5_part1_planners.py` | Calculation: random trees, RRT*, road map, cutting corners, true shortest ways, Theta*, the sofa (own code) |  |
| `C5_part1_title_picture.py` | Title picture, animations of the topic openers |  |
| `C5_part1_webots_experiments.py`, `C5_part1_webots_results.txt` | Runs all experiments of the exercise C5_1_through_the_labyrinth without Webots (or, with `webots`, in a hidden Webots); the results | `C5_shared_exercise_without_webots.py`, `tools/run_exercise.py` |
| `C5_part2_book_figures.py` | Figures of the book chapter: frames of the animations, pairs, charts | pictures and animations of part 2, `C5_part2_numbers_all.json` |
| `C5_part2_car_models_and_hybrid_a_star.py` | Calculation: car, Dubins and Reeds-Shepp curves (all 48 patterns), hybrid A*, collision test, car parks and yards (own code) |  |
| `C5_part2_code_on_slides.py` | The five programs on the Go deeper slides, with their tests. `simple`: only the special cases, runs with every Python from 3.8 on |  |
| `C5_part2_deck.js` | Builds the PowerPoint file | `C5_part2_numbers_all.json`, `C5_part2_code_on_slides.py`, pictures, equations |
| `C5_part2_learned_planning.py` | Small networks: one guesses for A*, one walks without a search; five trainings of each. Also the arrows and the wet floor |  |
| `C5_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `C5_part2_numbers_all.json` | Results of `C5_part2_numbers_all.py` |  |
| `C5_part2_numbers_all.py` | Calculates all numbers of part 2. Run it with the names of parts to repeat only these. The part `stuck` has to run before the picture `C5_part2_topic5_stuck.png` | `intermediate/` for the part `learned` |
| `C5_part2_pictures_cars.py` | Pictures and animations of C5.4, C5.G10, G12 | `C5_part2_numbers_all.json` |
| `C5_part2_pictures_cover.py` | Pictures and animations of C5.6, C5.G15 |  |
| `C5_part2_pictures_learning.py` | Pictures and animations of C5.8 | `intermediate/` |
| `C5_part2_pictures_roads.py` | Pictures and animations of C5.7 |  |
| `C5_part2_pictures_smooth.py` | Pictures and animations of C5.5 |  |
| `C5_part2_road_networks.py` | Calculation: random cities, Dijkstra, shortcuts (contraction hierarchies), hospital, campus (own code) |  |
| `C5_part2_smooth_paths.py` | Calculation: smoothing with a distance field, many tries, speed profiles with several kinds of limits (own code) |  |
| `C5_part2_title_picture.py` | Title picture, animations of the topic openers |  |
| `C5_part2_webots_experiments.py`, `C5_part2_webots_results.txt` | The same for the exercise C5_2_clean_the_room | the same |
| `C5_shared_equations.py` | Equations of part 2 in LaTeX, saved as pictures |  |
| `C5_shared_exercise_pictures.py` | Pictures of the control panels and films of the exercises, from a hidden Webots | `tools/test_panels.py` |
| `C5_shared_exercise_without_webots.py` | The programs of the two exercises without Webots, one run or a list of settings (same program, same numbers) | `C5_fake_webots/` |
| `C5_shared_planning_library.py` | Simulation or calculation. planning library for the figures of C5 (own code) |  |
| `C5_shared_tool_look_at_gif_frames.py` | Small tool for looking at results. C5_shared_tool_look_at_gif_frames.py out.jpg gif k1,k2.. [gif ks ...] : frames as a contact sheet |  |
| `C5_shared_tool_slide_sheet.py` | Small tool for looking at results |  |
| `C5_fake_webots/` | Stand-in for the Webots library and the control panel, so that the exercises run in plain Python | |
| `intermediate/` | Results of long calculations, so that you do not have to repeat them | |
