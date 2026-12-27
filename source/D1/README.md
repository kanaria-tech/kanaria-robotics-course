# Lecture D1: code for all figures and animations

- **D1, part 1**: `D1_1_Which_Points_Are_the_Cup.pptx` (98 slides) is built by `D1/D1_part1_deck.js`, which loads `D1_part1_deck_slides_a.js`, `_b.js` and `_c.js`
- **D1, part 2**: `D1_2_Where_Do_I_Hold_It.pptx` (106 slides) is built by `D1/D1_part2_deck.js`, which loads `D1_part2_deck_slides_a.js`, `_b.js`, `_c.js` and `_d.js`
- Exercises: `webots_exercises/D1_1_clear_the_table`, `webots_exercises/D1_2_hold_it`

File names: `D1_part1_slide14_topic2_name.gif` is used in lecture D1, part 1, slide 14, topic D1.2. New files have no slide number (`D1_part1_topic1_name.gif`, `D1_part1_G4_name.png`), because slides move. Older files still carry the number of an earlier version; the table below is right.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |  | `D1_part1_title_picture.jpg` | `D1_part1_title_picture_and_point_clouds.py` | `hero` |
| part 1, 4 | Opening | `D1_part1_topic0_numbers.jpg` | `D1_part1_new_figures.py` | `numbers` |
| part 1, 6 | D1.1 Which points belong together? | `D1_part1_slide04_topic1_opener.gif` | `D1_part1_title_picture_and_point_clouds.py` | `o1` |
| part 1, 7 | D1.1 Which points belong together? | `D1_part1_slide05_topic1_lift.gif` | `D1_part1_title_picture_and_point_clouds.py` | `lift` |
| part 1, 9 | D1.1 Which points belong together? | `D1_part1_slide06_topic1_half.gif` | `D1_part1_title_picture_and_point_clouds.py` | `half` |
| part 1, 10 | D1.1 Which points belong together? | `D1_part1_slide07_topic1_vox.jpg` | `D1_part1_title_picture_and_point_clouds.py` | `vox` |
| part 1, 11 | D1.1 Which points belong together? | `D1_part1_slide08_topic1_ransac.gif` | `D1_part1_title_picture_and_point_clouds.py` | `ransac` |
| part 1, 12 | D1.1 Which points belong together? | `D1_part1_topic1_vote.png` | `D1_part1_new_figures.py` | `vote` |
| part 1, 14 | D1.1 Which points belong together? | `D1_part1_topic1_groups.gif` | `D1_part1_new_figures.py` | `grow` |
| part 1, 16 | D1.1 Which points belong together? | `D1_part1_slide11_topic1_boxes.jpg` | `D1_part1_title_picture_and_point_clouds.py` | `boxes` |
| part 1, 17 | D1.1 Which points belong together? | `D1_part1_topic1_middle.png` | `D1_part1_new_figures.py` | `middle` |
| part 1, 21 | D1.1 Which points belong together? | `D1_part1_slide14_topic1_mask.jpg` | `D1_part1_title_picture_and_point_clouds.py` | `mask` |
| part 1, 22 | D1.1 Which points belong together? | `D1_part1_topic1_mask2.jpg` | `D1_part1_new_figures.py` | `mask2` |
| part 1, 23 | D1.4 Where is the camera? | `D1_part1_slide16_topic4_opener.gif` | `D1_part1_hand_eye_calibration.py` | `o4` |
| part 1, 24 | D1.4 Where is the camera? | `D1_part1_slide17_topic4_two.jpg` | `D1_part1_hand_eye_calibration.py` | `two` |
| part 1, 25 | D1.4 Where is the camera? | `D1_part1_slide18_topic4_chain.jpg` | `D1_part1_hand_eye_calibration.py` | `chain` |
| part 1, 27 | D1.4 Where is the camera? | `D1_part1_slide20_topic4_he.gif` | `D1_part1_hand_eye_calibration.py` | `gif` |
| part 1, 34 | D1.5 How is the thing turned? | `D1_part1_slide24_topic5_opener.gif` | `D1_part1_pose_estimation_icp.py` | `o5` |
| part 1, 35 | D1.5 How is the thing turned? | `D1_part1_topic5_model.jpg` | `D1_part1_new_figures.py` | `model` |
| part 1, 36 | D1.5 How is the thing turned? | `D1_part1_slide25_topic5_icp.gif` | `D1_part1_pose_estimation_icp.py` | `2d` |
| part 1, 38 | D1.5 How is the thing turned? | `D1_part1_slide27_topic5_icpbad.jpg` | `D1_part1_pose_estimation_icp.py` | `bad` |
| part 1, 40 | D1.5 How is the thing turned? | `D1_part1_topic5_starts.jpg` | `D1_part1_new_figures.py` | `starts` |
| part 1, 41 | D1.5 How is the thing turned? | `D1_part1_slide29_topic5_sym.jpg` | `D1_part1_pose_estimation_icp.py` | `sym` |
| part 1, 44 | D1.6 What is it called? | `D1_part1_topic6_opener.gif` | `D1_part1_new_figures.py` | `opener6` |
| part 1, 45 | D1.6 What is it called? | `D1_part1_topic6_lists.jpg` | `D1_part1_new_figures.py` | `lists` |
| part 1, 46 | D1.6 What is it called? | `D1_part1_slide33_topic6_words.gif` | `D1_part1_find_things_by_words.py` | `gif` |
| part 1, 47 | D1.6 What is it called? | `D1_part1_topic6_table.jpg` | `D1_part1_new_figures.py` | `table6` |
| part 1, 49 | D1.6 What is it called? | `D1_part1_topic6_hidden.jpg` | `D1_part1_new_figures.py` | `hidden6` |
| part 1, 52 | D1.6 What is it called? | `D1_part1_topic6_printed.jpg` | `D1_part1_new_figures.py` | `printed6` |
| part 1, 54 | D1.6 What is it called? | `D1_part1_topic6_place.jpg` | `D1_part1_new_figures.py` | `place6` |
| part 1, 56 | Exercise and summary | `D1_part1_slide39_simulation_ex.gif` | `D1_part1_webots_recording_to_gif.py` | all |
| part 1, 57 | Exercise and summary | `D1_part1_exercise_panel_first.png` | `D1_shared_panel_pictures.py`, then `D1_part1_book_figures.py` | `D1_1`, then `panel` |
| part 1, 76 | Go deeper | `D1_part1_G2_normals.jpg` | `D1_part1_new_figures.py` | `normals` |
| part 1, 83 | Go deeper | `D1_part1_G4_axes.png` | `D1_part1_new_figures.py` | `axes` |
| part 1, 92 | Go deeper | `D1_part1_G8_spread.png` | `D1_part1_new_figures.py` | `spread` |
| part 2, 1 |  | `D1_part2_title_picture.jpg` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `hero` |
| part 2, 4 | Opening | `D1_part2_topic0_fingers.png` | `D1_part2_new_figures.py` | `fingers` |
| part 2, 5 | Opening | `D1_part2_topic0_three.jpg` | `D1_part2_new_figures_3d.py` | `three` |
| part 2, 6 | Opening | `D1_part2_slide04_opening_seven.jpg` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `seven` |
| part 2, 7 | D1.2 What makes a grasp good? | `D1_part2_slide05_topic2_opener.gif` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `o2` |
| part 2, 8 | D1.2 What makes a grasp good? | `D1_part2_topic2_can.png` | `D1_part2_new_figures.py` | `can` |
| part 2, 9 | D1.2 What makes a grasp good? | `D1_part2_slide06_topic2_cone.gif` | `D1_part2_animations_grasps_2d_and_recording.py` | `cone` |
| part 2, 10 | D1.2 What makes a grasp good? | `D1_part2_topic2_push.png` | `D1_part2_new_figures.py` | `push` |
| part 2, 11 | D1.2 What makes a grasp good? | `D1_part2_topic2_line.gif` | `D1_part2_new_figures.py` | `pairs` |
| part 2, 12 | D1.2 What makes a grasp good? | `D1_part2_topic2_ask.png` | `D1_part2_new_figures.py` | `ask` |
| part 2, 13 | D1.2 What makes a grasp good? | `D1_part2_topic2_answer.png` | `D1_part2_new_figures.py` | `ask` |
| part 2, 14 | D1.2 What makes a grasp good? | `D1_part2_topic2_count.png` | `D1_part2_new_figures.py` | `count` |
| part 2, 15 | D1.2 What makes a grasp good? | `D1_part2_topic2_contacts.png` | `D1_part2_new_figures.py` | `contacts` |
| part 2, 17 | D1.2 What makes a grasp good? | `D1_part2_slide09_topic2_hammer.gif` | `D1_part2_animations_grasps_2d_and_recording.py` | `hammer` |
| part 2, 18 | D1.2 What makes a grasp good? | `D1_part2_topic2_twist.png` | `D1_part2_new_figures.py` | `twist` |
| part 2, 19 | D1.2 What makes a grasp good? | `D1_part2_topic2_room.png` | `D1_part2_new_figures.py` | `room` |
| part 2, 20 | D1.2 What makes a grasp good? | `D1_part2_topic2_room_answer.png` | `D1_part2_new_figures.py` | `room` |
| part 2, 22 | D1.2 What makes a grasp good? | `D1_part2_topic2_cup.jpg` | `D1_part2_new_figures_3d.py` | `cup` |
| part 2, 23 | D1.2 What makes a grasp good? | `D1_part2_slide11_topic2_sample.gif` | `D1_part2_animations_grasps_2d_and_recording.py` | `sample` |
| part 2, 24 | D1.2 What makes a grasp good? | `D1_part2_topic2_marks.png` | `D1_part2_new_figures.py` | `marks` |
| part 2, 27 | D1.3 Who chooses the grasp? | `D1_part2_slide12_topic3_opener.gif` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `o3` |
| part 2, 29 | D1.3 Who chooses the grasp? | `D1_part2_slide14_topic3_follow.gif` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `follow` |
| part 2, 30 | D1.3 Who chooses the grasp? | `D1_part2_topic3_chain.png` | `D1_part2_new_figures.py` | `chain` |
| part 2, 31 | D1.3 Who chooses the grasp? | `D1_part2_slide15_topic3_rc.gif` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `rc` |
| part 2, 35 | D1.3 Who chooses the grasp? | `D1_part2_slide18_topic3_shake.gif` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `shake` |
| part 2, 37 | D1.3 Who chooses the grasp? | `D1_part2_topic3_net.png` | `D1_part2_new_figures.py` | `net` |
| part 2, 47 | D1.7 What is still hard? | `D1_part2_slide22_topic7_opener.gif` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `pick dark` |
| part 2, 49 | D1.7 What is still hard? | `D1_part2_slide24_topic7_pick.gif` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `pick` |
| part 2, 51 | D1.7 What is still hard? | `D1_part2_slide25_topic7_glass.jpg` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `glass` |
| part 2, 52 | D1.7 What is still hard? | `D1_part2_topic7_light.png` | `D1_part2_new_figures.py` | `light` |
| part 2, 54 | D1.7 What is still hard? | `D1_part2_slide27_topic7_cloth.gif` | `D1_part2_title_picture_and_animations_grasps_3d.py` | `cloth` |
| part 2, 55 | D1.7 What is still hard? | `D1_part2_topic7_fold.png` | `D1_part2_new_figures.py` | `fold` |
| part 2, 60 | Exercise and summary | `D1_part2_slide30_simulation_ex2.gif` | `D1_part2_animations_grasps_2d_and_recording.py` | `ex` |
| part 2, 61 | Exercise and summary | `D1_part2_exercise_panel_first.png` | `D1_shared_panel_pictures.py`, then `D1_part2_book_figures.py` | `D1_2`, then `panel` |
| part 2, 64 | Exercise and summary | `D1_part2_ex_sets.png` | `D1_part2_new_figures.py` | `sets` |
| part 2, 65 | Exercise and summary | `D1_part2_ex_cake.png` | `D1_part2_new_figures.py` | `cake` |
| part 2, 77 | Go deeper | `D1_part2_G11_wrench.png` | `D1_part2_new_figures.py` | `wrench` |
| part 2, 81 | Go deeper | `D1_part2_G12_ball.png` | `D1_part2_new_figures.py` | `ball` |
| part 2, 86 | Go deeper | `D1_part2_G13_ring.png` | `D1_part2_new_figures.py` | `ring` |
| part 2, 87 | Go deeper | `D1_part2_G14_maps.png` | `D1_part2_new_figures.py` | `maps` |
| part 2, 90 | Go deeper | `D1_part2_G15_scores.jpg` | `D1_part2_new_figures_3d.py` | `scores` |
| part 2, 99 | Go deeper | `D1_part2_G18_states.png` | `D1_part2_new_figures.py` | `towel` |
| part 2, 100 | Go deeper | `D1_part2_G18_crossing.png` | `D1_part2_new_figures.py` | `crossing` |
| part 2, 102 | Go deeper | `D1_part2_G19_edge.png` | `D1_part2_new_figures.py` | `cable` |
| part 2, 104 | Go deeper | `D1_part2_G19_hang.png` | `D1_part2_new_figures.py` | `cable` |
| part 2, 105 | Go deeper | `D1_part2_G20_shape.gif` | `D1_part2_new_figures.py` | `control` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 D1/D1_part1_title_picture_and_point_clouds.py hero
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `D1_facts_and_sources.md` | Facts with their sources |  |
| `D1_part1_deck.js` | Builds the PowerPoint file, together with `D1_part1_deck_slides_a.js`, `_b.js`, `_c.js` | `D1_part1_measured.json`, `D1_part1_numbers.json` (written by the four picture scripts of part 1 below) |
| `D1_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `D1_part1_numbers.py` | Calculates the numbers of the slides again, many runs each, and writes `D1_part1_measured.json` | `D1_part1_open_words.json`, `.npz` |
| `D1_part1_breakfast.pcd` | Our breakfast cloud (179,873 points, metres, height 0 = table) for the Open3D program on slide 18. Written by `D1_part1_numbers.py pcd` |  |
| `D1_part1_new_figures.py` | Pictures and animations | `D1_part1_measured.json`, `D1_part1_open_words.json`, `.npz` |
| `D1_part1_open_words_model.py` | Asks a real word detector about the rendered table, writes `D1_part1_open_words.json` and `.npz`. Needs torch and transformers, see the head of the file |  |
| `D1_part1_find_things_by_words.py` | Small network that puts words and pictures on one map |  |
| `D1_part1_hand_eye_calibration.py` | Pictures and animations of D1.4 |  |
| `D1_part1_pose_estimation_icp.py` | Pictures and animations of D1.5 |  |
| `D1_part1_title_picture_and_point_clouds.py` | Title picture, pictures and animations of D1.1 |  |
| `D1_part1_book_figures.py` | Pictures and charts of the book chapter | all pictures of part 1, `D1_part1_measured.json` |
| `D1_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `D1_part1_webots_measurements.py` | Measures the exercise with other settings, writes `D1_part1_webots_measurements.json` |  |
| `D1_part1_webots_luck.py` | Repeats the calculation of the exercise with thousands of other random numbers, without Webots, writes `D1_part1_webots_luck.json` | `intermediate/D1_1_depth.json` (one depth picture, made with `--picture`) |
| `D1_part1_webots_recording_to_gif.py` | Webots recording to animation |  |
| `D1_shared_panel_pictures.py` | Pictures of the control panels of both exercises for slides and chapters, from hidden Webots runs |  |
| `D1_part2_deck.js` | Builds the PowerPoint file, together with `D1_part2_deck_slides_a.js`, `_b.js`, `_c.js`, `_d.js` | `D1_part2_measured.json`, `D1_part2_measured_deeper.json` |
| `D1_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `D1_part2_numbers.py` | Calculates the numbers of the main slides again, many runs each, and writes `D1_part2_measured.json` |  |
| `D1_part2_numbers_net.py` | Small network that gives marks to grasps, used by the two number scripts |  |
| `D1_part2_numbers_deeper.py` | Calculates the numbers of D1.G11 to D1.G20, writes `D1_part2_measured_deeper.json` |  |
| `D1_part2_robust.py` | Does a grasp still work if the hand arrives beside the plan? Used by scripts for numbers and pictures |  |
| `D1_part2_heaps.py` | Random heaps in a box in MuJoCo, used by `D1_part2_numbers.py reach` |  |
| `D1_part2_shake.py` | The shaking test with a round bottle in MuJoCo: which grasps count, timed closing, push of the pads at this moment, shaking, when it is held. Used by `D1_part2_numbers.py shake` and by the animation |  |
| `D1_part2_cable.py` | Energy model of a cable, and shape control with a fixed and with a corrected matrix (D1.G19, D1.G20) |  |
| `D1_part2_code_force_closure.py` | The program of D1.G11 |  |
| `D1_part2_code_robust_choice.py` | The program of D1.G14, with the six things of the exercise |  |
| `D1_part2_new_figures.py` | Pictures and animations in 2D | the two files with measured numbers, `D1_part2_webots_measurements.json` |
| `D1_part2_new_figures_3d.py` | Pictures in 3D: three jobs, grasps on the cup, scores for poses | `D1_part2_numbers.py cup` |
| `D1_part2_title_picture_and_animations_grasps_3d.py` | Title picture, animations in 3D |  |
| `D1_part2_animations_grasps_2d_and_recording.py` | Older pictures and animations in 2D, Webots recording to animation |  |
| `D1_part2_book_figures.py` | Pictures and charts of the book chapter | all pictures of part 2, the two files with measured numbers |
| `D1_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `D1_part2_webots_measurements.py` | Measures the exercise with other settings, writes `D1_part2_webots_measurements.json` |  |
| `D1_part2_numbers.json` | Written by the two older picture scripts. The slides and the chapter use the measured files above |  |
| `D1_shared_equations.py` | Equations in LaTeX, saved as pictures |  |
| `D1_shared_table_scene.py` | Simulation or calculation |  |
