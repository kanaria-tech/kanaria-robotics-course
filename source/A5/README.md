# Lecture A5: code for all figures and animations

- **A5, part 1**: `A5_1_Why_Does_It_Not_Fall_Over.pptx` (114 slides) is built by `A5/A5_part1_deck.js`
- **A5, part 2**: `A5_2_Ready_for_the_Real_World.pptx` (108 slides) is built by `A5/A5_part2_deck.js`
- Exercises: `webots_exercises/A5_1_tall_load`, `webots_exercises/A5_2_home_in_time`

File names: `A5_part1_slide14_topic2_name.gif` is used in lecture A5, part 1, topic A5.2. The slide number in older names is the one of the first version of the deck; the table has the present numbers. New files have no slide number (`A5_part1_topic1_name.gif`, `A5_part2_G11_name.png`).

The drawing scripts use cairo. If Python does not find it on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |  | `A5_part1_title_picture.jpg` | `A5_part1_title_picture_materials_and_stress.py` | `hero` |
| part 1, 2 | Opening | `A5_part1_robot.png` | `A5_part1_animations_balance_and_ground.py` | `robot` |
| part 1, 3 | Opening | `A5_part1_slide03_opening_stretch.png` | `A5_part1_title_picture_materials_and_stress.py` | `path` |
| part 1, 5 | A5.1 Loads and balance | `A5_part1_slide04_topic1_opener.gif` | `A5_part1_animations_2d.py` | `o1` |
| part 1, 7 | A5.1 Loads and balance | `A5_part1_topic1_scales.gif` | `A5_part1_animations_balance_and_ground.py` | `scales` |
| part 1, 8 | A5.1 Loads and balance | `A5_part1_topic1_lever.gif` | `A5_part1_animations_balance_and_ground.py` | `lever` |
| part 1, 10 | A5.1 Loads and balance | `A5_part1_topic1_balance_point.png` | `A5_part1_animations_balance_and_ground.py` | `point` |
| part 1, 11 | A5.1 Loads and balance | `A5_part1_topic1_com_mast.gif` | `A5_part1_animations_balance_and_ground.py` | `com` |
| part 1, 12 | A5.1 Loads and balance | `A5_part1_slide10_topic1_poly.gif` | `A5_part1_animations_2d.py` | `poly` |
| part 1, 14, 17 | A5.1 Loads and balance | `A5_part1_slide12_topic1_curve.gif` | `A5_part1_animations_stability_in_curves.py` | `curve` |
| part 1, 15 | A5.1 Loads and balance | `A5_part1_topic1_brake_scales.gif` | `A5_part1_animations_balance_and_ground.py` | `brake` |
| part 1, 16 | A5.1 Loads and balance | `A5_part1_slide11_topic1_tip.gif` | `A5_part1_animations_2d.py` | `tip` |
| part 1, 20 | A5.5 Terrain | `A5_part1_slide31_topic5_opener.gif` | `A5_part1_animations_2d.py` | `o4` |
| part 1, 21 | A5.5 Terrain | `A5_part1_slide32_topic5_ramp.gif` | `A5_part1_animations_2d.py` | `ramp` |
| part 1, 22 | A5.5 Terrain | `A5_part1_topic5_board.png` | `A5_part1_animations_balance_and_ground.py` | `board` |
| part 1, 23 | A5.5 Terrain | `A5_part1_topic5_slide_or_tip.gif` | `A5_part1_animations_balance_and_ground.py` | `slidetip` |
| part 1, 24 | A5.5 Terrain | `A5_part1_slide33_topic5_step.gif` | `A5_part1_animations_2d.py` | `step` |
| part 1, 26 | A5.5 Terrain | `A5_part1_slide34_topic5_susp.gif` | `A5_part1_animations_2d.py` | `susp` |
| part 1, 27 | A5.5 Terrain | `A5_part1_topic5_three_frames.png` | `A5_part1_animations_balance_and_ground.py` | `frames` |
| part 1, 28 | A5.5 Terrain | `A5_part1_topic5_slip.gif` | `A5_part1_animations_balance_and_ground.py` | `slip` |
| part 1, 30 | A5.5 Terrain | `A5_part1_topic5_contact.png` | `A5_part1_animations_balance_and_ground.py` | `contact` |
| part 1, 33 | A5.2 Materials and processes | `A5_part1_slide14_topic2_opener.gif` | `A5_part1_animations_2d.py` | `o2` |
| part 1, 36 | A5.2 Materials and processes | `A5_part1_topic2_pull_test.gif` | `A5_part1_animations_parts_and_time.py` | `pull` |
| part 1, 38 | A5.2 Materials and processes | `A5_part1_slide05_topic1_bend.gif` | `A5_part1_animations_2d.py` | `bend` |
| part 1, 40 | A5.2 Materials and processes | `A5_part1_topic2_bent_layers.gif` | `A5_part1_animations_parts_and_time.py` | `layers2` |
| part 1, 42 | A5.2 Materials and processes | `A5_part1_slide19_topic2_sheet.png` | `A5_part1_title_picture_materials_and_stress.py` | `sheet` |
| part 1, 43 | A5.2 Materials and processes | `A5_part1_topic2_matmap.png` | `A5_part1_title_picture_materials_and_stress.py` | `mat` |
| part 1, 45 | A5.2 Materials and processes | `A5_part1_topic2_methods.png` | `A5_part1_animations_parts_and_time.py` | `methods` |
| part 1, 48 | A5.2 Materials and processes | `A5_part1_slide18_topic2_layers.gif` | `A5_part1_animations_2d.py` | `layers` |
| part 1, 49 | A5.2 Materials and processes | `A5_part1_topic2_print_rescue.png` | `A5_part1_animations_parts_and_time.py` | `rescue` |
| part 1, 50 | A5.2 Materials and processes | `A5_part1_topic2_topo.gif` | `A5_part1_title_picture_materials_and_stress.py` | `topo` |
| part 1, 51 | A5.2 Materials and processes | `A5_part1_topic2_play.gif` | `A5_part1_animations_stability_in_curves.py` | `play` |
| part 1, 54 | A5.7 Vibration, fatigue, screws, cables | `A5_part1_slide22_topic7_opener.gif` | `A5_part1_animations_2d.py` | `o3` |
| part 1, 55 | A5.7 Vibration, fatigue, screws, cables | `A5_part1_topic7_resonance.gif` | `A5_part1_animations_2d.py` | `reso` |
| part 1, 58 | A5.7 Vibration, fatigue, screws, cables | `A5_part1_topic7_crack.gif` | `A5_part1_animations_parts_and_time.py` | `crack` |
| part 1, 60 | A5.7 Vibration, fatigue, screws, cables | `A5_part1_topic7_kirsch.png` | `A5_part1_title_picture_materials_and_stress.py` | `kirsch` |
| part 1, 61 | A5.7 Vibration, fatigue, screws, cables | `A5_part1_topic7_corners.png` | `A5_part1_animations_parts_and_time.py` | `corners` |
| part 1, 62 | A5.7 Vibration, fatigue, screws, cables | `A5_part1_topic7_screw.gif` | `A5_part1_animations_parts_and_time.py` | `screw` |
| part 1, 64 | A5.7 Vibration, fatigue, screws, cables | `A5_part1_slide28_topic7_cable.gif` | `A5_part1_animations_2d.py` | `cable` |
| part 1, 69 | Exercise and wrap-up | `A5_part1_topic_sim_question.gif` | `A5_part1_webots_recording_to_gif.py` | all |
| part 1, 70 | Exercise and wrap-up | `A5_part1_exercise_panel_first.png` | `A5_panel_pictures.py` | `part1` |
| part 1, 73 | Exercise and wrap-up | `A5_part1_slide38_simulation_ex1.gif` | `A5_part1_webots_recording_to_gif.py` | all |
| part 1, 87 | A5.G1 Go deeper | `A5_part1_G1_forces.png` | `A5_part1_pictures_go_deeper.py` | `forces` |
| part 1, 89 | A5.G1 Go deeper | `A5_part1_G1_edges.png` | `A5_part1_pictures_go_deeper.py` | `edges` |
| part 1, 93 | A5.G2 Go deeper | `A5_part1_G2_foot.png` | `A5_part1_pictures_go_deeper.py` | `foot` |
| part 1, 94 | A5.G3 Go deeper | `A5_part1_G3_step.png` | `A5_part1_pictures_go_deeper.py` | `step` |
| part 1, 96 | A5.G4 Go deeper | `A5_part1_G4_curvature.png` | `A5_part1_pictures_go_deeper.py` | `curv` |
| part 1, 103 | A5.G6 Go deeper | `A5_part1_G6_margin.png` | `A5_part1_pictures_go_deeper.py` | `margin` |
| part 1, 112 | A5.G10 Go deeper | `A5_part1_G10_joint.png` | `A5_part1_pictures_go_deeper.py` | `joint` |
| part 2, 1 |  | `A5_part2_title_picture.jpg` | `A5_part2_title_picture_and_animations_3d.py` | `hero` |
| part 2, 6 | A5.3 Energy | `A5_part2_slide04_topic3_opener.gif` | `A5_part2_animations_2d.py` | `o1` |
| part 2, 7 | A5.3 Energy | `A5_part2_slide05_topic3_ion.gif` | `A5_part2_animations_2d.py` | `ion` |
| part 2, 9 | A5.3 Energy | `A5_part2_topic3_tank.png` | `A5_part2_pictures.py` | `tank` |
| part 2, 19 | A5.3 Energy | `A5_part2_slide10_topic3_bms.gif` | `A5_part2_animations_2d.py` | `bms` |
| part 2, 20 | A5.3 Energy | `A5_part2_topic3_board.png` | `A5_part2_pictures.py` | `board` |
| part 2, 28 | A5.3 Energy | `A5_part2_topic3_way_home.png` | `A5_part2_pictures.py` | `way` |
| part 2, 29 | A5.3 Energy | `A5_part2_topic3_danger.png` | `A5_part2_pictures.py` | `danger` |
| part 2, 34 | A5.4 People and places | `A5_part2_slide16_topic4_opener.gif` | `A5_part2_animations_2d.py` | `o2` |
| part 2, 35 | A5.4 People and places | `A5_part2_slide17_topic4_gap.gif` | `A5_part2_animations_2d.py` | `gap` |
| part 2, 36 | A5.4 People and places | `A5_part2_topic4_turn.gif` | `A5_part2_pictures.py` | `turn` |
| part 2, 37 | A5.4 People and places | `A5_part2_slide18_topic4_pad.gif` | `A5_part2_animations_2d.py` | `pad` |
| part 2, 39 | A5.4 People and places | `A5_part2_topic4_edge.png` | `A5_part2_pictures.py` | `edge` |
| part 2, 40 | A5.4 People and places | `A5_part2_slide19_topic4_ip.gif` | `A5_part2_animations_2d.py` | `ip` |
| part 2, 42 | A5.4 People and places | `A5_part2_slide20_topic4_drip.gif` | `A5_part2_animations_2d.py` | `drip` |
| part 2, 43 | A5.4 People and places | `A5_part2_topic4_breath.gif` | `A5_part2_pictures.py` | `breath` |
| part 2, 44 | A5.4 People and places | `A5_part2_topic4_dry_box.png` | `A5_part2_pictures.py` | `dry` |
| part 2, 47 | A5.4 People and places | `A5_part2_slide21_topic4_heat.gif` | `A5_part2_animations_2d.py` | `heat` |
| part 2, 50 | A5.4 People and places | `A5_part2_topic4_sun.png` | `A5_part2_pictures.py` | `sun` |
| part 2, 54 | A5.6 The robot description file | `A5_part2_slide23_topic6_opener.gif` | `A5_part2_title_picture_and_animations_3d.py` | `o3` |
| part 2, 55 | A5.6 The robot description file | `A5_part2_slide24_topic6_links.png` | `A5_part2_title_picture_and_animations_3d.py` | `links` |
| part 2, 56 | A5.6 The robot description file | `A5_part2_topic6_loop.png` | `A5_part2_pictures.py` | `loop` |
| part 2, 57 | A5.6 The robot description file | `A5_part2_slide27_topic6_joints.gif` | `A5_part2_animations_2d.py` | `joints` |
| part 2, 59 | A5.6 The robot description file | `A5_part2_slide25_topic6_three.png` | `A5_part2_title_picture_and_animations_3d.py` | `three` |
| part 2, 64 | A5.6 The robot description file | `A5_part2_slide29_topic6_err.gif` | `A5_part2_title_picture_and_animations_3d.py` | `err` |
| part 2, 65 | A5.6 The robot description file | `A5_part2_slide30_topic6_iner.gif` | `A5_part2_animations_2d.py` | `iner` |
| part 2, 67 | A5.6 The robot description file | `A5_part2_topic6_matrix.png` | `A5_part2_pictures.py` | `matrix` |
| part 2, 69 | Exercise and wrap-up | `A5_part2_slide33_simulation_ex2.gif` | `A5_part2_webots_recording_to_gif.py` | all |
| part 2, 70 | Exercise and wrap-up | `A5_part2_exercise_panel_first.png` | `A5_panel_pictures.py` | `part2` |
| part 2, 86 | A5.G11 Go deeper | `A5_part2_G11_circuit.png` | `A5_part2_pictures.py` | `circuit` |
| part 2, 95 | A5.G15 Go deeper | `A5_part2_G15_fuse.png` | `A5_part2_pictures.py` | `fuse` |
| part 2, 101 | A5.G18 Go deeper | `A5_part2_G18_network.png` | `A5_part2_pictures.py` | `network` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 A5/A5_part1_title_picture_materials_and_stress.py hero
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `A5_facts_and_sources.md` | Facts with their sources |  |
| `A5_part1_animations_2d.py` | Pictures and animations |  |
| `A5_part1_animations_balance_and_ground.py` | Pictures and animations | uses the drawing helpers of `A5_part1_animations_2d.py` |
| `A5_part1_animations_parts_and_time.py` | Pictures and animations | uses the drawing helpers of `A5_part1_animations_2d.py` |
| `A5_part1_animations_stability_in_curves.py` | Pictures and animations | uses the drawing helpers of `A5_part1_animations_2d.py` |
| `A5_part1_book_figures.py` | Figures of the book chapter | all pictures and animations of part 1, `A5_part1_chart_data.json` |
| `A5_part1_chart_data.json` | Data of the charts | `A5_part1_numbers.py` |
| `A5_part1_deck.js` | Builds the PowerPoint file | pictures, animations, equations, `A5_part1_chart_data.json` |
| `A5_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `A5_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `A5_part1_numbers.py` | Computes every number of the deck and of the chapter |  |
| `A5_part1_pictures_go_deeper.py` | Pictures of the Go deeper part |  |
| `A5_part1_title_picture_materials_and_stress.py` | Title picture, animations of the topic openers | `A5_part1_animations_stability_in_curves.py` |
| `A5_part1_webots_recording_to_gif.py` | Webots recording to animation |  |
| `A5_part2_animations_2d.py` | Pictures and animations, heat simulation | uses the drawing helpers of `A5_part1_animations_2d.py` |
| `A5_part2_battery_simulation.py` | The exercise without Webots: battery, street, rule for turning back. Used by `A5_part2_numbers.py` | the tools of the exercise |
| `A5_part2_book_figures.py` | Figures of the book chapter | all pictures and animations of part 2, `A5_part2_chart_data.json` |
| `A5_part2_chart_data.json` | Data of the charts | `A5_part2_numbers.py` |
| `A5_part2_check_robot_file.py` | Checks a robot file: tree, masses, inertia, limits. `--test` runs it on planted mistakes |  |
| `A5_part2_deck.js` | Builds the PowerPoint file | pictures, animations, equations, `A5_part2_chart_data.json` |
| `A5_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `A5_part2_heat_simulation.json` | Results of the heat simulation | `A5_part2_animations_2d.py`, part `heat` |
| `A5_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `A5_part2_numbers.py` | Computes every number of the deck and of the chapter |  |
| `A5_part2_pictures.py` | Pictures and two animations made for the second version of the deck | uses the drawing helpers of `A5_part1_animations_2d.py` |
| `A5_part2_robot_file_tests.json` | Which test finds which planted mistake | `A5_part2_robot_file_tests.py` |
| `A5_part2_robot_file_tests.py` | Seven tests on a robot file with eleven planted mistakes, in MuJoCo |  |
| `A5_part2_title_picture_and_animations_3d.py` | Title picture, animations of the topic openers |  |
| `A5_part2_webots_recording.py` | Records the exercise in a hidden Webots, picture by picture |  |
| `A5_part2_webots_recording_to_gif.py` | Webots recording to the film of slide 69 and to the picture `A5_part2_simulation.png` of the book | the folder of `A5_part2_webots_recording.py` |
| `A5_panel_pictures.py` | Pictures of the two control panels, for the slides and the book |  |
