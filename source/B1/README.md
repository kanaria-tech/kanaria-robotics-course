# Lecture B1: code for all figures and animations

- **B1, part 1**: `B1_1_How_Does_It_Roll.pptx` (100 slides, 66 of them main slides) is built by `B1/B1_part1_deck.js`
- **B1, part 2**: `B1_2_Legs_Wings_and_Fins.pptx` (125 slides, 89 of them main slides) is built by `B1/B1_part2_deck.js`
- Exercises: `webots_exercises/B1_1_follow_the_path`, `webots_exercises/B1_2_first_flight`

File names: `B1_part1_topic2_name.gif` belongs to topic B1.2, `B1_part1_G4_name.png` to the Go deeper item B1.G4. A slide number in an older name (`slide16`) is the number in the first edition; the table below has the present one.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |  | `B1_part1_title_picture.jpg` | `B1_part1_title_picture.py` | `all` |
| part 1, 4 | Opening | `B1_part1_slide03_opening_wheel.gif` | `B1_part1_animations_drive_types.py` | `wheel` |
| part 1, 5 | B1.1 Wheeled bases | `B1_part1_slide04_topic1_opener.gif` | `B1_part1_animations_openers_path_following_recording.py` | `o1` |
| part 1, 6 | B1.1 Wheeled bases | `B1_part1_slide05_topic1_diff.gif` | `B1_part1_animations_drive_types.py` | `diff` |
| part 1, 7 | B1.1 Wheeled bases | `B1_part1_topic1_curve.png` | `B1_part1_pictures_wheels.py` | `curve` |
| part 1, 8 | B1.1 Wheeled bases | `B1_part1_slide06_topic1_ack.gif` | `B1_part1_animations_drive_types.py` | `ack` |
| part 1, 9 | B1.1 Wheeled bases | `B1_part1_topic1_car_radius.png` | `B1_part1_pictures_wheels.py` | `car` |
| part 1, 10 | B1.1 Wheeled bases | `B1_part1_slide07_topic1_park.gif` | `B1_part1_animations_drive_types.py` | `park` |
| part 1, 11 | B1.1 Wheeled bases | `B1_part1_slide08_topic1_omni.gif` | `B1_part1_animations_omnidirectional_and_odometry.py` | `omni` |
| part 1, 12 | B1.1 Wheeled bases | `B1_part1_topic1_mecanum_wheel.png` | `B1_part1_pictures_wheels.py` | `wheel45` |
| part 1, 13 | B1.1 Wheeled bases | `B1_part1_slide09_topic1_mec.gif` | `B1_part1_animations_omnidirectional_and_odometry.py` | `mec` |
| part 1, 16 | B1.1 Wheeled bases | `B1_part1_topic1_speed_limit.gif` | `B1_part1_pictures_wheels.py` | `limit` |
| part 1, 19 | B1.2 Odometry | `B1_part1_slide13_topic2_opener.gif` | `B1_part1_animations_openers_path_following_recording.py` | `o2` |
| part 1, 20 | B1.2 Odometry | `B1_part1_topic2_counts.png` | `B1_part1_pictures_odometry.py` | `counts` |
| part 1, 21 | B1.2 Odometry | `B1_part1_topic2_step.png` | `B1_part1_pictures_odometry.py` | `step` |
| part 1, 22 | B1.2 Odometry | `B1_part1_slide15_topic2_euler.png` | `B1_part1_animations_omnidirectional_and_odometry.py` | `euler` |
| part 1, 23 | B1.2 Odometry | `B1_part1_slide16_topic2_umb.gif` | `B1_part1_animations_omnidirectional_and_odometry.py` | `umb` |
| part 1, 25 | B1.2 Odometry | `B1_part1_slide17_topic2_cloud.gif` | `B1_part1_animations_omnidirectional_and_odometry.py` | `cloud` |
| part 1, 26 | B1.2 Odometry | `B1_part1_topic2_small_turn.png` | `B1_part1_pictures_odometry.py` | `triangle` |
| part 1, 30 | B1.2 Odometry | `B1_part1_topic2_two_positions.gif` | `B1_part1_pictures_odometry.py` | `positions` |
| part 1, 32 | B1.7 Path following | `B1_part1_slide21_topic7_opener.gif` | `B1_part1_animations_openers_path_following_recording.py` | `o7` |
| part 1, 35 | B1.7 Path following | `B1_part1_topic7_old_position.gif` | `B1_part1_pictures_path_following.py` | `past` |
| part 1, 36 | B1.7 Path following | `B1_part1_slide23_topic7_pctl.gif` | `B1_part1_animations_openers_path_following_recording.py` | `pctl` |
| part 1, 37 | B1.7 Path following | `B1_part1_slide24_topic7_pp.gif` | `B1_part1_animations_openers_path_following_recording.py` | `pp` |
| part 1, 38 | B1.7 Path following | `B1_part1_topic7_arc.png` | `B1_part1_pictures_path_following.py` | `arc` |
| part 1, 39 | B1.7 Path following | `B1_part1_slide26_topic7_look.gif` | `B1_part1_animations_openers_path_following_recording.py` | `look` |
| part 1, 42 | B1.7 Path following | `B1_part1_topic7_bends.png` | `B1_part1_pictures_path_following.py` | `bends` |
| part 1, 44 | B1.7 Path following | `B1_part1_topic7_race.png` | `B1_part1_pictures_path_following.py` | `race` |
| part 1, 45 | B1.7 Path following | `B1_part1_slide29_topic7_stan.gif` | `B1_part1_animations_openers_path_following_recording.py` | `stan` |
| part 1, 46 | B1.7 Path following | `B1_part1_slide30_topic7_mppi.gif` | `B1_part1_animations_openers_path_following_recording.py` | `mppi` |
| part 1, 47 | B1.7 Path following | `B1_part1_topic7_average.png` | `B1_part1_pictures_path_following.py` | `average` |
| part 1, 50 | Exercise and wrap-up | `B1_part1_slide33_simulation_ex1.gif` | `B1_part1_animations_openers_path_following_recording.py` | `ex` |
| part 1, 51 | Exercise and wrap-up | `B1_part1_exercise_panel_first.png` | `B1_part1_panel_picture.py` | all |
| part 1, book only | Exercise and wrap-up | `B1_part1_exercise_panel_experiments.png` | `B1_part1_panel_picture.py` | all |
| part 1, book only | Exercise and wrap-up | `B1_part1_exercise_panel_run.png` | `B1_part1_panel_picture.py` | all |
| part 1, 53 | Exercise and wrap-up | `B1_part1_exercise_tracks.png` | `B1_part1_pictures_path_following.py` | `tracks` |
| part 1, 68 | B1.G1 | `B1_part1_G1_wheel_coordinates.png` | `B1_part1_pictures_wheels.py` | `coordinates` |
| part 1, 73 | B1.G2 | `B1_part1_G2_four_moves.png` | `B1_part1_pictures_wheels.py` | `four_moves` |
| part 1, 81 | B1.G4 | `B1_part1_G4_ellipses.png` | `B1_part1_pictures_odometry.py` | `ellipses` |
| part 1, 84 | B1.G5 | `B1_part1_G5_clusters.png` | `B1_part1_pictures_odometry.py` | `clusters` |
| part 1, 88 | B1.G6 | `B1_part1_G6_skid_steer.png` | `B1_part1_pictures_wheels.py` | `skid` |
| part 1, 99 | B1.G10 | `B1_part1_G10_weights.png` | `B1_part1_pictures_path_following.py` | `weights` |
| part 2, 1 |  | `B1_part2_title_picture.jpg` | `B1_part2_title_picture_and_animations_3d.py` | `hero` |
| part 2, 4 | Opening | `B1_part2_opening_five.png` | `B1_part2_pictures_legs.py` | `five` |
| part 2, 6 | B1.3 Legs and humanoids | `B1_part2_slide04_topic3_opener.gif` | `B1_part2_title_picture_and_animations_3d.py` | `o3` |
| part 2, 7 | B1.3 Legs and humanoids | `B1_part2_topic3_ground.gif` | `B1_part2_pictures_legs.py` | `ground` |
| part 2, 9 | B1.3 Legs and humanoids | `B1_part2_topic3_support.png` | `B1_part2_pictures_legs.py` | `support` |
| part 2, 10 | B1.3 Legs and humanoids | `B1_part2_slide06_topic3_tri.gif` | `B1_part2_animations_walking.py` | `tri` |
| part 2, 11 | B1.3 Legs and humanoids | `B1_part2_slide07_topic3_walk.gif` | `B1_part2_animations_walking.py` | `walk` |
| part 2, 12 | B1.3 Legs and humanoids | `B1_part2_slide08_topic3_cap.gif` | `B1_part2_animations_walking.py` | `cap` |
| part 2, 14 | B1.3 Legs and humanoids | `B1_part2_slide09_topic3_gait.gif` | `B1_part2_animations_walking.py` | `gait` |
| part 2, 17 | B1.3 Legs and humanoids | `B1_part2_slide11_topic3_many.png` | `B1_part2_title_picture_and_animations_3d.py` | `many` |
| part 2, 19 | B1.3 Legs and humanoids | `B1_part2_slide13_topic3_g1.png` | `B1_part2_title_picture_and_animations_3d.py` | `stills` |
| part 2, 21 | B1.4 Drones | `B1_part2_slide14_topic4_opener.gif` | `B1_part2_title_picture_and_animations_3d.py` | `o4` |
| part 2, 22 | B1.4 Drones | `B1_part2_topic4_air.gif` | `B1_part2_pictures_air.py` | `air` |
| part 2, 23 | B1.4 Drones | `B1_part2_topic4_orders.gif` | `B1_part2_animations_quadrotor.py` | `orders` |
| part 2, 24 | B1.4 Drones | `B1_part2_topic4_yaw.gif` | `B1_part2_animations_quadrotor.py` | `yaw` |
| part 2, 26 | B1.4 Drones | `B1_part2_slide17_topic4_tilt.gif` | `B1_part2_animations_quadrotor.py` | `tilt` |
| part 2, 27 | B1.4 Drones | `B1_part2_topic4_lean.png` | `B1_part2_pictures_air.py` | `lean` |
| part 2, 33 | B1.4 Drones | `B1_part2_slide22_topic4_fail.gif` | `B1_part2_animations_quadrotor.py` | `fail` |
| part 2, 36 | B1.4 Drones | `B1_part2_topic4_wings.png` | `B1_part2_pictures_air.py` | `wings` |
| part 2, 39 | B1.5 Tracks, water, space | `B1_part2_slide26_topic5_opener.gif` | `B1_part2_animations_ground_and_water.py` | `o5` |
| part 2, 41 | B1.5 Tracks, water, space | `B1_part2_slide28_topic5_skid.gif` | `B1_part2_animations_ground_and_water.py` | `skid` |
| part 2, 42 | B1.5 Tracks, water, space | `B1_part2_topic5_float.gif` | `B1_part2_pictures_water_space.py` | `float` |
| part 2, 43 | B1.5 Tracks, water, space | `B1_part2_slide29_topic5_boat.gif` | `B1_part2_animations_ground_and_water.py` | `boat` |
| part 2, 44 | B1.5 Tracks, water, space | `B1_part2_topic5_aim.png` | `B1_part2_pictures_water_space.py` | `aim` |
| part 2, 45 | B1.5 Tracks, water, space | `B1_part2_topic5_neutral.gif` | `B1_part2_pictures_water_space.py` | `neutral` |
| part 2, 46 | B1.5 Tracks, water, space | `B1_part2_slide30_topic5_buoy.gif` | `B1_part2_animations_ground_and_water.py` | `buoy` |
| part 2, 47 | B1.5 Tracks, water, space | `B1_part2_topic5_thrusters.gif` | `B1_part2_pictures_water_space.py` | `thrusters` |
| part 2, 49 | B1.5 Tracks, water, space | `B1_part2_topic5_pressure.png` | `B1_part2_pictures_water_space.py` | `pressure` |
| part 2, 51 | B1.5 Tracks, water, space | `B1_part2_slide32_topic5_glide.gif` | `B1_part2_animations_ground_and_water.py` | `glide` |
| part 2, 52 | B1.5 Tracks, water, space | `B1_part2_topic5_orbit.gif` | `B1_part2_pictures_water_space.py` | `orbit` |
| part 2, 53 | B1.5 Tracks, water, space | `B1_part2_topic5_space.gif` | `B1_part2_pictures_water_space.py` | `space` |
| part 2, 54 | B1.6 Mobile manipulators | `B1_part2_slide33_topic6_opener.gif` | `B1_part2_title_picture_and_animations_3d.py` | `o6` |
| part 2, 55 | B1.6 Mobile manipulators | `B1_part2_slide34_topic6_stretch.png` | `B1_part2_title_picture_and_animations_3d.py` | `stills` |
| part 2, 55 | B1.6 Mobile manipulators | `B1_part2_slide34_topic6_tiago.png` | `B1_part2_title_picture_and_animations_3d.py` | `stills` |
| part 2, 55 | B1.6 Mobile manipulators | `B1_part2_slide34_topic6_spot.png` | `B1_part2_title_picture_and_animations_3d.py` | `stills` |
| part 2, 55 | B1.6 Mobile manipulators | `B1_part2_slide13_topic3_g1.png` | `B1_part2_title_picture_and_animations_3d.py` | `stills` |
| part 2, 56 | B1.6 Mobile manipulators | `B1_part2_slide35_topic6_hand.gif` | `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | `hand` |
| part 2, 58 | B1.6 Mobile manipulators | `B1_part2_slide36_topic6_err.gif` | `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | `err` |
| part 2, 62 | B1.8 Soft, modular, tiny | `B1_part2_slide38_topic8_opener.gif` | `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | `o8` |
| part 2, 63 | B1.8 Soft, modular, tiny | `B1_part2_slide39_topic8_soft.gif` | `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | `soft` |
| part 2, 64 | B1.8 Soft, modular, tiny | `B1_part2_slide40_topic8_grip.gif` | `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | `grip` |
| part 2, 65 | B1.8 Soft, modular, tiny | `B1_part2_slide41_topic8_snake.gif` | `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | `snake` |
| part 2, 66 | B1.8 Soft, modular, tiny | `B1_part2_slide42_topic8_mod.gif` | `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | `mod` |
| part 2, 68 | B1.8 Soft, modular, tiny | `B1_part2_topic8_cubes.png` | `B1_part2_pictures_arms_small.py` | `cubes` |
| part 2, 72 | Exercise and wrap-up | `B1_part2_slide46_simulation_ex2.gif` | `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | `ex2` |
| part 2, 73 | Exercise and wrap-up | `B1_part2_exercise_panel_first.png` | `B1_part2_panel_picture.py` | all |
| part 2, book only | Exercise and wrap-up | `B1_part2_exercise_panel_run.png` | `B1_part2_panel_picture.py` | all |
| part 2, 92 | B1.G11 | `B1_part2_G11_pressure.png` | `B1_part2_pictures_legs.py` | `zmp` |
| part 2, 96 | B1.G12 | `B1_part2_G12_wheel.gif` | `B1_part2_pictures_legs.py` | `wheel` |
| part 2, 99 | B1.G13 | `B1_part2_G13_phases.png` | `B1_part2_pictures_legs.py` | `phases` |
| part 2, 101 | B1.G14 | `B1_part2_G14_frames.png` | `B1_part2_pictures_air.py` | `frames` |
| part 2, 111 | B1.G16 | `B1_part2_G16_circle.png` | `B1_part2_pictures_air.py` | `circle` |
| part 2, 112 | B1.G17 | `B1_part2_G17_tube.png` | `B1_part2_pictures_air.py` | `tube` |
| part 2, 117 | B1.G18 | `B1_part2_G18_ship.png` | `B1_part2_pictures_water_space.py` | `ship` |
| part 2, 118 | B1.G18 | `B1_part2_G18_glide.png` | `B1_part2_pictures_water_space.py` | `glide` |
| part 2, 120 | B1.G19 | `B1_part2_G19_arm.gif` | `B1_part2_pictures_water_space.py` | `arm` |
| part 2, 121 | B1.G20 | `B1_part2_G20_ellipse.png` | `B1_part2_pictures_arms_small.py` | `ellipse` |
| part 2, 123 | B1.G21 | `B1_part2_G21_pieces.png` | `B1_part2_pictures_arms_small.py` | `pieces` |
| part 2, 124 | B1.G21 | `B1_part2_G21_segment.png` | `B1_part2_pictures_arms_small.py` | `segment` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 B1/B1_part1_animations_drive_types.py wheel
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `B1_facts_and_sources.md` | Facts with their sources |  |
| `B1_part1_animations_drive_types.py` | Pictures and animations |  |
| `B1_part1_animations_omnidirectional_and_odometry.py` | Pictures and animations |  |
| `B1_part1_animations_openers_path_following_recording.py` | Title picture, animations of the topic openers |  |
| `B1_part1_book_figures.py` | Figures of the book chapter B1_1: frames of the animations, charts as vector graphics | all pictures and animations of part 1, `B1_part1_chart_data.json` |
| `B1_part1_chart_data.json` | Numbers of all charts of part 1 | `B1_part1_chart_data.py` |
| `B1_part1_chart_data.py` | Calculates the numbers of the charts | `B1_part1_webots_results.json` |
| `B1_part1_deck.js` | Builds the PowerPoint file |  |
| `B1_part1_drawing_robots_from_above.py` | Simulation or calculation |  |
| `B1_part1_equations.py` | Equations of part 1 in LaTeX, saved as pictures |  |
| `B1_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `B1_part1_numbers.py` | Recalculates every number of part 1 and prints it |  |
| `B1_part1_odometry_simulation.py` | Simulation: squares, clouds, calibration, one drive with two positions |  |
| `B1_part1_panel_picture.py` | Pictures of the control panel of the exercise |  |
| `B1_part1_pictures_odometry.py` | Pictures and animations of B1.2, B1.G4, B1.G5 |  |
| `B1_part1_pictures_path_following.py` | Pictures and animations of B1.7, B1.G10 and the exercise | `B1_part1_webots_results.json` |
| `B1_part1_pictures_wheels.py` | Pictures and animations of B1.1, B1.G1, B1.G2, B1.G6 |  |
| `B1_part1_pure_pursuit_simulation.py` | Simulation or calculation. same robot and rule as exercise B1_1, without Webots |  |
| `B1_part1_title_picture.py` | Title picture, animations of the topic openers |  |
| `B1_part1_webots_experiments.py` | Runs the experiments of exercise B1_1 in Webots (hidden) and stores the results |  |
| `B1_part1_webots_results.json` | Measured results and tracks of the exercise | `B1_part1_webots_experiments.py` |
| `B1_part2_animations_ground_and_water.py` | Animations of B1.5 |  |
| `B1_part2_animations_mobile_manipulation_soft_robots_recording.py` | Animations of B1.6, B1.8 and the recording of the exercise |  |
| `B1_part2_animations_quadrotor.py` | Animations of B1.4; `ch` writes `B1_part2_chart_data.json` | `B1_part2_quadrotor_simulation.py` |
| `B1_part2_animations_walking.py` | Animations of B1.3 |  |
| `B1_part2_book_figures.py` | Figures of the book chapter B1_2: frames of the animations, charts as vector graphics | all pictures and animations of part 2, both files with chart data |
| `B1_part2_chart_data.json` | Curves of the simulated drones for the chart "Why the inner loops must hurry" | `B1_part2_animations_quadrotor.py ch` |
| `B1_part2_chart_data.py` | Calculates the numbers of all other charts of part 2 | `B1_part2_numbers.py` |
| `B1_part2_chart_data_calculated.json` | Numbers of these charts | `B1_part2_chart_data.py` |
| `B1_part2_deck.js` | Builds the PowerPoint file |  |
| `B1_part2_equations.py` | Equations of part 2 in LaTeX, saved as pictures; the older ones are in `B1_shared_equations.py` |  |
| `B1_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `B1_part2_numbers.py` | Recalculates every number of part 2 and prints it |  |
| `B1_part2_pictures_air.py` | Pictures and animations of B1.4, B1.G14, B1.G16, B1.G17 | `B1_part2_quadrotor_simulation.py` |
| `B1_part2_pictures_arms_small.py` | Pictures of B1.8, B1.G20, B1.G21 |  |
| `B1_part2_pictures_legs.py` | Pictures and animations of the opening, B1.3, B1.G11, B1.G12, B1.G13 | `B1_part2_numbers.py` |
| `B1_part2_pictures_water_space.py` | Pictures and animations of B1.5, B1.G18, B1.G19 |  |
| `B1_part2_quadrotor_simulation.py` | Simulation: the drone of exercise B1_2 with its four loops, without Webots |  |
| `B1_part2_title_picture_and_animations_3d.py` | Title picture, animations of the topic openers, robot models |  |
| `B1_shared_equations.py` | Equations in LaTeX, saved as pictures |  |
| `B1_shared_tool_look_at_gif_frames.py` | Small tool for looking at results |  |
