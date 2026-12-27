# C4 facts (checked 25 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

- Nav2 in ROS 2 Lyrical (post 25 Aug 2026): faster inflation layer, symmetric inflation, vector object server, MPPI additions, adaptive goal checker, new docs. https://discourse.openrobotics.org/t/nav2-lyrical-release-key-features/57666
- Nav2 concepts: action servers planner, controller, smoother, behavior, route; BT navigator on top; costmap = 2D grid, cells unknown / free / occupied / inflated; TF map -> odom -> base_link (REP 105); map->odom from AMCL or SLAM Toolbox, odom->base_link from odometry; robot_radius or footprint; costmap filters (keep-out, speed limits, preferred lanes). `nav2_docs`
- Commands (run on 25 Dec 2026, Nav2 1.5.2: navigation_launch.py and localization_launch.py alone leave the servers unconfigured, bringup_launch.py activates them): ros2 launch nav2_bringup bringup_launch.py map:=museum.yaml ; ros2 launch slam_toolbox online_async_launch.py ; ros2 run nav2_map_server map_saver_cli -f ~/map. `nav2_docs`
- cuVSLAM (NVIDIA, arXiv 2506.04359 v3, July 2025): 1 to 32 cameras, optional IMU/depth. KITTI stereo avgRTE: ORB-SLAM3 0.31 %, cuVSLAM odom 0.33, with SLAM 0.27; APE RMSE 2.98 / 3.00 / 1.98 m. EuRoC stereo APE 0.068 / 0.13 / 0.054 m. TUM RGB-D 0.067 / 0.11 / 0.065. Track time Jetson AGX Orin: stereo 1.8 ms, stereo-inertial 3.8 ms, mono 2.7 ms (recorded 768x480). https://arxiv.org/html/2506.04359v3
- KISS-ICP: MIT, pip install kiss-icp, kiss_icp_pipeline, ROS 2 package; ROS 1 dropped. https://github.com/PRBonn/kiss-icp ; paper: 0.50 % on KITTI 00-10, 0.61 % on 11-21, seven parameters (same everywhere), constant velocity + deskew, voxel subsampling, adaptive threshold, robust point-to-point ICP, ~38 Hz, LiDAR only. https://arxiv.org/pdf/2209.15397 ; KISS-SLAM (Guadagnino et al., IROS 2025) https://arxiv.org/pdf/2503.12660
- FAST-LIO2: up to 100 Hz, rotation up to 1000 deg/s, no feature extraction, ikd-Tree, 19 sequences, Intel and ARM. https://arxiv.org/abs/2107.06829
- Isaac ROS nvblox: docs read again 26 Dec 2026, Isaac ROS 5.2 (18 Dec 2026), same table of times; Apache-2.0, designed for ROS 2 Lyrical, input depth + colour + pose, output mesh and 2D costmap for Nav2, static / people / dynamic modes. Replica, 5 cm voxels: TSDF 0.4 ms Thor, 0.8 ms AGX Orin, 2.1 ms Orin Nano; ESDF 1.0 / 1.7 / 6.2 ms; mesh 1.4 / 2.3 / 13 ms. https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_nvblox/index.html
- 3D Gaussian splatting: about 236 bytes per Gaussian; MonoGS 0.58 cm ATE (average of 8 rooms of Replica, synthetic, with depth, own paper), 3.96 cm on TUM without depth (average of 3); SplaTAM 0.36 cm (Replica, own paper). 254 MB map and 14 GB while running for SplaTAM were measured by Pangaliman et al. 2026. https://arxiv.org/html/2604.16482v1
- VLFM: occupancy map + frontiers + BLIP-2 value map; success Gibson 84.0 %, HM3D 52.5 %, MP3D 36.4 %; real robot Spot. https://arxiv.org/pdf/2312.03275
- evo: evo_ape, evo_rpe, evo_traj; TUM/KITTI/EuRoC/ROS 2 bags; GPL-3; Python 3.11+. https://github.com/MichaelGrupp/evo
- Nav2 inflation layer defaults: inflation_radius 0.55 m, cost_scaling_factor 10.0. `nav2_inflation`
- Learned SLAM, TUM RGB-D average ATE (paper VGGT-SLAM 2.0, Jan 2026, table I): with known camera data DROID-SLAM 0.038 m, MASt3R-SLAM 0.030; without: DROID-SLAM 0.158, MASt3R-SLAM 0.060, VGGT-SLAM 0.053, VGGT-SLAM 2.0 0.041 m. 8.4 pictures/s on RTX 3090, about 3.5 on Jetson Thor. Text search in the map (CLIP-like vector per keyframe, SAM 3), 0.36 s per question. https://arxiv.org/html/2601.19887v1
- NavFoM (arXiv 2509.12129, Sept 2025): 8.02 M navigation samples from wheeled robots, robot dogs, drones, cars; VLN-CE success R2R 56.2 % (one camera), 61.7 % (four), RxR 57.4 / 64.4 %; earlier NaVILA 54.0 / 49.3 %, Uni-NaVid 47.0 / 48.7 %; object search HM3D-OVON 45.2 %; Qwen2-7B language model, a path of eight points in at most 0.5 s on an RTX 4090 server. https://arxiv.org/html/2509.12129v1

