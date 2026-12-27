# Lecture A3: code for all figures and animations

- **A3, part 1**: `A3_1_What_a_Robot_Can_Sense.pptx` (112 slides) is built by `A3/A3_part1_deck.js`
- **A3, part 2**: `A3_2_Can_You_Trust_a_Number.pptx` (117 slides) is built by `A3/A3_part2_deck.js`
- Exercises: `webots_exercises/A3_1_blind_spots`, `webots_exercises/A3_2_ten_centimetres`

File names: `A3_part2_topic4_name.gif` is used in lecture A3, part 2, topic A3.4, and `A3_part2_G14_name.png` in its Go deeper item A3.G14. Older files still carry the number of the slide in the first edition (`A3_part2_slide14_topic4_name.gif`); the table below has the present numbers.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |   | `A3_part1_title_picture.jpg` | `A3_part1_title_picture_and_opener_animations.py` | `hero` |
| part 1, 4 | Opening | `A3_part1_opening_glass_door.gif` | `A3_part1_raw_data_figures.py` | `glass` |
| part 1, 7 | A3.1 Sensing the robot itself | `A3_part1_slide05_topic1_opener.gif` | `A3_part1_title_picture_and_opener_animations.py` | `t1` |
| part 1, 8 | A3.1 Sensing the robot itself | `A3_part1_slide06_topic1_own_tb.png` | `A3_part1_pictures_and_chart_data.py` | `own` |
| part 1, 8 | A3.1 Sensing the robot itself | `A3_part1_slide06_topic1_own_ur.png` | `A3_part1_pictures_and_chart_data.py` | `own` |
| part 1, 9, 10 | A3.1 Sensing the robot itself | `A3_part1_slide07_topic1_enc.gif` | `A3_part1_animations_2d.py` | `enc` |
| part 1, 11, 88 | A3.1 Sensing the robot itself | `A3_part1_slide08_topic1_discs.png` | `A3_part1_pictures_and_chart_data.py` | `disc` |
| part 1, 14 | A3.1 Sensing the robot itself | `A3_part1_slide10_topic1_odo.gif` | `A3_part1_animations_2d.py` | `odo` |
| part 1, 15, 16 | A3.1 Sensing the robot itself | `A3_part1_slide11_topic1_acc.gif` | `A3_part1_animations_2d.py` | `acc` |
| part 1, 17 | A3.1 Sensing the robot itself | `A3_part1_topic1_imu_curves.png` | `A3_part1_raw_data_figures.py` | `imu` |
| part 1, 22 | A3.1 Sensing the robot itself | `A3_part1_slide15_topic1_coll.gif` | `A3_part1_animations_2d.py` | `coll` |
| part 1, 24 | A3.2 Sensing the world | `A3_part1_slide17_topic2_opener.gif` | `A3_part1_title_picture_and_opener_animations.py` | `t2` |
| part 1, 25 | A3.2 Sensing the world | `A3_part1_slide18_topic2_s_cam.jpg` | `A3_part1_pictures_of_the_room.py` | `four` |
| part 1, 25 | A3.2 Sensing the world | `A3_part1_slide18_topic2_s_depth.jpg` | `A3_part1_pictures_of_the_room.py` | `four` |
| part 1, 25 | A3.2 Sensing the world | `A3_part1_slide18_topic2_s_lidar.png` | `A3_part1_pictures_of_the_room.py` | `four` |
| part 1, 25 | A3.2 Sensing the world | `A3_part1_slide18_topic2_s_sonar.png` | `A3_part1_pictures_of_the_room.py` | `four` |
| part 1, 26 | A3.2 Sensing the world | `A3_part1_slide19_topic2_pix.png` | `A3_part1_pictures_and_chart_data.py` | `pix` |
| part 1, 27 | A3.2 Sensing the world | `A3_part1_slide20_topic2_cups_cam.jpg` | `A3_part1_pictures_of_the_room.py` | `cups` |
| part 1, 27 | A3.2 Sensing the world | `A3_part1_slide20_topic2_cups_side.jpg` | `A3_part1_pictures_of_the_room.py` | `cups` |
| part 1, 28 | A3.2 Sensing the world | `A3_part1_slide21_topic2_r_blur.jpg` | `A3_part1_pictures_of_the_room.py` | `ruin` |
| part 1, 28 | A3.2 Sensing the world | `A3_part1_slide21_topic2_r_dark.jpg` | `A3_part1_pictures_of_the_room.py` | `ruin` |
| part 1, 28 | A3.2 Sensing the world | `A3_part1_slide21_topic2_r_glare.jpg` | `A3_part1_pictures_of_the_room.py` | `ruin` |
| part 1, 28 | A3.2 Sensing the world | `A3_part1_slide21_topic2_r_ok.jpg` | `A3_part1_pictures_of_the_room.py` | `ruin` |
| part 1, 29 | A3.2 Sensing the world | `A3_part1_topic2_two_cameras.gif` | `A3_part1_animations_2d.py` | `stereo` |
| part 1, 32 | A3.2 Sensing the world | `A3_part1_topic2_depth_holes.png` | `A3_part1_raw_data_figures.py` | `holes` |
| part 1, 33 | A3.2 Sensing the world | `A3_part1_slide25_topic2_tof.gif` | `A3_part1_animations_tof_doppler_touch_event_camera.py` | `tof` |
| part 1, 34 | A3.2 Sensing the world | `A3_part1_topic2_laser_list.gif` | `A3_part1_raw_data_figures.py` | `list` |
| part 1, 35 | A3.2 Sensing the world | `A3_part1_slide26_topic2_slice.jpg` | `A3_part1_pictures_of_the_room.py` | `slice` |
| part 1, 36 | A3.2 Sensing the world | `A3_part1_topic2_laser_fooled.png` | `A3_part1_raw_data_figures.py` | `fooled` |
| part 1, 37 | A3.2 Sensing the world | `A3_part1_slide28_topic2_sonar.gif` | `A3_part1_animations_2d.py` | `sonar` |
| part 1, 38 | A3.2 Sensing the world | `A3_part1_topic2_echo_curves.png` | `A3_part1_raw_data_figures.py` | `echo` |
| part 1, 39 | A3.2 Sensing the world | `A3_part1_slide27_topic2_dop.gif` | `A3_part1_animations_tof_doppler_touch_event_camera.py` | `dop` |
| part 1, 40 | A3.2 Sensing the world | `A3_part1_topic2_radar_map.png` | `A3_part1_raw_data_figures.py` | `radar` |
| part 1, 50 | A3.7 Touch and beyond | `A3_part1_slide34_topic7_opener.gif` | `A3_part1_title_picture_and_opener_animations.py` | `t7` |
| part 1, 51, 52 | A3.7 Touch and beyond | `A3_part1_slide35_topic7_ft.png` | `A3_part1_pictures_and_chart_data.py` | `ft` |
| part 1, 53 | A3.7 Touch and beyond | `A3_part1_topic7_wrist_curves.png` | `A3_part1_raw_data_figures.py` | `wrist` |
| part 1, 55, 56 | A3.7 Touch and beyond | `A3_part1_slide37_topic7_tac.gif` | `A3_part1_animations_tof_doppler_touch_event_camera.py` | `tac` |
| part 1, 57 | A3.7 Touch and beyond | `A3_part1_slide38_topic7_event.gif` | `A3_part1_animations_tof_doppler_touch_event_camera.py` | `event` |
| part 1, 59 | A3.8 Absolute position | `A3_part1_slide39_topic8_opener.gif` | `A3_part1_animations_gnss_and_uwb.py` | `earth` |
| part 1, 60, 61 | A3.8 Absolute position | `A3_part1_topic8_circles.gif` | `A3_part1_animations_gnss_and_uwb.py` | `gnss` |
| part 1, 63 | A3.8 Absolute position | `A3_part1_topic8_position_cloud.png` | `A3_part1_raw_data_figures.py` | `cloud` |
| part 1, 64 | A3.8 Absolute position | `A3_part1_slide43_topic8_dopfig.png` | `A3_part1_animations_gnss_and_uwb.py` | `dopfig` |
| part 1, 65 | A3.8 Absolute position | `A3_part1_topic8_correction.png` | `A3_part1_go_deeper_figures.py` | `base` |
| part 1, 66 | A3.8 Absolute position | `A3_part1_slide45_topic8_uwb.gif` | `A3_part1_animations_gnss_and_uwb.py` | `uwb` |
| part 1, 68 | Exercise and wrap-up | `A3_part1_slide47_simulation_ex1.gif` | `A3_part1_webots_recording_to_gif.py` | all |
| part 1, 69 | Exercise and wrap-up | `A3_part1_exercise_panel_first.png` | `A3_part1_panel_picture.py` | all |
| part 1, 87, 89 | Go deeper A3.G1 | `A3_part1_G1_four_states.png` | `A3_part1_go_deeper_figures.py` | `states` |
| part 1, 92 | Go deeper A3.G2 | `A3_part1_G2_allan.png` | `A3_part1_go_deeper_figures.py` | `allan` |
| part 1, 93 | Go deeper A3.G3 | `A3_part1_G3_two_filters.png` | `A3_part1_go_deeper_figures.py` | `filt` |
| part 1, 95 | Go deeper A3.G4 | `A3_part1_G4_observer.png` | `A3_part1_go_deeper_figures.py` | `observer` |
| part 1, 99 | Go deeper A3.G5 | `A3_part1_G5_phase.png` | `A3_part1_go_deeper_figures.py` | `phase` |
| part 1, 101, 102 | Go deeper A3.G6 | `A3_part1_G6_returns_and_model.png` | `A3_part1_go_deeper_figures.py` | `returns` |
| part 1, 103 | Go deeper A3.G7 | `A3_part1_G7_ramps.png` | `A3_part1_go_deeper_figures.py` | `ramps` |
| part 1, 105 | Go deeper A3.G8 | `A3_part1_G8_threshold.png` | `A3_part1_go_deeper_figures.py` | `roc` |
| part 1, 108 | Go deeper A3.G9 | `A3_part1_G9_shape_from_colours.png` | `A3_part1_go_deeper_figures.py` | `colours` |
| part 1, 110 | Go deeper A3.G10 | `A3_part1_G10_sky.png` | `A3_part1_go_deeper_figures.py` | `sky` |
| part 1, 111 | Go deeper A3.G10 | `A3_part1_G10_waves.png` | `A3_part1_go_deeper_figures.py` | `waves` |
| part 1, 112 | Go deeper A3.G10 | `A3_part1_G10_messages.png` | `A3_part1_go_deeper_figures.py` | `messages` |
| part 2, 1 |   | `A3_part2_title_picture.jpg` | `A3_part2_title_picture_and_opener_animations.py` | `hero` |
| part 2, 4 | Opening | `A3_part2_opening_counter.gif` | `A3_part2_running_example_figures.py` | `open` |
| part 2, 6 | Opening | `A3_part2_opening_balance.png` | `A3_part2_running_example_figures.py` | `bar` |
| part 2, 7 | A3.3 Signals | `A3_part2_slide04_topic3_opener.gif` | `A3_part2_title_picture_and_opener_animations.py` | `o3` |
| part 2, 8 | A3.3 Signals | `A3_part2_slide05_topic3_wheel.gif` | `A3_part2_animations_2d.py` | `wheel` |
| part 2, 9 | A3.3 Signals | `A3_part2_slide06_topic3_alias.png` | `A3_part2_pictures_chart_data_and_recording.py` | `alias` |
| part 2, 10 | A3.3 Signals | `A3_part2_topic3_filter_before.png` | `A3_part2_running_example_figures.py` | `before` |
| part 2, 14 | A3.3 Signals | `A3_part2_topic3_digits.png` | `A3_part2_running_example_figures.py` | `digits` |
| part 2, 16 | A3.3 Signals | `A3_part2_topic3_standing_still.png` | `A3_part2_running_example_figures.py` | `still` |
| part 2, 18 | A3.3 Signals | `A3_part2_topic3_median_of_nine.gif` | `A3_part2_running_example_figures.py` | `median` |
| part 2, 24 | A3.3 Signals | `A3_part2_topic3_balance.png` | `A3_part2_running_example_figures.py` | `bar` |
| part 2, 25 | A3.4 Buses and drivers | `A3_part2_slide11_topic4_opener.gif` | `A3_part2_title_picture_and_opener_animations.py` | `o4` |
| part 2, 26 | A3.4 Buses and drivers | `A3_part2_topic4_uart.png` | `A3_part2_animations_2d.py` | `wave` |
| part 2, 27 | A3.4 Buses and drivers | `A3_part2_topic4_i2c_spi.png` | `A3_part2_animations_2d.py` | `wave` |
| part 2, 28 | A3.4 Buses and drivers | `A3_part2_slide13_topic4_can.gif` | `A3_part2_animations_2d.py` | `can` |
| part 2, 29 | A3.4 Buses and drivers | `A3_part2_topic4_can_waits.gif` | `A3_part2_bus_calibration_time_figures.py` | `wait` |
| part 2, 32 | A3.4 Buses and drivers | `A3_part2_slide14_topic4_ecat.gif` | `A3_part2_animations_2d.py` | `ecat` |
| part 2, 35 | A3.4 Buses and drivers | `A3_part2_topic4_two_bytes.png` | `A3_part2_running_example_figures.py` | `bytes` |
| part 2, 37 | A3.4 Buses and drivers | `A3_part2_topic4_one_minute_test.png` | `A3_part2_running_example_figures.py` | `positions` |
| part 2, 39 | A3.5 Calibration | `A3_part2_slide18_topic5_opener.gif` | `A3_part2_title_picture_and_opener_animations.py` | `o5` |
| part 2, 40 | A3.5 Calibration | `A3_part2_slide19_topic5_targets.png` | `A3_part2_animations_2d.py` | `targets` |
| part 2, 41 | A3.5 Calibration | `A3_part2_topic5_offset.png` | `A3_part2_running_example_figures.py` | `offset` |
| part 2, 44 | A3.5 Calibration | `A3_part2_topic5_many_points.png` | `A3_part2_bus_calibration_time_figures.py` | `line` |
| part 2, 46 | A3.5 Calibration | `A3_part2_slide22_topic5_dist_raw.jpg` | `A3_part2_camera_calibration_pictures.py` | `dist` |
| part 2, 46 | A3.5 Calibration | `A3_part2_slide22_topic5_dist_ok.jpg` | `A3_part2_camera_calibration_pictures.py` | `dist` |
| part 2, 47, 109 | A3.5 Calibration | `A3_part2_slide23_topic5_cb.jpg` | `A3_part2_camera_calibration_pictures.py` | `calib` |
| part 2, 49 | A3.5 Calibration | `A3_part2_slide24_topic5_ext_ok.jpg` | `A3_part2_camera_calibration_pictures.py` | `ext` |
| part 2, 49 | A3.5 Calibration | `A3_part2_slide24_topic5_ext_bad.jpg` | `A3_part2_camera_calibration_pictures.py` | `ext` |
| part 2, 51 | A3.5 Calibration | `A3_part2_topic5_balance.png` | `A3_part2_running_example_figures.py` | `bar` |
| part 2, 52 | A3.6 Time synchronisation | `A3_part2_slide26_topic6_opener.gif` | `A3_part2_title_picture_and_opener_animations.py` | `o6` |
| part 2, 53 | A3.6 Time synchronisation | `A3_part2_slide27_topic6_late.gif` | `A3_part2_animations_2d.py` | `late` |
| part 2, 55 | A3.6 Time synchronisation | `A3_part2_topic6_turning.png` | `A3_part2_bus_calibration_time_figures.py` | `turn` |
| part 2, 58 | A3.6 Time synchronisation | `A3_part2_topic6_lost_picture.png` | `A3_part2_bus_calibration_time_figures.py` | `mars` |
| part 2, 59 | A3.6 Time synchronisation | `A3_part2_slide29_topic6_roll.gif` | `A3_part2_animations_2d.py` | `roll` |
| part 2, 61 | A3.6 Time synchronisation | `A3_part2_slide31_topic6_ptp.gif` | `A3_part2_animations_2d.py` | `ptp` |
| part 2, 64 | A3.6 Time synchronisation | `A3_part2_topic6_between.png` | `A3_part2_bus_calibration_time_figures.py` | `between` |
| part 2, 65 | A3.6 Time synchronisation | `A3_part2_topic6_balance.png` | `A3_part2_running_example_figures.py` | `bar` |
| part 2, 66 | A3.9 Reading a data sheet | `A3_part2_slide33_topic9_opener.gif` | `A3_part2_title_picture_and_opener_animations.py` | `o9` |
| part 2, 72 | A3.9 Reading a data sheet | `A3_part2_slide37_topic9_leg.png` | `A3_part2_pictures_chart_data_and_recording.py` | `leg` |
| part 2, 75 | Exercise and wrap-up | `A3_part2_slide40_simulation_ex2.gif` | `A3_part2_pictures_chart_data_and_recording.py` | `ex` |
| part 2, 76 | Exercise and wrap-up | `A3_part2_exercise_panel_first.png` | `A3_part2_panel_picture.py` | all |
| part 2, 79 | Exercise and wrap-up | `A3_part2_slide42_simulation_stops.png` | `A3_part2_animations_2d.py` | `stops` |
| part 2, 95 | Go deeper A3.G11 | `A3_part2_G11_folding.png` | `A3_part2_go_deeper_figures.py` | `fold` |
| part 2, 98 | Go deeper A3.G12 | `A3_part2_G12_dither.png` | `A3_part2_go_deeper_figures.py` | `dither` |
| part 2, 99 | Go deeper A3.G13 | `A3_part2_G13_noise_and_delay.png` | `A3_part2_go_deeper_figures.py` | `trade` |
| part 2, 100 | Go deeper A3.G13 | `A3_part2_G13_phase.png` | `A3_part2_go_deeper_figures.py` | `phase` |
| part 2, 101 | Go deeper A3.G13 | `A3_part2_G13_correlated.png` | `A3_part2_go_deeper_figures.py` | `corr` |
| part 2, 102 | Go deeper A3.G14 | `A3_part2_G14_frame.png` | `A3_part2_go_deeper_figures.py` | `frame` |
| part 2, 103 | Go deeper A3.G14 | `A3_part2_G14_worst_case.png` | `A3_part2_go_deeper_figures.py` | `worst` |
| part 2, 107 | Go deeper A3.G15 | `A3_part2_G15_where_to_measure.png` | `A3_part2_go_deeper_figures.py` | `band` |
| part 2, 111 | Go deeper A3.G16 | `A3_part2_G16_what_is_left.png` | `A3_part2_camera_calibration_pictures.py` | `resid` |
| part 2, 112 | Go deeper A3.G17 | `A3_part2_G17_error_in_picture.png` | `A3_part2_go_deeper_figures.py` | `place` |
| part 2, 113 | Go deeper A3.G17 | `A3_part2_G17_delay_by_shifting.png` | `A3_part2_go_deeper_figures.py` | `shift` |
| part 2, 114 | Go deeper A3.G18 | `A3_part2_G18_clocks.png` | `A3_part2_go_deeper_figures.py` | `clocks` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 A3/A3_part1_title_picture_and_opener_animations.py hero
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `A3_facts_and_sources.md` | Facts with their sources |  |
| `A3_part1_animations_2d.py` | Pictures and animations |  |
| `A3_part1_animations_gnss_and_uwb.py` | Pictures and animations |  |
| `A3_part1_animations_tof_doppler_touch_event_camera.py` | Pictures and animations |  |
| `A3_part1_book_figures.py` | Figures of the book chapter: the pictures of the slides and single frames of the animations, smaller | all other `A3_part1_*` figure scripts |
| `A3_part1_chart_data.json` | Calculates numbers for charts and text |  |
| `A3_part1_deck.js` | Builds the PowerPoint file |  |
| `A3_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `A3_part1_go_deeper_figures.py` | Figures of the Go deeper part, picture of the base station |  |
| `A3_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `A3_part1_numbers.py` | Every number on the slides, calculated again |  |
| `A3_part1_pictures_and_chart_data.py` | Calculates numbers for charts and text |  |
| `A3_part1_pictures_of_the_room.py` | Pictures and animations |  |
| `A3_part1_plot.py` | A small plot, used by `A3_part1_raw_data_figures.py` and `A3_part1_go_deeper_figures.py` |  |
| `A3_part1_raw_data_figures.py` | What the sensors really send, and how they are fooled: pictures and animations | `A3_part1_pictures_of_the_room.py` |
| `A3_part1_title_picture_and_opener_animations.py` | Title picture, animations of the topic openers |  |
| `A3_part1_panel_picture.py` | Pictures of the control panel of the exercise, for the slide and for the book |  |
| `A3_part1_webots_experiments.py` | Runs the Webots exercise with other settings |  |
| `A3_part1_webots_recording_to_gif.py` | Webots recording to animation |  |
| `A3_part2_animations_2d.py` | Pictures and animations: wheel, wires, conveyor belt, shutter, clocks, targets, stops |  |
| `A3_part2_book_figures.py` | Figures of the book chapter: the pictures of the slides and single frames of the animations, smaller, and three drawings of its own | all other `A3_part2_*` figure scripts |
| `A3_part2_bus_calibration_time_figures.py` | Waiting on the bus, eleven known distances, turning, the lost picture, interpolation |  |
| `A3_part2_camera_calibration_pictures.py` | Checkerboard, calibration with OpenCV, bent lens, laser in the camera picture |  |
| `A3_part2_chart_data.json` | Numbers for the charts of the deck | written by `A3_part2_pictures_chart_data_and_recording.py` and `A3_part2_camera_calibration_pictures.py` |
| `A3_part2_deck.js` | Builds the PowerPoint file | all pictures, `A3_part2_chart_data.json`, `A3_part2_go_deeper.json` |
| `A3_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `A3_part2_go_deeper.json` | Numbers of the Go deeper part | written by `A3_part2_go_deeper_figures.py` |
| `A3_part2_go_deeper_figures.py` | Figures and simulations of the Go deeper part |  |
| `A3_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `A3_part2_model.py` | The sensor of the lecture and the balance of the number 0.59, used by the other scripts |  |
| `A3_part2_numbers.py` | Every number on the slides, calculated again |  |
| `A3_part2_pictures_chart_data_and_recording.py` | False wave, laser beams, numbers for charts, recording of the exercise |  |
| `A3_part2_running_example_figures.py` | The pictures and animations of the number 0.59 |  |
| `A3_part2_title_picture_and_opener_animations.py` | Title picture, animations of the topic openers |  |
| `A3_part2_panel_picture.py` | Pictures of the control panel of the exercise, for the slide and for the book |  |
| `A3_part2_hundred_sets.py` | How much of the exercise is luck: 100 other sets of ten drives, calculated without Webots |  |
| `A3_part2_webots_experiments.py` | Runs the Webots exercise with other settings |  |
| `A3_part2_webots_results.json` | Stopping distances of the experiments | written by `A3_part2_webots_experiments.py` |
