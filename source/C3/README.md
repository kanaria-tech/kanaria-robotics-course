# Lecture C3: code for all figures and animations

- **C3, part 1**: `C3_1_From_Pixels_to_Positions.pptx` (131 slides) is built by `C3/C3_part1_deck.js`
- **C3, part 2**: `C3_2_How_Sure_Are_You.pptx` (136 slides) is built by `C3/C3_part2_deck.js`
- Exercises: `webots_exercises/C3_1_find_the_dock`, `webots_exercises/C3_2_how_sure`

File names: `C3_part1_slide14_topic2_name.gif` is used in lecture C3, part 1, slide 14, topic C3.2. New files have no slide number (`C3_part1_topic1_name.gif`, `C3_part1_G4_name.png`), because slides move. Older files still carry the number of the slide in the first edition; the table below has the present numbers.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |  | `C3_part1_title_picture.jpg` | `C3_part1_title_picture.py` | all |
| part 1, 3 | Opening | `C3_part1_topic1_numbers.gif` | `C3_part1_cup_figures.py` | `numbers` |
| part 1, 4 | Opening | `C3_part1_topic1_rgb.png` | `C3_part1_cup_figures.py` | `edge` |
| part 1, 5 | Opening | `C3_part1_topic1_edge.png` | `C3_part1_cup_figures.py` | `edge` |
| part 1, 6 | Opening | `C3_part1_opening_scene.jpg` | `C3_part1_cup_figures.py` | `scene` |
| part 1, 8 | C3.1 Camera model, stereo and depth | `C3_part1_slide05_topic1_opener.gif` | `C3_part1_camera_depth_stereo_and_flow.py` | `o1` |
| part 1, 9 | C3.1 Camera model, stereo and depth | `C3_part1_topic1_ray.gif` | `C3_part1_cup_figures.py` | `ray` |
| part 1, 10 | C3.1 Camera model, stereo and depth | `C3_part1_topic1_lens.png` | `C3_part1_cup_figures.py` | `lens` |
| part 1, 11 | C3.1 Camera model, stereo and depth | `C3_part1_topic1_back.jpg` | `C3_part1_cup_figures.py` | `back` |
| part 1, 13, 14 | C3.1 Camera model, stereo and depth | `C3_part1_slide08_topic1_floor.gif` | `C3_part1_animations_2d.py` | `floor` |
| part 1, 15, 16 | C3.1 Camera model, stereo and depth | `C3_part1_topic1_search.gif` | `C3_part1_cup_figures.py` | `search` |
| part 1, 17 | C3.1 Camera model, stereo and depth | `C3_part1_slide10_topic1_st_d.jpg` | `C3_part1_camera_depth_stereo_and_flow.py` | `stereo` |
| part 1, 18, 20 | C3.1 Camera model, stereo and depth | `C3_part1_slide03_opening_rgb.jpg` | `C3_part1_camera_depth_stereo_and_flow.py` | `rgbd` |
| part 1, 18 | C3.1 Camera model, stereo and depth | `C3_part1_slide11_topic1_dep.jpg` | `C3_part1_camera_depth_stereo_and_flow.py` | `rgbd` |
| part 1, 18, 19 | C3.1 Camera model, stereo and depth | `C3_part1_slide11_topic1_cloud.jpg` | `C3_part1_camera_depth_stereo_and_flow.py` | `rgbd` |
| part 1, 21, 126 | C3.1 Camera model, stereo and depth | `C3_part1_topic1_scale.png` | `C3_part1_cup_figures.py` | `scale` |
| part 1, 22 | C3.6 Fiducial markers | `C3_part1_slide13_topic6_opener.gif` | `C3_part1_marker_detection.py` | `o2` |
| part 1, 24 | C3.6 Fiducial markers | `C3_part1_slide15_topic6_pipe.png` | `C3_part1_marker_detection.py` | `pipe` |
| part 1, 26 | C3.6 Fiducial markers | `C3_part1_topic6_known.png` | `C3_part1_cup_figures.py` | `known` |
| part 1, 27 | C3.6 Fiducial markers | `C3_part1_slide16_topic6_pnp.gif` | `C3_part1_marker_detection.py` | `pnp` |
| part 1, 28 | C3.6 Fiducial markers | `C3_part1_topic6_poses.gif` | `C3_part1_cup_figures.py` | `poses` |
| part 1, 29 | C3.6 Fiducial markers | `C3_part1_topic6_edges.png` | `C3_part1_cup_figures.py` | `edges` |
| part 1, 31 | C3.6 Fiducial markers | `C3_part1_slide19_topic6_flip.png` | `C3_part1_animations_2d.py` | `flip` |
| part 1, 33 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide21_topic7_opener.gif` | `C3_part1_animations_2d.py` | `o3` |
| part 1, 34 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide22_topic7_patch.png` | `C3_part1_camera_depth_stereo_and_flow.py` | `patch` |
| part 1, 35 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide23_topic7_m_all.jpg` | `C3_part1_camera_depth_stereo_and_flow.py` | `match` |
| part 1, 36, 37 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide24_topic7_ransac.gif` | `C3_part1_animations_2d.py` | `ransac` |
| part 1, 38 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide25_topic7_m_in.jpg` | `C3_part1_camera_depth_stereo_and_flow.py` | `match` |
| part 1, 39, 40 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide26_topic7_flow.gif` | `C3_part1_camera_depth_stereo_and_flow.py` | `flow` |
| part 1, 41, 117 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide27_topic7_pat.png` | `C3_part1_animations_2d.py` | `pat` |
| part 1, 42, 118 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide28_topic7_ttc.gif` | `C3_part1_animations_2d.py` | `ttc` |
| part 1, 43, 44 | C3.7 Features, optical flow, visual odometry | `C3_part1_slide29_topic7_vo.gif` | `C3_part1_camera_depth_stereo_and_flow.py` | `vo` |
| part 1, 46 | C3.5 Detection and segmentation on a robot | `C3_part1_slide31_topic5_opener.gif` | `C3_part1_object_detection.py` | `o4` |
| part 1, 47 | C3.5 Detection and segmentation on a robot | `C3_part1_slide32_topic5_q1.jpg` | `C3_part1_object_detection.py` | `four` |
| part 1, 47 | C3.5 Detection and segmentation on a robot | `C3_part1_slide32_topic5_q2.jpg` | `C3_part1_object_detection.py` | `four` |
| part 1, 47 | C3.5 Detection and segmentation on a robot | `C3_part1_slide32_topic5_q3.jpg` | `C3_part1_object_detection.py` | `four` |
| part 1, 47 | C3.5 Detection and segmentation on a robot | `C3_part1_slide32_topic5_q4.jpg` | `C3_part1_object_detection.py` | `four` |
| part 1, 48 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_net.png` | `C3_part1_cup_figures.py` | `net` |
| part 1, 49, 60 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_cup_box.jpg` | `C3_part1_cup_figures.py` | `box` |
| part 1, 50 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_missed.jpg` | `C3_part1_cup_figures.py` | `box` |
| part 1, 51, 120 | C3.5 Detection and segmentation on a robot | `C3_part1_slide34_topic5_nms1.jpg` | `C3_part1_object_detection.py` | `nms` |
| part 1, 52 | C3.5 Detection and segmentation on a robot | `C3_part1_slide34_topic5_nms2.jpg` | `C3_part1_object_detection.py` | `nms` |
| part 1, 54 | C3.5 Detection and segmentation on a robot | `C3_part1_slide36_topic5_thr.gif` | `C3_part1_object_detection.py` | `thr` |
| part 1, 55 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_waffle.png` | `C3_part1_cup_figures.py` | `waffle` |
| part 1, 58 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_cup_depth.png` | `C3_part1_cup_figures.py` | `box` |
| part 1, 59 | C3.5 Detection and segmentation on a robot | `C3_part1_slide41_topic5_trap.png` | `C3_part1_picture_detector_trap.py` | all |
| part 1, 61 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_plain_good.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 61 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_plain_dark.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 61 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_plain_glare.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 61 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_plain_low.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 61 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_plain_blur.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 61 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_plain_up.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 62 | C3.5 Detection and segmentation on a robot | `C3_part1_slide43_topic5_sp_good.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 62 | C3.5 Detection and segmentation on a robot | `C3_part1_slide43_topic5_sp_dark.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 62 | C3.5 Detection and segmentation on a robot | `C3_part1_slide43_topic5_sp_glare.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 62 | C3.5 Detection and segmentation on a robot | `C3_part1_slide43_topic5_sp_low.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 62 | C3.5 Detection and segmentation on a robot | `C3_part1_slide43_topic5_sp_blur.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 62 | C3.5 Detection and segmentation on a robot | `C3_part1_slide43_topic5_sp_up.jpg` | `C3_part1_object_detection_extra.py` | `row` |
| part 1, 66 | C3.5 Detection and segmentation on a robot | `C3_part1_slide42_topic5_free.jpg` | `C3_part1_object_detection_extra.py` | `free` |
| part 1, 67 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_job_floor.jpg` | `C3_part1_masks_figures.py` | `jobs` |
| part 1, 67 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_job_cup.jpg` | `C3_part1_masks_figures.py` | `jobs` |
| part 1, 67 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_job_stain.jpg` | `C3_part1_masks_figures.py` | `jobs` |
| part 1, 67 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_job_cable.jpg` | `C3_part1_masks_figures.py` | `jobs` |
| part 1, 67 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_job_people.jpg` | `C3_part1_masks_figures.py` | `jobs` |
| part 1, 69 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_mask_names.png` | `C3_part1_masks_figures.py` | `names` |
| part 1, 71 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_mask_rooms.jpg` | `C3_part1_masks_figures.py` | `rooms` |
| part 1, 72 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_mask_curves.png` | `C3_part1_masks_figures.py` | `curves` |
| part 1, 73 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_mask_count.png` | `C3_part1_masks_figures.py` | `count` |
| part 1, 74 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_mask_trap.png` | `C3_part1_masks_figures.py` | `trap` |
| part 1, 75 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_mask_help.png` | `C3_part1_masks_figures.py` | `help` |
| part 1, 76 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_mask_distance.png` | `C3_part1_masks_figures.py` | `distance` |
| part 1, 77 | C3.5 Detection and segmentation on a robot | `C3_part1_topic5_mask_light.png` | `C3_part1_masks_figures.py` | `light` |
| part 1, 78 | This week in simulation | `C3_part1_slide46_simulation_ex1.gif` | `C3_part1_webots_recording_to_gif.py` | all |
| part 1, 80 | This week in simulation | `C3_part1_exercise_panel_first.png` | `C3_shared_panel_pictures.py` | `C3_1` |
| part 1, 100 | Go deeper, C3.G1 | `C3_part1_G1_distortion.jpg` | `C3_part1_deeper.py` | `calib` |
| part 1, 103 | Go deeper, C3.G2 | `C3_part1_G2_corner.png` | `C3_part1_deeper.py` | `corner` |
| part 1, 104 | Go deeper, C3.G2 | `C3_part1_G2_track.png` | `C3_part1_deeper.py` | `track` |
| part 1, 107 | Go deeper, C3.G4 | `C3_part1_G4_epipolar.jpg` | `C3_part1_deeper.py` | `epi` |
| part 1, 109 | Go deeper, C3.G4 | `C3_part1_G4_triangle.png` | `C3_part1_deeper.py` | `tri2` |
| part 1, 110 | Go deeper, C3.G4 | `C3_part1_G4_homography.jpg` | `C3_part1_deeper.py` | `epi` |
| part 1, 111 | Go deeper, C3.G5 | `C3_part1_G5_error.png` | `C3_part1_deeper.py` | `stereo` |
| part 1, 114 | Go deeper, C3.G6 | `C3_part1_G6_two_valleys.png` | `C3_part1_deeper.py` | `flip` |
| part 1, 121 | Go deeper, C3.G8 | `C3_part1_G8_augment.jpg` | `C3_part1_deeper.py` | `aug` |
| part 1, 122 | Go deeper, C3.G9 | `C3_part1_G9_curves.png` | `C3_part1_deeper.py` | `pr` |
| part 2, 1 | Opening | `C3_part2_title_picture.jpg` | `C3_part2_particle_filter.py` | `hero` |
| part 2, 5 | Opening | `C3_part2_opening_doors.png` | `C3_part2_figures.py` | `doors` |
| part 2, 6 | Opening | `C3_part2_opening_steps.png` | `C3_part2_figures.py` | `steps` |
| part 2, 7 | C3.2 Uncertainty and the Bayes filter | `C3_part2_slide05_topic2_opener.gif` | `C3_part2_ekf_and_tracking.py` | `o2` |
| part 2, 9 | C3.2 Uncertainty and the Bayes filter | `C3_part2_topic2_tail.png` | `C3_part2_figures.py` | `tail` |
| part 2, 10 | C3.2 Uncertainty and the Bayes filter | `C3_part2_slide07_topic2_walk.gif` | `C3_part2_noise_and_kalman_filter.py` | `walk` |
| part 2, 11 | C3.2 Uncertainty and the Bayes filter | `C3_part2_slide08_topic2_100.png` | `C3_part2_noise_and_kalman_filter.py` | `hundred` |
| part 2, 13 | C3.2 Uncertainty and the Bayes filter | `C3_part2_topic2_corridor.gif` | `C3_part2_figures.py` | `corridor_steps` |
| part 2, 14 | C3.2 Uncertainty and the Bayes filter | `C3_part2_topic2_corridor_steps.png` | `C3_part2_figures.py` | `corridor_steps` |
| part 2, 18 | C3.3 The Kalman filter | `C3_part2_slide12_topic3_opener.gif` | `C3_part2_ekf_and_tracking.py` | `o3` |
| part 2, 20 | C3.3 The Kalman filter | `C3_part2_topic3_four_looks.png` | `C3_part2_figures.py` | `four_looks` |
| part 2, 23 | C3.3 The Kalman filter | `C3_part2_slide15_topic3_kf1.gif` | `C3_part2_noise_and_kalman_filter.py` | `kf1` |
| part 2, 30 | C3.3 The Kalman filter | `C3_part2_slide20_topic3_cov.png` | `C3_part2_noise_and_kalman_filter.py` | `cov` |
| part 2, 31 | C3.3 The Kalman filter | `C3_part2_topic3_direction.png` | `C3_part2_figures.py` | `direction` |
| part 2, 32 | C3.3 The Kalman filter | `C3_part2_topic3_banana.png` | `C3_part2_figures.py` | `banana` |
| part 2, 33 | C3.3 The Kalman filter | `C3_part2_slide23_topic3_ekf.gif` | `C3_part2_ekf_and_tracking.py` | `ekf` |
| part 2, 38 | C3.3 The Kalman filter | `C3_part2_topic3_gate.png` | `C3_part2_figures.py` | `gate` |
| part 2, 40 | C3.3 The Kalman filter | `C3_part2_topic3_many_runs.png` | `C3_part2_figures.py` | `many_runs` |
| part 2, 42 | C3.4 Particle filters | `C3_part2_slide28_topic4_opener.gif` | `C3_part2_particle_filter.py` | `o4` |
| part 2, 43 | C3.4 Particle filters | `C3_part2_slide29_topic4_pf.gif` | `C3_part2_particle_filter.py` | `gif` |
| part 2, 44 | C3.4 Particle filters | `C3_part2_slide30_topic4_pf3.png` | `C3_part2_particle_filter.py` | `stills` |
| part 2, 46 | C3.4 Particle filters | `C3_part2_slide31_topic4_wheel.gif` | `C3_part2_particle_filter.py` | `wheel` |
| part 2, 52 | C3.8 Tracking people and objects | `C3_part2_slide36_topic8_opener.gif` | `C3_part2_ekf_and_tracking.py` | `o8` |
| part 2, 53 | C3.8 Tracking people and objects | `C3_part2_slide37_topic8_track.gif` | `C3_part2_ekf_and_tracking.py` | `track` |
| part 2, 56 | C3.8 Tracking people and objects | `C3_part2_slide39_topic8_assoc.png` | `C3_part2_ekf_and_tracking.py` | `assocnum` |
| part 2, 57 | C3.8 Tracking people and objects | `C3_part2_topic8_predicted.png` | `C3_part2_figures.py` | `predicted` |
| part 2, 58 | C3.8 Tracking people and objects | `C3_part2_slide40_topic8_occ.gif` | `C3_part2_ekf_and_tracking.py` | `occ` |
| part 2, 61 | C3.8 Tracking people and objects | `C3_part2_topic8_future.png` | `C3_part2_figures.py` | `future` |
| part 2, 62 | C3.10 Following one thing | `C3_part2_topic10_opener.gif` | `C3_part2_one_thing_figures.py` | `opener` |
| part 2, 64 | C3.10 Following one thing | `C3_part2_topic10_steps.gif` | `C3_part2_one_thing_figures.py` | `steps` |
| part 2, 66 | C3.10 Following one thing | `C3_part2_topic10_views.png` | `C3_part2_one_thing_figures.py` | `views` |
| part 2, 67 | C3.10 Following one thing | `C3_part2_topic10_slide.gif` | `C3_part2_one_thing_figures.py` | `slide` |
| part 2, 69 | C3.10 Following one thing | `C3_part2_topic10_lost.gif` | `C3_part2_one_thing_figures.py` | `lost` |
| part 2, 71 | C3.10 Following one thing | `C3_part2_topic10_time.png` | `C3_part2_one_thing_figures.py` | `time` |
| part 2, 75 | C3.9 Factor graphs | `C3_part2_slide43_topic9_opener.gif` | `C3_part2_factor_graphs.py` | `o9` |
| part 2, 76 | C3.9 Factor graphs | `C3_part2_slide44_topic9_smooth.gif` | `C3_part2_factor_graphs.py` | `smooth` |
| part 2, 77 | C3.9 Factor graphs | `C3_part2_slide45_topic9_spring.gif` | `C3_part2_factor_graphs.py` | `spring` |
| part 2, 78 | C3.9 Factor graphs | `C3_part2_topic9_stiff.png` | `C3_part2_figures.py` | `stiff` |
| part 2, 80 | C3.9 Factor graphs | `C3_part2_slide46_topic9_sparse.png` | `C3_part2_factor_graphs.py` | `sparse` |
| part 2, 81 | C3.9 Factor graphs | `C3_part2_topic9_square.png` | `C3_part2_figures.py` | `square` |
| part 2, 82 | C3.9 Factor graphs | `C3_part2_slide48_topic9_robust.png` | `C3_part2_factor_graphs.py` | `robust` |
| part 2, 86 | This week in simulation | `C3_part2_exercise_how_sure.gif` | `C3_part2_webots_pictures.py` | `gif` |
| part 2, 88 | This week in simulation | `C3_part2_exercise_panel_first.png` | `C3_shared_panel_pictures.py` | `C3_2` |
| part 2, 107 | Go deeper | `C3_part2_G11_motion.png` | `C3_part2_figures_deeper.py` | `motion` |
| part 2, 108 | Go deeper | `C3_part2_G11_beam.png` | `C3_part2_figures_deeper.py` | `beam` |
| part 2, 115 | Go deeper | `C3_part2_G14_unscented.png` | `C3_part2_figures_deeper.py` | `unscented` |
| part 2, 126 | Go deeper | `C3_part2_G18_mahalanobis.png` | `C3_part2_figures_deeper.py` | `mahalanobis` |
| part 2, 129 | Go deeper | `C3_part2_G19_names.png` | `C3_part2_figures_deeper.py` | `names` |
| part 2, 132 | Go deeper, C3.G21 | `C3_part2_G21_peak.png` | `C3_part2_one_thing_figures.py` | `peak` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 C3/C3_part1_camera_depth_stereo_and_flow.py rgbd
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `C3_facts_and_sources.md` | Facts with their sources |  |
| `C3_part1_animations_2d.json` | Pictures and animations |  |
| `C3_part1_animations_2d.py` | Pictures and animations. Flat figures of deck 1. python3 C3/C3_part1_animations_2d.py name ...  (floor ransac o3 pat ttc flip) |  |
| `C3_part1_book_figures.py` | Figures of the book chapter | all pictures and animations of part 1 |
| `C3_part1_camera_depth_stereo_and_flow.py` | Simulation or calculation | `C3_shared_textured_room.py` |
| `C3_part1_camera_numbers.json` | Calculates numbers for charts and text |  |
| `C3_part1_check_code_on_slides.py` | Runs the code of the slides and of the chapter, and calculates the answers of “Check yourself” again | `C3_part1_deeper.py ratio` |
| `C3_part1_cup_figures.json` | Results |  |
| `C3_part1_cup_figures.py` | The cup on the table: numbers, edges, lens, way back, search along the line, box and distance (main slides) | `C3_part1_scene.py`, `C3_part1_yolox_detector.py` |
| `C3_part1_deck.js` | Builds the PowerPoint file |  |
| `C3_part1_deck_slides_a.js` | Slides of the deck, loaded by the deck script |  |
| `C3_part1_deck_slides_b.js` | Slides of the deck, loaded by the deck script |  |
| `C3_part1_deck_slides_c.js` | Slides “Go deeper”, loaded by the deck script |  |
| `C3_part1_deck_slides_masks.js` | Slides about masks for a robot (second half of C3.5), loaded by `C3_part1_deck_slides_b.js` | `C3_part1_masks_numbers.json` |
| `C3_part1_deck_slides_masks_deeper.js` | Slides of C3.G20, loaded by `C3_part1_deck_slides_c.js` | `C3_part1_masks_numbers.json` |
| `C3_part1_deeper.json` | Results |  |
| `C3_part1_deeper.py` | Figures and measurements of the slides “Go deeper” | `C3_part1_scene.py` |
| `C3_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C3_part1_exercise_without_webots.py` | The exercise in plain Python, without Webots |  |
| `C3_part1_marker_detection.json` | Results |  |
| `C3_part1_marker_detection.py` | Simulation or calculation |  |
| `C3_part1_masks_figures.py` | Pictures of the slides about masks. Parts: jobs count names rooms curves trap help distance light | `C3_part1_masks_rooms.py`, `C3_part1_masks_training.py` |
| `C3_part1_masks_numbers.json` | Results of all trainings and tests. The slides use the part `summary` |  |
| `C3_part1_masks_rooms.py` | Simulated rooms with perfect masks: eight for the training, four new ones for the test. `into=FOLDER` for a fresh run | `C3_shared_textured_room.py` |
| `C3_part1_masks_table.py` | Medians, ranges and tests of the trainings, from the single results. Run it to verify the results that come with the course | `C3_part1_masks_numbers.json` |
| `C3_part1_masks_training.py` | Trains and tests the networks for masks. Needs PyTorch: `../work/venv_torch/bin/python`. `all into=FOLDER` repeats everything from the beginning in a new folder, about 1.5 hours | `C3_part1_masks_rooms.py`, `C3_part1_masks_table.py` |
| `C3_part1_numbers.py` | Prints the numbers that are calculated by hand on the slides and in the chapter | the results in the json files |
| `C3_part1_object_detection.json` | Results |  |
| `C3_part1_object_detection.py` | Simulation or calculation | `C3_shared_textured_room.py` |
| `C3_part1_object_detection_extra.py` | Simulation or calculation. calibration of the scores, picture row of the spoiled pictures, free floor from one picture, matching cost along the search line |  |
| `C3_part1_picture_detector_trap.py` | Simulation or calculation |  |
| `C3_part1_pnp_example.py` | The marker program of C3.G6 with a test picture |  |
| `C3_part1_scene.py` | The table with the cup, seen by the camera of the robot | `C3_shared_textured_room.py` |
| `C3_part1_title_picture.py` | Title picture, animations of the topic openers |  |
| `C3_part1_webots_recording_to_gif.py` | Webots recording to animation |  |
| `C3_part1_webots_results.txt` | Results of the exercise in Webots with all settings |  |
| `C3_part1_yolox_detector.py` | Simulation or calculation | `C3_shared_textured_room.py` |
| `C3_part2_book_figures.py` | Figures of the book chapter: `frames` takes pictures out of the animations, `charts` draws the charts | all pictures and animations of part 2, `C3_part2_numbers.json` |
| `C3_part2_check_code_on_slides.py` | Runs the programs of the slides and of the chapter, and calculates the answers of “Check yourself” again |  |
| `C3_part2_deck.js` | Builds the PowerPoint file |  |
| `C3_part2_deck_slides_a.js` | Slides of the deck, loaded by the deck script |  |
| `C3_part2_deck_slides_b.js` | Slides of the deck, loaded by the deck script |  |
| `C3_part2_deck_slides_c.js` | Slides “Go deeper”, loaded by the deck script |  |
| `C3_part2_deck_slides_one_thing.js` | Slides of C3.10, loaded by `C3_part2_deck_slides_b.js` | `C3_part2_one_thing_numbers.json` |
| `C3_part2_deck_slides_one_thing_deeper.js` | Slides of C3.G21, loaded by `C3_part2_deck_slides_c.js` |`C3_part2_one_thing_numbers.json` |
| `C3_part2_ekf_and_tracking.json` | Results |  |
| `C3_part2_ekf_and_tracking.py` | Simulation or calculation. Tracking people (C3.8) and factor graphs (C3.9), EKF animation. python3 C3/C3_part2_ekf_and_tracking.py ekf sim track occ assoc assocnum pred graph spring smooth robust sparse gtsam o2 o3 o8 o9 |  |
| `C3_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C3_part2_exercise_without_webots.py` | The exercise in plain Python, without Webots |  |
| `C3_part2_factor_graphs.json` | Results |  |
| `C3_part2_factor_graphs.py` | Simulation or calculation. Factor graphs (C3.9). python3 C3/C3_part2_factor_graphs.py spring smooth sparse robust gtsam o9 |  |
| `C3_part2_figures.py` | Figures and animations of the main slides | `C3_part2_numbers.json` |
| `C3_part2_figures_deeper.py` | Figures of the slides “Go deeper” | `C3_part2_numbers.json` |
| `C3_part2_noise_and_kalman_filter.json` | Results |  |
| `C3_part2_noise_and_kalman_filter.py` | Simulation or calculation. Deck 2, topics C3.2 and C3.3 (one dimension). python3 C3/C3_part2_noise_and_kalman_filter.py name ...   numbers go to C3_part2_noise_and_kalman_filter.json |  |
| `C3_part2_numbers.json` | Results |  |
| `C3_part2_numbers.py` | Calculates every number of the slides and of the chapter. python3 C3/C3_part2_numbers.py name ... |  |
| `C3_part2_numbers_2.py` | More parts of the same program, loaded by it |  |
| `C3_part2_one_thing_figures.py` | Pictures and animations of C3.10. Parts: opener steps slide lost views time peak | `C3_part2_one_thing_films.py` |
| `C3_part2_one_thing_films.py` | Simulated films of a trolley: it turns, goes behind boxes, meets a double | `C3_shared_textured_room.py` |
| `C3_part2_one_thing_numbers.json` | Results of all trackers in the 90 films |  |
| `C3_part2_one_thing_trackers.py` | Seven trackers for one thing: `choose` (settings), `run`, `time`, `table`. `into=FILE` for a fresh run. VitTrack needs the file `C3/net/object_tracking_vittrack_2023sep.onnx` | `C3_part2_one_thing_films.py` |
| `C3_part2_particle_filter.json` | Results |  |
| `C3_part2_particle_filter.py` | Simulation or calculation. Particle filter in a floor plan (C3.4). python3 C3/C3_part2_particle_filter.py sim gif many kid stills wheel code o4 hero |  |
| `C3_part2_webots_pictures.py` | Records the exercise in Webots and makes the animation of the exercise |  |
| `C3_part2_webots_recording_to_gif.py` | Animation of the exercise in the first edition. Not used any more |  |
| `C3_part2_webots_results.txt` | Results of the exercise in Webots with all settings, and of 200 runs without Webots |  |
| `C3_shared_check_code_on_slides.py` | Runs the two check programs of part 1 and part 2 |  |
| `C3_shared_make_webots_worlds.py` | Writes the world of the Webots exercise |  |
| `C3_shared_panel_pictures.py` | Pictures of the control panels of both exercises for deck and chapter: runs a hidden Webots and a hidden browser |  |
| `C3_shared_textured_room.py` | Simulation or calculation. The furnished room of A3 with textured walls and floor, so that features and networks have something to see. Saves its pictures: never render twice. |  |
| `C3_shared_webots_experiments.sh` | Runs an exercise in a hidden Webots with settings of your choice |  |