## Part 1, checked again after the second audit (27 December 2026)
Nav2 = source code, github.com/ros-navigation/navigation2, branch lyrical (the version that the lecture names).
- Three decisions about grey: exercise window 0.3 points, exercise file 0.6 points, Nav2 reads only the darkness of a pixel (nav2_map_server, map_io.cpp: occupied_thresh 0.65, free_thresh 0.196). The map saver of Nav2 decides with per cent, 25 and 65 by default.
- RViz: rviz_launch.py has its own use_sim_time, default false.
- goToPose (nav2_simple_commander, robot_navigator.py): waits for the action server, sends the goal, waits for the answer, returns None if the goal was refused.
- Usual behaviour tree (navigate_to_pose_w_replanning_and_recovery.xml): RateController 1 Hz, CheckIfNewPathNeeded, 6 retries.
- AMCL (amcl_node.cpp): update if |dx| > 0.25 m or |dy| > 0.25 m in odom or |dtheta| > 0.2 rad, or on request (request_nomotion_update).
- Costmap (nav2_costmap_2d, costmap_2d_ros.cpp): footprint_padding 0.01 m, also for robot_radius (polygon with 16 corners). robot_radius 0.22 gives an inscribed radius of 0.226 m (own calculation).
- OctoMap: limits of a leaf 0.1192 and 0.971, that is about -2 and +3.5 log-odds; hit 0.7, miss 0.4.
- KLD-sampling (Fox): limit from the chi-square distribution, then the approximation of Wilson and Hilferty; needs k > 1.
- Lu: the doctoral thesis of 1995 already has the network of scans; the article is from 1997. So the lecture does not say "first".

