# Lecture C2: code for all figures and animations

- **C2, part 1**: `C2_1_What_Is_Inside_a_Simulator.pptx` (93 slides) is built by `C2/C2_part1_deck.js`
- **C2, part 2**: `C2_2_Can_You_Trust_a_Simulation.pptx` (99 slides) is built by `C2/C2_part2_deck.js`
- Exercises: `webots_exercises/C2_1_your_simulator`, `webots_exercises/C2_2_two_worlds`

File names: `C2_part1_topic1_by_hand.gif` is used in lecture C2, part 1, topic C2.1, and `C2_part1_G4_cup.png` in the Go deeper item C2.G4. New files have no slide number, because slides move. Older files still carry the number that the slide had in the first edition; the table shows where they are now.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |  | `C2_part1_title_picture.jpg` | `C2_part1_title_picture.py` | all |
| part 1, 2 | Opening | `C2_part1_slide02_opening_road1.jpg` | - | note: small cut-out of another picture of this lecture; the command that cut it was not kept |
| part 1, 2 | Opening | `C2_part1_slide02_opening_road2.jpg` | - | note: small cut-out of another picture of this lecture; the command that cut it was not kept |
| part 1, 2 | Opening | `C2_part1_slide02_opening_road3.jpg` | - | note: small cut-out of another picture of this lecture; the command that cut it was not kept |
| part 1, 3 | Opening | `C2_part1_opening_result.png` | `C2_part1_ball_and_floor.py` | `result` |
| part 1, 6 | C2.1 Inside a simulator | `C2_part1_slide04_topic1_opener.gif` | `C2_part1_animations_3d.py` | `o1` |
| part 1, 8 | C2.1 Inside a simulator | `C2_part1_topic1_by_hand.gif` | `C2_part1_ball_and_floor.py` | `by_hand` |
| part 1, 9 | C2.1 Inside a simulator | `C2_part1_topic1_three_steps.gif` | `C2_part1_ball_and_floor.py` | `three_steps` |
| part 1, 10 | C2.1 Inside a simulator | `C2_part1_slide06_topic1_state.gif` | `C2_part1_animations_3d.py` | `state` |
| part 1, 11 | C2.1 Inside a simulator | `C2_part1_slide07_topic1_pend.gif` | `C2_part1_animations_2d.py` | `pend` |
| part 1, 13 | C2.1 Inside a simulator | `C2_part1_slide09_topic1_go2_visc.png` | `C2_part1_title_picture.py` | note: cut out of C2_notonslide_go2_vis.png; the command that cut it was not kept |
| part 1, 13 | C2.1 Inside a simulator | `C2_part1_slide09_topic1_go2_colc.png` | `C2_part1_title_picture.py` | note: cut out of C2_notonslide_go2_col.png; the command that cut it was not kept |
| part 1, 14 | C2.1 Inside a simulator | `C2_part1_slide10_topic1_coll.gif` | `C2_part1_animations_2d.py` | `coll` |
| part 1, 15 | C2.1 Inside a simulator | `C2_part1_topic1_three_floors.gif` | `C2_part1_ball_and_floor.py` | `three_floors` |
| part 1, 17 | C2.1 Inside a simulator | `C2_part1_slide08_topic1_tower.gif` | `C2_part1_animations_3d.py` | `tower` |
| part 1, 19 | C2.1 Inside a simulator | `C2_part1_slide12_topic1_slope.gif` | `C2_part1_animations_3d.py` | `slope` |
| part 1, 20 | C2.1 Inside a simulator | `C2_part1_slide13_topic1_tunnel.gif` | `C2_part1_animations_2d.py` | `tunnel` |
| part 1, 21 | C2.1 Inside a simulator | `C2_part1_slide14_topic1_depth_ideal.jpg` | `C2_shared_pictures_and_recordings.py` | `sens` |
| part 1, 21 | C2.1 Inside a simulator | `C2_part1_slide14_topic1_depth_real.jpg` | `C2_shared_pictures_and_recordings.py` | `sens` |
| part 1, 23 | C2.1 Inside a simulator | `C2_part1_topic1_other_floor.gif` | `C2_part1_ball_and_floor.py` | `other_floor` |
| part 1, 25 | C2.2 Choosing a simulator | `C2_part1_slide16_topic2_opener.gif` | `C2_part1_opener_animations_and_mistakes.py` | `o2` |
| part 1, 33 | C2.4 Building a world and a robot | `C2_part1_slide23_topic4_opener.gif` | `C2_part1_opener_animations_and_mistakes.py` | `o3` |
| part 1, 34, 36 | C2.4 Building a world and a robot | `C2_part1_slide24_topic4_b1.jpg` | `C2_shared_pictures_and_recordings.py` | `build` |
| part 1, 34, 36 | C2.4 Building a world and a robot | `C2_part1_slide24_topic4_b2.jpg` | `C2_shared_pictures_and_recordings.py` | `build` |
| part 1, 34 | C2.4 Building a world and a robot | `C2_part1_slide24_topic4_b3.jpg` | `C2_shared_pictures_and_recordings.py` | `build` |
| part 1, 34 | C2.4 Building a world and a robot | `C2_part1_slide24_topic4_b4.jpg` | `C2_shared_pictures_and_recordings.py` | `build` |
| part 1, 34 | C2.4 Building a world and a robot | `C2_part1_slide24_topic4_b5.jpg` | `C2_shared_pictures_and_recordings.py` | `build` |
| part 1, 34, 40 | C2.4 Building a world and a robot | `C2_part1_slide24_topic4_b6.jpg` | `C2_shared_pictures_and_recordings.py` | `build` |
| part 1, 37 | C2.4 Building a world and a robot | `C2_part1_slide26_topic4_roll.gif` | `C2_part1_animations_3d.py` | `roll` |
| part 1, 43 | C2.4 Building a world and a robot | `C2_part1_slide30_topic4_mist.gif` | `C2_part1_opener_animations_and_mistakes.py` | `mist` |
| part 1, 48 | Exercise and wrap-up | `C2_part1_slide34_simulation_ex1.gif` | `C2_shared_pictures_and_recordings.py` | `ex` |
| part 1, 49 | Exercise and wrap-up | `C2_part1_exercise_panel.png`, `C2_part1_exercise_panel_run.png` | `C2_part1_panel_pictures.py` | all |
| part 1, 70 | Go deeper, C2.G2 | `C2_part1_G2_loops.png` | `C2_part1_deeper_pictures.py` | `loops` |
| part 1, 73 | Go deeper, C2.G3 | `C2_part1_G3_cones.png` | `C2_part1_deeper_pictures.py` | `cones` |
| part 1, 76 | Go deeper, C2.G4 | `C2_part1_G4_sweep.png` | `C2_part1_deeper_pictures.py` | `sweep` |
| part 1, 77 | Go deeper, C2.G4 | `C2_part1_G4_cup.png` | `C2_part1_deeper_pictures.py` | `cup` |
| part 1, 79 | Go deeper, C2.G5 | `C2_part1_G5_two_ways.png` | `C2_part1_deeper_pictures.py` | `two_ways` |
| part 1, 93 | Go deeper, C2.G10 | `C2_part1_G10_chaos.png` | `C2_part1_deeper_pictures.py` | `chaos` |
| part 2, 1 |  | `C2_part2_title_picture.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `grid` |
| part 2, 2 | Opening | `C2_part2_slide02_opening_road4.jpg` | - | note: small cut-out of another picture of this lecture; the command that cut it was not kept |
| part 2, 2 | Opening | `C2_part2_slide02_opening_road5.jpg` | - | note: small cut-out of another picture of this lecture; the command that cut it was not kept |
| part 2, 2 | Opening | `C2_part2_slide02_opening_road6.jpg` | - | note: small cut-out of another picture of this lecture; the command that cut it was not kept |
| part 2, 3, 59 | Opening | `C2_part2_slide33_simulation_ex2.gif` | `C2_shared_pictures_and_recordings.py` | `ex2` |
| part 2, 7 | C2.3 From simulation to reality | `C2_part2_topic3_opener.gif` | `C2_part2_title_picture_and_animations_3d.py` | `s1` |
| part 2, 8 | C2.3 From simulation to reality | `C2_part2_topic3_search.gif` | `C2_part2_animations_2d.py` | `search` |
| part 2, 10 | C2.3 From simulation to reality | `C2_part2_topic3_two.gif` | `C2_part2_animations_2d.py` | `two` |
| part 2, 16 | C2.3 From simulation to reality | `C2_part2_topic3_old_news.gif` | `C2_part2_animations_2d.py` | `news` |
| part 2, 18 | C2.3 From simulation to reality | `C2_part2_topic3_push.gif` | `C2_part2_animations_2d.py` | `push` |
| part 2, 20 | C2.3 From simulation to reality | `C2_part2_topic3_fit.gif` | `C2_part2_animations_2d.py` | `fit` |
| part 2, 21 | C2.3 From simulation to reality | `C2_part2_topic3_other_movement.png` | `C2_part2_animations_2d.py` | `other` |
| part 2, 24 | C2.3 From simulation to reality | `C2_part2_topic3_many.gif` | `C2_part2_animations_2d.py` | `many` |
| part 2, 29 | C2.3 From simulation to reality | `C2_part2_topic3_adapt.gif` | `C2_part2_animations_2d.py` | `adapt` |
| part 2, 32 | C2.3 From simulation to reality | `C2_part2_topic3_three_dog.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `three` |
| part 2, 32 | C2.3 From simulation to reality | `C2_part2_topic3_three_hand.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `three` |
| part 2, 32 | C2.3 From simulation to reality | `C2_part2_topic3_three_drone.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `three` |
| part 2, 35 | C2.5 Synthetic data | `C2_part2_slide17_topic5_opener.gif` | `C2_part2_title_picture_and_animations_3d.py` | `s2` |
| part 2, 38 | C2.5 Synthetic data | `C2_part2_slide19_topic5_lab1.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `lab` |
| part 2, 38 | C2.5 Synthetic data | `C2_part2_slide19_topic5_lab2.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `lab` |
| part 2, 38 | C2.5 Synthetic data | `C2_part2_slide19_topic5_lab3.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `lab` |
| part 2, 38 | C2.5 Synthetic data | `C2_part2_slide19_topic5_lab4.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `lab` |
| part 2, 39 | C2.5 Synthetic data | `C2_part2_slide20_topic5_grid.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `grid` |
| part 2, 40 | C2.5 Synthetic data | `C2_part2_slide21_topic5_k1.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `grid` |
| part 2, 40 | C2.5 Synthetic data | `C2_part2_slide21_topic5_k2.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `grid` |
| part 2, 40 | C2.5 Synthetic data | `C2_part2_slide21_topic5_k3.jpg` | `C2_part2_title_picture_and_animations_3d.py` | `grid` |
| part 2, 42 | C2.5 Synthetic data | `C2_part2_topic5_found.jpg` | `C2_part2_cup_finder_pictures.py` | `found` |
| part 2, 43 | C2.5 Synthetic data | `C2_part2_topic5_photos.png` | `C2_part2_cup_finder_pictures.py` | `photos` |
| part 2, 44 | C2.5 Synthetic data | `C2_part2_topic5_rooms.png` | `C2_part2_cup_finder_pictures.py` | `rooms` |
| part 2, 47 | C2.6 Digital twins and hardware in the loop | `C2_part2_slide25_topic6_opener.gif` | `C2_part2_title_picture_and_animations_3d.py` | `s3` |
| part 2, 52 | C2.6 Digital twins and hardware in the loop | `C2_part2_slide28_topic6_wear.gif` | `C2_part2_animations_2d.py` | `wear` |
| part 2, 54 | C2.6 Digital twins and hardware in the loop | `C2_part2_topic6_hil.gif` | `C2_part2_title_picture_and_animations_3d.py` | `hil` |
| part 2, 56 | C2.6 Digital twins and hardware in the loop | `C2_part2_topic6_two_robots.gif` | `C2_part2_title_picture_and_animations_3d.py` | `robots` |
| part 2, 57 | C2.6 Digital twins and hardware in the loop | `C2_part2_slide31_topic6_rt.gif` | `C2_part2_animations_2d.py` | `rt` |
| part 2, 60 | Exercise and wrap-up | `C2_part2_exercise_panel.png`, `C2_part2_exercise_panel_run.png` | `C2_panel_pictures.py` | all |
| part 2, 78 | Go deeper, C2.G11 | `C2_part2_G11_clouds.png` | `C2_part2_deeper_pictures.py` | `clouds` |
| part 2, 79 | Go deeper, C2.G12 | `C2_part2_G12_movements.png` | `C2_part2_deeper_pictures.py` | `movements` |
| part 2, 83 | Go deeper, C2.G14 | `C2_part2_G14_residuals.png` | `C2_part2_deeper_pictures.py` | `residuals` |
| part 2, 86 | Go deeper, C2.G15 | `C2_part2_G15_late_brake.png` | `C2_part2_deeper_pictures.py` | `brake` |
| part 2, 89 | Go deeper, C2.G17 | `C2_part2_G17_ranges.png` | `C2_part2_deeper_pictures.py` | `ranges` |
| part 2, 91 | Go deeper, C2.G18 | `C2_part2_G18_mass.png` | `C2_part2_deeper_pictures.py` | `mass` |
| part 2, 93 | Go deeper, C2.G19 | `C2_part2_G19_intervals.png` | `C2_part2_deeper_pictures.py` | `intervals` |
| part 2, 97 | Go deeper, C2.G21 | `C2_part2_G21_alarm.png` | `C2_part2_deeper_pictures.py` | `alarm` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 C2/C2_part1_animations_3d.py o1
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `C2_facts_and_sources.md` | Facts with their sources |  |
| `C2_part1_animations_2d.py` | Animations drawn in the plane: pendulums, search for contacts, ball and wall |  |
| `C2_part1_animations_3d.py` | Animations calculated with MuJoCo: bowl, flying cup, ramp, tower, rollers | `C2_part1_scenes.py` |
| `C2_part1_ball_and_floor.py` | Animations of the running example: fall by hand, three step sizes, three floors, a cart on three floors, and the curve of slide 3 | `C2_part1_scenes.py` |
| `C2_part1_book_figures.py` | Figures and small charts of the book chapter C2_1 | the finished animations and pictures, `C2_part1_chart_data.json` |
| `C2_part1_chart_data.json` | Results of `C2_part1_numbers.py` and `C2_part1_deeper_numbers.py` for the charts |  |
| `C2_part1_deck.js` | Builds the PowerPoint file | the finished animations and pictures, `C2_part1_chart_data.json` |
| `C2_part1_deeper_numbers.py` | All measurements of the Go deeper items C2.G1 to C2.G10 |  |
| `C2_part1_deeper_pictures.py` | Pictures of the Go deeper items | `C2_part1_deeper_numbers.py` |
| `C2_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C2_part1_make_webots_worlds.py` | Writes the worlds step_1.wbt to step_6.wbt of the Webots exercise, and first_drive.py |  |
| `C2_part1_panel_pictures.py` | Photographs the control panel of the exercise of part 1, without showing a result | slides, book |
| `C2_part1_numbers.py` | All numbers of the main slides, calculated again: fall, exercise, pendulum, friction, computing time, inertia, five tests |  |
| `C2_part1_opener_animations_and_mistakes.py` | Openers of C2.2 and C2.4, the three accidents | `C2_part1_animations_3d.py` |
| `C2_part1_scenes.py` | Scenes that several scripts use (dog, bowl, cart, floors) |  |
| `C2_part1_title_picture.py` | Title picture, robot dog for the two shapes |  |
| `C2_part1_webots_tests/` | Two Webots worlds with their controllers: the five tests (`cart.wbt`) and friction in four directions (`slide.wbt`). Run: `python3 tools/run_exercise.py C2/C2_part1_webots_tests --world cart.wbt --until END` |  |
| `C2_panel_pictures.py` | Photographs the control panel of the exercise of part 2, without showing a result | slides, book |
| `C2_part2_animations_2d.py` | Animations of C2.3 and C2.6 that are drawn in the plane: search, two worlds, old place, push, fit, many worlds, feel, wear, real time | `C2_part2_cart.py`, `C2_part2_numbers_adaptation.py` |
| `C2_part2_book_figures.py` | Figures and small charts of the book chapter C2_2 | the finished animations and pictures, all results of part 2 |
| `C2_part2_cart.py` | The delivery cart as a short program: practice world, test world, training. Other scripts use it |  |
| `C2_part2_chart_data.json` | Results of `C2_part2_numbers.py`: sensitivity, how much variety, wear |  |
| `C2_part2_cup_finder_network.py` | The small network in JAX: a picture of 64x64 dots goes in, the place of the cup comes out | `C2_part2_synthetic_images_make.py` |
| `C2_part2_cup_finder_pictures.py` | Pictures with the results of the cup finder | `C2_part2_cup_finder_training_runs.py` |
| `C2_part2_cup_finder_results.json` | Results of all trainings of the cup finder, each with five start numbers |  |
| `C2_part2_cup_finder_training_runs.py` | Trains the cup finder with all sets of pictures, five start numbers each, about 20 minutes. With `equal`: the same number of steps for all, about 12 minutes | `C2_part2_synthetic_images_make.py` |
| `C2_part2_deck.js` | Builds the PowerPoint file | the finished animations and pictures, all results of part 2 |
| `C2_part2_deeper_numbers.json` | Results of `C2_part2_deeper_numbers.py` |  |
| `C2_part2_deeper_numbers.py` | All calculations of the Go deeper items C2.G11 to C2.G19, C2.G21 and C2.G22 |  |
| `C2_part2_deeper_pictures.py` | Pictures of the Go deeper items | `C2_part2_deeper_numbers.py` |
| `C2_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C2_part2_exercise_results.json` | What the exercise printed in Webots |  |
| `C2_part2_exercise_runs.py` | Runs the exercise in Webots with all settings of the slides, and with ten other start numbers |  |
| `C2_part2_gain_scan.py` | A scan over pull and brake for one world (used for the older version of the lecture) |  |
| `C2_part2_main_numbers.json` | Results of `C2_part2_main_numbers.py` |  |
| `C2_part2_main_numbers.py` | Numbers of the main slides: training, speed and delay, 200 start numbers, push |  |
| `C2_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `C2_part2_measure_times.py` | Measures how long a step of the robot dog and a drawn picture take |  |
| `C2_part2_numbers.py` | Numbers for the charts: sensitivity, how much variety, adaptation, wear |  |
| `C2_part2_numbers_adaptation.py` | The recordings for the fit and for the test on another movement, and the trained pairs for "feel first" |  |
| `C2_part2_synthetic_images.py` | The scene of the cup finder, drawn in three ways: clean, varied, and as a stand-in photo |  |
| `C2_part2_synthetic_images_make.py` | Draws all sets of pictures for the cup finder |  |
| `C2_part2_times.json` | Results of `C2_part2_measure_times.py` |  |
| `C2_part2_title_picture_and_animations_3d.py` | Title picture, animations calculated with MuJoCo (openers, test bench, two robots), the pictures with their answers |  |
| `C2_shared_pictures_and_recordings.py` | Pictures and animations |  |
| `intermediate/` | Results of long calculations, so that you do not have to repeat them | |
| `webots_pictures/` | Webots pictures that a script reads | |
