# Lecture C4: code for all figures and animations

- **C4, part 1**: `C4_1_A_Map_from_Nothing.pptx` (112 slides) is built by `C4/C4_part1_deck.js`
- **C4, part 2**: `C4_2_Eyes_Lasers_and_Words.pptx` (131 slides) is built by `C4/C4_part2_deck.js`
- Exercises: `webots_exercises/C4_1_museum_at_night`, `webots_exercises/C4_2_long_corridor`

File names: new files have no slide number (`C4_part1_topic1_name.gif`, `C4_part2_topic6_name.gif`, `C4_part2_G17_name.png`), because slides move. The items “Go deeper” of part 1 are C4.G1 to C4.G10, those of part 2 are C4.G11 to C4.G25. Some topic openers and the recordings of the exercises kept their old names. Pictures of part 2 with a slide number in the name (`C4_part2_slide14_...`) that are not in this table are older versions and are not used any more.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |  | `C4_part1_title_picture.jpg` | `C4_part1_title_picture_and_opener_animations.py` | `hero` |
| part 1, 4 | Opening | `C4_part1_opening_example.png` | `C4_part1_animations_mapping_and_loop_closure.py` | `example` |
| part 1, 5 | Opening | `C4_part1_opening_scan.gif` | `C4_part1_animations_mapping_and_loop_closure.py` | `scan` |
| part 1, 6 | Opening | `C4_part1_opening_known.png` | `C4_part1_animations_mapping_and_loop_closure.py` | `known` |
| part 1, 8 | C4.1 One building, five maps | `C4_part1_slide05_topic1_opener.gif` | `C4_part1_title_picture_and_opener_animations.py` | `o1` |
| part 1, 9 | C4.1 One building, five maps | `C4_part1_topic1_five.png` | `C4_part1_pictures_map_types.py` | `five` |
| part 1, 10 | C4.1 One building, five maps | `C4_part1_topic1_beam.png` | `C4_part1_animations_mapping_and_loop_closure.py` | `beam` |
| part 1, 11 | C4.1 One building, five maps | `C4_part1_topic1_grid.gif` | `C4_part1_animations_mapping_and_loop_closure.py` | `grid` |
| part 1, 15 | C4.1 One building, five maps | `C4_part1_topic1_cells.png` | `C4_part1_pictures_map_types.py` | `cells` |
| part 1, 17 | C4.1 One building, five maps | `C4_part1_topic1_voxels.gif` | `C4_part1_pictures_map_types.py` | `vox` |
| part 1, 19 | C4.1 One building, five maps | `C4_part1_topic1_metro.png` | `C4_part1_pictures_map_types.py` | `topo` |
| part 1, 20 | C4.1 One building, five maps | `C4_part1_topic1_words.png` | `C4_part1_pictures_map_types.py` | `sem` |
| part 1, 22 | C4.2 Lost, and drawing a map | `C4_part1_slide15_topic2_opener.gif` | `C4_part1_title_picture_and_opener_animations.py` | `o2` |
| part 1, 23 | C4.2 Lost, and drawing a map | `C4_part1_topic2_wheels.gif` | `C4_part1_animations_mapping_and_loop_closure.py` | `wheels` |
| part 1, 24 | C4.2 Lost, and drawing a map | `C4_part1_topic2_turn.png` | `C4_part1_animations_mapping_and_loop_closure.py` | `turn` |
| part 1, 25 | C4.2 Lost, and drawing a map | `C4_part1_topic2_match.gif` | `C4_part1_animations_mapping_and_loop_closure.py` | `match` |
| part 1, 28 | C4.2 Lost, and drawing a map | `C4_part1_topic2_loop.gif` | `C4_part1_animations_mapping_and_loop_closure.py` | `loop` |
| part 1, 29 | C4.2 Lost, and drawing a map | `C4_part1_topic2_before_after.png` | `C4_part1_animations_mapping_and_loop_closure.py` | `before` |
| part 1, 30 | C4.2 Lost, and drawing a map | `C4_part1_topic2_springs.gif` | `C4_part1_animations_mapping_and_loop_closure.py` | `springs` |
| part 1, 32 | C4.2 Lost, and drawing a map | `C4_part1_topic2_wrong_loop.png` | `C4_part1_animations_mapping_and_loop_closure.py` | `wrong` |
| part 1, 35 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_opener.gif` | `C4_part1_title_picture_and_opener_animations.py` | `o3` |
| part 1, 39 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_mapfile.png` | `C4_part1_pictures_costmap_and_chart_data.py` | `pgm` |
| part 1, 41 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_run.gif` | `C4_part1_animations_localisation.py` | `run` |
| part 1, 42 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_weigh.png` | `C4_part1_animations_localisation.py` | `weigh` |
| part 1, 43 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_draw.png` | `C4_part1_animations_localisation.py` | `draw` |
| part 1, 45 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_twins.png` | `C4_part1_animations_localisation.py` | `twins` |
| part 1, 46 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_carried.gif` | `C4_part1_animations_localisation.py` | `carried` |
| part 1, 47 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_tf.gif` | `C4_part1_animations_localisation.py` | `tf` |
| part 1, 48 | C4.3 From the first scan to “go to the dinosaur” | `C4_part1_topic3_arrows.png` | `C4_part1_animations_localisation.py` | `arrows` |
| part 1, 53 | C4.4 A landscape of danger | `C4_part1_slide36_topic4_opener.gif` | `C4_part1_title_picture_and_opener_animations.py` | `o4` |
| part 1, 54 | C4.4 A landscape of danger | `C4_part1_topic4_layers.gif` | `C4_part1_animations_costmap_and_local_planner.py` | `layers` |
| part 1, 58 | C4.4 A landscape of danger | `C4_part1_topic4_doors.png` | `C4_part1_animations_costmap_and_local_planner.py` | `doors` |
| part 1, 59 | C4.4 A landscape of danger | `C4_part1_topic4_foot.png` | `C4_part1_animations_costmap_and_local_planner.py` | `foot` |
| part 1, 60 | C4.4 A landscape of danger | `C4_part1_topic4_person.gif` | `C4_part1_animations_costmap_and_local_planner.py` | `person` |
| part 1, 63 | C4.4 A landscape of danger | `C4_part1_topic4_motions.gif` | `C4_part1_animations_costmap_and_local_planner.py` | `dwa` |
| part 1, 64 | C4.4 A landscape of danger | `C4_part1_topic4_rules.png` | `C4_part1_pictures_costmap_and_chart_data.py` | `rules` |
| part 1, 66 | Exercise and wrap-up | `C4_part1_slide46_simulation_ex1.gif` | `C4_shared_webots_recordings_to_gif.py` | `ex1` |
| part 1, 68 | Exercise and wrap-up | `C4_part1_exercise_panel_first.png` | `C4_shared_panel_pictures.py` | `C4_1` |
| part 1, 87 | Go deeper | `C4_part1_G2_tree.png` | `C4_part1_go_deeper.py` | `tree` |
| part 1, 89 | Go deeper | `C4_part1_G3_line.png` | `C4_part1_go_deeper.py` | `line` |
| part 1, 92 | Go deeper | `C4_part1_G3_search.png` | `C4_part1_go_deeper.py` | `search` |
| part 1, 95 | Go deeper | `C4_part1_G4_matrix.png` | `C4_part1_go_deeper.py` | `matrix` |
| part 1, 99 | Go deeper | `C4_part1_G5_robust.png` | `C4_part1_go_deeper.py` | `robust` |
| part 1, 101 | Go deeper | `C4_part1_G6_field.png` | `C4_part1_go_deeper.py` | `field` |
| part 1, 104 | Go deeper | `C4_part1_G7_turned.png` | `C4_part1_go_deeper.py` | `turned` |
| part 1, 108 | Go deeper | `C4_part1_G8_circles.png` | `C4_part1_go_deeper.py` | `circles` |
| part 2, 1 |  | `C4_part2_title_picture.jpg` | `C4_part2_title_picture_and_opener_animations.py` | `hero` |
| part 2, 3 | Opening | `C4_part2_opening_flyer.jpg` | `C4_part2_figures.py` | `flyer` |
| part 2, 6 | Opening | `C4_part2_opening_three_maps.png` | `C4_part2_keyframes_and_dense_map.py` | `dense` |
| part 2, 8 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_opener.gif` | `C4_part2_title_picture_and_opener_animations.py` | `o5` |
| part 2, 9 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_corners.gif` | `C4_part2_visual_features.py` | `feat` |
| part 2, 10 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_two_views.png` | `C4_part2_bundle_adjustment.py` | `tri` |
| part 2, 12 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_toy.png` | `C4_part2_bundle_adjustment.py` | `scale` |
| part 2, 14 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_push.gif` | `C4_part2_figures.py` | `push` |
| part 2, 16 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_size.png` | `C4_part2_figures.py` | `size` |
| part 2, 17 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_keyframes.png` | `C4_part2_keyframes_and_dense_map.py` | `kf` |
| part 2, 18 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_adjust.gif` | `C4_part2_bundle_adjustment.py` | `ba` |
| part 2, 20 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_words.png` | `C4_part2_figures.py` | `words` |
| part 2, 21 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_two_rounds.png` | `C4_part2_visual_features.py` | `bow` |
| part 2, 24 | C4.5 A robot that navigates with its eyes | `C4_part2_topic5_four_pictures.png` | `C4_part2_visual_features.py` | `kill` |
| part 2, 29 | C4.6 Feeling the way with light | `C4_part2_topic6_opener.gif` | `C4_part2_title_picture_and_opener_animations.py` | `o6` |
| part 2, 30 | C4.6 Feeling the way with light | `C4_part2_topic6_scans.gif` | `C4_part2_lidar_scan_matching.py` | `acc` |
| part 2, 31 | C4.6 Feeling the way with light | `C4_part2_topic6_icp.gif` | `C4_part2_lidar_scan_matching.py` | `icp` |
| part 2, 35 | C4.6 Feeling the way with light | `C4_part2_topic6_corridor.gif` | `C4_part2_lidar_scan_matching.py` | `corr` |
| part 2, 37 | C4.6 Feeling the way with light | `C4_part2_topic6_blind.png` | `C4_part2_figures.py` | `blind` |
| part 2, 38 | C4.6 Feeling the way with light | `C4_part2_topic6_bent.gif` | `C4_part2_lidar_scan_matching.py` | `deskew` |
| part 2, 40 | C4.6 Feeling the way with light | `C4_part2_topic6_together.png` | `C4_part2_figures.py` | `together` |
| part 2, 42 | C4.7 Maps that look like the world | `C4_part2_topic7_opener.gif` | `C4_part2_title_picture_and_opener_animations.py` | `o7` |
| part 2, 43 | C4.7 Maps that look like the world | `C4_part2_topic7_ruler.png` | `C4_part2_figures.py` | `ruler` |
| part 2, 44 | C4.7 Maps that look like the world | `C4_part2_topic7_cubes.gif` | `C4_part2_dense_maps_tsdf_and_splatting.py` | `tsdf` |
| part 2, 46 | C4.7 Maps that look like the world | `C4_part2_topic7_free_space.gif` | `C4_part2_dense_maps_tsdf_and_splatting.py` | `esdf` |
| part 2, 48 | C4.7 Maps that look like the world | `C4_part2_topic7_blobs.gif` | `C4_part2_dense_maps_tsdf_and_splatting.py` | `gs` |
| part 2, 52 | C4.8 “Bring me to the dinosaur” | `C4_part2_topic8_opener.gif` | `C4_part2_title_picture_and_opener_animations.py` | `o8` |
| part 2, 53 | C4.8 “Bring me to the dinosaur” | `C4_part2_topic8_ask.gif` | `C4_part2_exploration_semantics_and_errors.py` | `ask` |
| part 2, 54 | C4.8 “Bring me to the dinosaur” | `C4_part2_topic8_arrows.png` | `C4_part2_figures.py` | `arrows` |
| part 2, 58 | C4.8 “Bring me to the dinosaur” | `C4_part2_topic8_fridge.gif` | `C4_part2_exploration_semantics_and_errors.py` | `front` |
| part 2, 59 | C4.8 “Bring me to the dinosaur” | `C4_part2_topic8_homes.png` | `C4_part2_figures.py` | `homes` |
| part 2, 66 | C4.9 How good is it? | `C4_part2_topic9_opener.gif` | `C4_part2_title_picture_and_opener_animations.py` | `o9` |
| part 2, 68 | C4.9 How good is it? | `C4_part2_topic9_absolute.gif` | `C4_part2_exploration_semantics_and_errors.py` | `ate` |
| part 2, 70 | C4.9 How good is it? | `C4_part2_topic9_relative.png` | `C4_part2_exploration_semantics_and_errors.py` | `ate` |
| part 2, 72 | C4.9 How good is it? | `C4_part2_topic9_drives.png` | `C4_part2_figures.py` | `drives` |
| part 2, 78 | Exercise | `C4_part2_exercise_run.gif` | `C4_part2_figures.py` | `run` |
| part 2, 80 | Exercise | `C4_part2_exercise_panel_first.png` | `C4_shared_panel_pictures.py` | `C4_2` |
| part 2, 100 | Go deeper | `C4_part2_G11_matrix.png` | `C4_part2_go_deeper.py` | `matrix` |
| part 2, 103 | Go deeper | `C4_part2_G13_graph.png` | `C4_part2_go_deeper.py` | `graph` |
| part 2, 113 | Go deeper | `C4_part2_G17_ellipses.png` | `C4_part2_go_deeper.py` | `ellipses` |
| part 2, 129 | Go deeper | `C4_part2_G24_frames.png` | `C4_part2_go_deeper.py` | `frames` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 C4/C4_part1_title_picture_and_opener_animations.py hero
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `C4_facts_and_sources.md` | Facts with their sources |  |
| `C4_part1_animations_costmap_and_local_planner.py` | Pictures and animations of C4.4 |  |
| `C4_part1_animations_localisation.py` | Pictures and animations of C4.3 | `C4_part1_particle_filter.py` |
| `C4_part1_animations_mapping_and_loop_closure.py` | Pictures and animations of the opening, of the grid map (C4.1) and of C4.2 |  |
| `C4_part1_book_figures.py` | Figures of the book chapter | all pictures and animations of part 1 |
| `C4_part1_chart_data.json` | Data of the charts, written by `C4_part1_numbers.py` |  |
| `C4_part1_check_code_on_slides.py` | Runs the code of the slides and of the chapter, and calculates the answers of “Check yourself” again |  |
| `C4_part1_deck.js` | Builds the PowerPoint file | `C4_part1_chart_data.json`, `C4_part1_measured.json` |
| `C4_part1_deck_slides_a.js` | Slides of the opening, C4.1 and C4.2, loaded by the deck script |  |
| `C4_part1_deck_slides_b.js` | Slides of C4.3, C4.4 and the exercise, loaded by the deck script |  |
| `C4_part1_deck_slides_c.js` | Slides “Go deeper”, loaded by the deck script |  |
| `C4_part1_drawing.py` | The museum from above, the drive with its scans, maps, costs and paths: used by all scripts of part 1 | `C4_shared_slam_2d.py` |
| `C4_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C4_part1_exercise_without_webots.py` | The exercise in plain Python, without Webots: calculated beams instead of the laser of Webots |  |
| `C4_part1_go_deeper.py` | Figures and measurements of the slides “Go deeper” | `C4_part1_particle_filter.py` |
| `C4_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `C4_part1_measured.json` | Results of the long measurements (200 drives or 200 pairs of scans per line), written by `C4_part1_numbers.py --measure` |  |
| `C4_part1_numbers.py` | Calculates all numbers of the slides and of the chapter. With `--measure` it repeats the long measurements first (about 15 minutes) | `C4_shared_museum_point_cloud.py` |
| `C4_part1_particle_filter.py` | The particle filter of C4.3: move, weigh, draw again |  |
| `C4_part1_pictures_costmap_and_chart_data.py` | The painted rules (C4.4) and the map file (C4.3) |  |
| `C4_part1_pictures_map_types.py` | Pictures and animations of C4.1 | `C4_shared_museum_point_cloud.py` |
| `C4_part1_title_picture_and_opener_animations.py` | Title picture, animations of the topic openers | `C4_shared_museum_point_cloud.py` |
| `C4_part1_webots_results.txt` | What the eight runs of the exercise print (table “Six experiments: what we measured”) | `tools/run_exercise.py` |
| `C4_part2_book_figures.py` | Figures of the book chapter: frames, pictures, charts | all pictures and animations of part 2, `C4_part2_measured.json` |
| `C4_part2_bundle_adjustment.py` | Two views, museum or model, moving cameras and points together (C4.5) |  |
| `C4_part2_corridor_runs.json` | The exercise with 100 different noises, written by `C4_part2_exercise_without_webots.py many 100` |  |
| `C4_part2_deck.js` | Builds the PowerPoint file | `C4_part2_measured.json` |
| `C4_part2_deck_slides_a.js` | Slides of the opening and C4.5, loaded by the deck script |  |
| `C4_part2_deck_slides_b.js` | Slides of C4.6 to C4.9, the exercise and the sources, loaded by the deck script |  |
| `C4_part2_deck_slides_c.js` | Slides “Go deeper”, loaded by the deck script |  |
| `C4_part2_dense_maps_tsdf_and_splatting.py` | Distance cubes, free space and soft blobs (C4.7) | `C4_part2_gaussian_splatting.c` |
| `C4_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C4_part2_exercise_without_webots.py` | The exercise in plain Python, without Webots, with one or many noises |  |
| `C4_part2_exploration.json` | One search for the fridge, for the animation |  |
| `C4_part2_exploration_10_runs.json` | Results of ten searches of the first version (December 2026), replaced by the 400 homes in `C4_part2_measured.json` |  |
| `C4_part2_exploration_semantics_and_errors.py` | Asking the map, the search for the fridge (C4.8), errors of a path (C4.9) |  |
| `C4_part2_figures.py` | New pictures and animations of December 2026 | `C4_part2_measured.json` |
| `C4_part2_gaussian_splatting.c` | The training of the soft blobs in the plane |  |
| `C4_part2_go_deeper.py` | Pictures of the slides “Go deeper” | `C4_part2_measured.json` |
| `C4_part2_keyframes.json` | Places of the keyframes |  |
| `C4_part2_keyframes_and_dense_map.py` | Keyframes (C4.5) and the three maps of the opening | `C4_shared_museum_scene.py` |
| `C4_shared_panel_pictures.py` | Pictures of the control panels of both exercises for deck and chapter: runs a hidden Webots and a hidden browser |  |
| `C4_part2_lidar_scan_matching.py` | Scans, ICP, the corridor and the bent scan (C4.6) | `C4_shared_museum_point_cloud.py` |
| `C4_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `C4_part2_measured.json` | Results of the long measurements, written by `C4_part2_numbers.py --measure` |  |
| `C4_part2_numbers.py` | Calculates all numbers of the slides and of the chapter. With `--measure` it repeats the long measurements first (about 20 minutes) | `C4_part2_visual_features.py tour` |
| `C4_part2_scan_matching_basin.json` | Results of the first version (which first guesses ICP can correct); the slides use the larger test of part 1 |  |
| `C4_part2_search_with_words.py` | The search for the fridge in 400 random homes |  |
| `C4_part2_title_picture_and_opener_animations.py` | Title picture, animations of the topic openers | `C4_shared_museum_point_cloud.py` |
| `C4_part2_trajectory_error.json` | Errors of the drive that is shown in C4.9 |  |
| `C4_part2_visual_features.py` | Camera tour, corners, list of words, four pictures (C4.5) | `C4_shared_museum_scene.py` |
| `C4_part2_webots_experiments.py` | Runs the exercise in a hidden Webots with all settings of its README |  |
| `C4_part2_webots_results.txt` | What the runs of the exercise print (table “Six experiments: what we measured”) | `tools/run_exercise.py` |
| `C4_shared_drawing_helpers.py` | Simulation or calculation |  |
| `C4_shared_museum_point_cloud.py` | Simulation or calculation. 3D laser scans of the museum from the tour: /tmp/robotics/C4/cloud.npz (P, L label, O origin index) |  |
| `C4_shared_museum_scene.py` | Simulation or calculation |  |
| `C4_shared_slam_2d.py` | Simulation or calculation. 2D museum, laser robot, odometry, ICP, occupancy grid, pose graph (SE2). Everything in metres and radians. |  |
| `C4_shared_tool_look_at_frames.py` | Small tool for looking at results |  |
| `C4_shared_webots_recordings_to_gif.py` | Webots recording to animation. Webots recordings of the two exercises to animations (written again on 26 December 2026: the first version was a command with arguments) |  |
| `intermediate/` | Results of long calculations, so that you do not have to repeat them | |