## Part 2, checked again for the rework (26 and 27 December 2026)
- Size with one camera and an inertial sensor: the information about the size vanishes if and only if the acceleration vanishes (Hailu et al. 2026, https://arxiv.org/abs/2603.26740); with constant acceleration in the frame of the robot the size is not observable (Wu et al. 2017). Gravity alone does not give the size. Own test with 1,000 drives each: C4_part2_numbers.py
- cuVSLAM table 2 is the RMSE after the best fit WITH correction of the size, measured by its authors. TUM RGB-D: 10 recordings, ORB-SLAM3 6.7 cm, cuVSLAM 6.5 cm. EuRoC stereo-inertial: 6.6 and 13 cm. "3.5 pictures per second on Jetson Thor" belongs to VGGT-SLAM 2.0, not to cuVSLAM
- ORB-SLAM3 (2021), own authors: EuRoC stereo-inertial 3.5 cm (middle of 10 runs, average of 11 recordings, no correction of the size); error of the size at the start 5 % after 2 s, 1 % after 15 s
- VGGT-SLAM 2.0 table I: 9 recordings of TUM RGB-D; ORB-SLAM3 with one camera lost its way in 5 of them. Paper: RSS 2026
- VLFM: 1,000 / 2,000 / 2,195 runs on Gibson / HM3D / MP3D, in the simulator Habitat; SPL on Gibson 0.52
- Licences read in the repositories in December 2026: ORB-SLAM3 GPL-3.0, cuVSLAM NVIDIA Community License (use only on systems with GPUs or CPUs of NVIDIA, section 2), KISS-ICP MIT, FAST-LIO GPL-2.0, nvblox Apache-2.0, original Gaussian splatting research only, evo GPL-3.0; KITTI and Hilti-Oxford CC BY-NC-SA 3.0, TUM RGB-D CC BY 4.0, Replica research and teaching only. The page of EuRoC gave no text to our program
- The memory of the distance cubes was counted: 822,000 cubes within 20 cm of a surface (6.6 MB), not 144,000 (1.2 MB) as in the first version
- All references of the deck are in lib/references.d/C4_2.json and the shared reference files
- KISS-ICP: 0.50 % on the drives 00 to 10 and 0.61 % on 11 to 21 are averages over pieces of 100 to 800 m; CT-ICP has 0.59 % on 11 to 21; 38 scans per second come from another test of the same paper
- cuVSLAM table 2, KITTI: 3.00 m without and 1.98 m with recognised places, the same program. EuRoC V203 counts only in the row with inertial sensor
- Robots followed simple directions in English before 2021 (for example Kollar et al. 2010); new since 2021 are large pretrained models for pictures and words
- NeRF gives colour and density (Mildenhall et al. 2020)
- Corrected after the audit (27 December 2026): bundle adjustment with an error of 1 pixel and new points in every run (0.5 pixels, 7 cm, 12 cm); shortest way in the 400 homes without the coarse search (SPL 0.28 and 0.26); recognition with the true places of the second round (the limit was corrected only in the second audit, see below)

## Part 2, corrected after the second audit (27 December 2026)
All numbers: C4_part2_numbers.py, stored in C4_part2_measured.json. Licence files read again on 27 December 2026, no change: ORB-SLAM3, cuVSLAM, KISS-ICP, FAST-LIO, nvblox, gsplat, original Gaussian splatting, evo, SuperPoint, LightGlue, MASt3R-SLAM. The licences of the recordings were not read again.
- Size from an inertial sensor: the push has to CHANGE. A change of speed is not the rule: a curve of 4 m radius at constant 2 m/s gives a new push of 1 m/s2, and a constant push changes the speed all the time without giving the size (3 of 100 right)
- The two-view formula gives the depth (straight ahead), not the distance. A step forwards also gives depth, except for the point exactly ahead: 120 and 150 pixels after 1 m give 5 m
- Bundle adjustment: the root mean square of the gaps was at most 0.88 pixels in 1,000 runs. The largest single gap was 3.1 pixels, and 786 runs have a gap above 1 pixel. Four cameras are disturbed, the first two are exact. 37 to 60 directions, 90 of 100 runs 41 to 54
- Limit for recognised places: 0.80 (before: 0.79). It is the 95th percentile of the best partner more than 2 m away, all ten dictionaries together, with the true places of the second round. Right and accepted: 97, 76, 42, 30, 7 and 0 of 100. At 60 cm to the side another 11 of 100 take a place 1 to 2 m away. Without the right place in the memory: 5.0, 3.9, 4.4, 1.6, 0.0 and 0.1 of 100 are accepted
- Corridor with pillars, ICP from point to point: 4.0 cm in the middle, more than 20.9 cm in 5 of 100, at most 29.6 cm
- The picture of the smooth corridor now shows the distance to the two true walls: 1.1 cm along the corridor, wherever the scan is pushed
- C4.G17: all three rows start at the value of the wheels. With the first guess "I did not move" the error along the corridor is 30.2 cm instead of 2.6 cm
- C4.G19: the 104 and 4,000 pictures belong to one cube, 5 cm behind the closed door. 10 cm behind it: 71 and 2,000. 15 cm: 55 and 1,334
- The drive of part 1 stops 0.50 m before its start. 2.95 m and 1.26 m are the errors at the last place; the distances to the start are 2.60 and 1.74 m
- The 400 homes: 162 shorter and 187 longer by more than half a metre, 42 within half a metre, 9 without a result. Counted without this tolerance: 168, 193, 30 equal
- evo cuts the path at the first pose after 1 m (evo/core/filters.py, filter_pairs_by_path). In the exercise: 16 pieces of 1.08 to 1.20 m in experiment 1, 10 pieces of 1.44 to 1.92 m in experiment 5
- The exercise, experiment 5: 96 cm between two scans on the fast pieces, 62, 48 and 70 cm in and around the slow piece
- A flat laser can be used to find people: DR-SPAAM (Jia et al. 2020, https://arxiv.org/abs/2004.14079)
- CLIP brings its arrows to length 1 before it calculates the shares (Radford et al. 2021, figure 3)
