# C2 facts (checked 25 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

- Isaac Lab: 3.0.0 was released on 20 Oct 2026 (an announcement in the forum followed on 29 Oct), 3.1.0 on 19 Dec 2026. Newton physics, switchable physics, rendering and visualisation; runs without Isaac Sim, and the way through Isaac Sim is marked as deprecated in 3.1. https://github.com/isaac-sim/IsaacLab/releases (checked 26 Dec 2026)
- Isaac Sim 6.3: Newton 1.9 inside, ROS 2 Lyrical + Jazzy, Humble removed, Ubuntu 22.04 support ended. https://docs.isaacsim.omniverse.nvidia.com/6.3.0/overview/release_notes.html
- Isaac Sim 6.3 minimum: Ubuntu 24.04/26.04 or Windows 11, 32 GB RAM, GeForce RTX 4080, 16 GB VRAM; no GPUs without RT cores. https://docs.isaacsim.omniverse.nvidia.com/6.3.0/installation/requirements.html
- Gazebo: Jetty (Sep 2025, LTS until May 2031), Harmonic LTS until May 2029, Fortress until May 2027; Ionic EOL Dec 2026; next "M" planned Mar 2027. Gazebo Classic 11 end of life (Jan 2025). https://gazebosim.org/docs/all/releases , https://discourse.openrobotics.org/t/gazebo-classic-11-has-reached-end-of-life/48458
- MuJoCo 4.2.0, 16 Dec 2026. 4.0.0 (6 Nov 2026): speculative contacts against tunnelling. macOS only Apple Silicon since 4.2.0. MJX and MuJoCo Warp for GPUs. https://mujoco.readthedocs.io/en/latest/changelog.html
- Webots: Apache 2.0, Linux/Windows/macOS, open source since December 2018. https://github.com/cyberbotics/webots  (version used here: R2027a)
- Tobin et al. 2017: detector trained only on simulated pictures with random textures, 1.5 cm error in reality, used for grasping. https://arxiv.org/abs/1703.06907
- Hwangbo et al. 2019 (Science Robotics): ANYmal policy trained in simulation, transferred to the robot, learned model of the actuators. https://arxiv.org/abs/1901.08652
- PX4 HITL: normal firmware on real flight controller, simulator on a computer over USB/UART; SITL: everything on the computer. Supported by the community. https://docs.px4.io/main/en/simulation/hitl
- ISO 23247 (2021): digital twin framework for manufacturing. https://standards.iteh.ai/catalog/standards/iso/7df6fef2-6487-43da-9a48-eaba332a9ffc/iso-23247-1-2021
- Kritzinger et al. 2018: digital model / shadow / twin by the direction of the automatic data flow.
- Newton 1.9.0, 10 Dec 2026, project of the Linux Foundation since 29 Sept 2025. https://github.com/newton-physics/newton (checked 26 Dec 2026)
- Webots R2027a, 3 Dec 2026. Standard values: basicTimeStep 32 ms, ERP 0.2, motor 10 rad/s and 10 Nm, density 1000. https://cyberbotics.com/doc/reference/worldinfo , /motor , /physics (checked 26 Dec 2026)
- PyBullet: package 3.2.7 on PyPI, 30 January 2025 (the last release on GitHub is 3.25, April 2022). CARLA 1.0, 17 Nov 2026. MuJoCo 4.2.0, 16 Dec 2026; Isaac Sim 6.3.0, 18 Dec 2026 (checked 26 Dec 2026)
- Part 1: every other number and its source is in the notes of the slides and in lib/references.d/C2_1.json. Own measurements: C2_part1_numbers.py and C2_part1_deeper_numbers.py.
- Gazebo: "development began in the fall of 2002 at the University of Southern California", by Andrew Howard and his student Nate Koenig; in 2009 John Hsu (Willow Garage) integrated ROS and the PR2 robot into it. https://classic.gazebosim.org/ (checked 27 Dec 2026). So it did not start together with ROS 2.
- Gazebo and ROS 2: for each ROS 2 distribution one version of Gazebo is "fully integrated, tested, and supported"; for new users Lyrical with Jetty, before that Jazzy with Harmonic. https://gazebosim.org/docs/latest/ros_installation/ (checked 27 Dec 2026)
- USD: .usda is text, .usdc is binary, .usd can be either. https://openusd.org/release/usdfaq.html (checked 27 Dec 2026)
- MuJoCo can calculate deformable objects since version 3.0. https://mujoco.readthedocs.io/en/stable/modeling.html (checked 27 Dec 2026)
- Webots: more than one physics thread "can result in non replicable simulations"; randomSeed -1 means a seed from the clock, the standard value is 0. https://github.com/cyberbotics/webots/blob/master/docs/reference/worldinfo.md (checked 27 Dec 2026)
- Webots, noise of a distance sensor: the third column of the lookup table is the standard deviation as a part of the value, Gaussian. https://github.com/cyberbotics/webots/blob/master/docs/reference/distancesensor.md (checked 27 Dec 2026)
- Part 1, measured again on 27 Dec 2026 (second audit): ball with 2 ms: jumps 0.82, 0.90, 1.21, 1.53, 1.23, 1.13 m; tower flies apart after 0.920 s (4 ms) and 0.064 s (8 ms); rollers 1.486 and 1.694 s; test program with the cart 3.056 s for 1 m, counted from the first command; way of the pushed cylinder at 22.5 degrees 0.840 m (MuJoCo, pyramid) and 0.597 m (Webots).
From general knowledge (stable history): Webots started 1996 at EPFL; MuJoCo paper Todorov 2012, open source 2022; Isaac Gym paper 2021; Newton announced 2025 by NVIDIA, Google DeepMind and Disney Research.
Added for part 2 (checked 26 Dec 2026):
- Every number of part 2 and its source is in the notes of the slides and in lib/references.d/C2_2.json. Own measurements: C2_part2_main_numbers.json, C2_part2_deeper_numbers.json, C2_part2_chart_data.json, C2_part2_cup_finder_results.json, C2_part2_exercise_results.json, C2_part2_times.json.
- G. Box, "All models are wrong but some are useful": Robustness in the strategy of scientific model building, 1979, page 202.
- OpenAI, Solving Rubik's Cube with a robot hand (2019, arXiv 1910.07113): trained only in simulation, ranges grow during the training, tested with ten tries of one fixed sequence of 43 steps (26 face turns and 17 flips of the whole cube): 6 tries reached at least half of it (22 steps), 2 reached the end (table 6 of the paper). The order of the turns came from an ordinary solver.
- Swift (Kaufmann et al., Nature 2023): 15 of 25 races won (5 of 9, 4 of 7, 6 of 9) against three human champions; corrected with about 50 s of real flight. https://doi.org/10.1038/s41586-023-06419-4
- Hwangbo et al. (Science Robotics 2019): less than 4 minutes of recordings, 400 values per second, more than a million examples; 1.5 m/s, before 1.2 m/s.
- Papadopoulos et al. (ICCV 2017): 7.0 s per box with extreme clicking, 34.5 s with the usual method and its check.
- Tobin et al. (IROS 2017): average error about 1.5 cm on real photos; table II for the study with single kinds of variety.
- Apollo 13: simulators in Houston and at the Kennedy Space Center, NASA SP-4214, Appendix 8. https://www.nasa.gov/wp-content/uploads/static/history/SP-4214/app8.html
- ISO 23247 (December 2026): parts 1 to 4 from 2021, parts 5 and 6 from 2026. None of the six documents was read. Parts 3 to 6: only title and a short summary, through web searches (26 and 27 Dec 2026); the pages of ISO and of the ANSI shop did not open for a program. So the text says no more than the titles do.
- ROS 2, which programs find each other: ROS_AUTOMATIC_DISCOVERY_RANGE is SUBNET by default (the local network), LOCALHOST, OFF or SYSTEM_DEFAULT; it does not work with rmw_zenoh. The same domain number alone is not enough for two robots to move: the search, the names and the settings must fit, too. https://docs.ros.org/en/lyrical/Developer-Tools/Launch/Improved-Dynamic-Discovery.html (read in the public source, branch lyrical, checked 27 Dec 2026)
- Fisher's exact test keeps the total number of successes fixed; the two-sided p is the sum over all divisions that are at most as likely as the observed one. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html (checked 27 Dec 2026)
- Part 2, calculated again on 27 Dec 2026 (second audit), in C2_part2_deeper_numbers.json: careful pair 103.5/38.4 stable with 70 ms, slightly unstable with 80 ms (largest root 0.988 and 1.001); best of the 1,000 pairs 1.351 s; winner of one practice world elsewhere: 29.6% crashes, 1.26 s for the carts that arrive; false alarms in a year with a slow swing of 0.05 N m: CUSUM (h = 4) 71.5%, 3-sigma limit 18.7%.
- Part 2, push of the exercise without an active stop (same model): 1.351 m and 1.61 m/s after 1.00 s, 1.65 m after 1.20 s, 2.639 m at standstill.
- FMI 3.0.2 from 27 November 2024. https://fmi-standard.org
- PX4 guide v1.18: hardware in the loop is supported by the community and "may or may not work with current versions of PX4". https://docs.px4.io/v1.18/en/simulation/hitl
- Not used, because no source was found: 10 s per box, share of digital models, shadows and twins in the literature, numbers of companies about less downtime.
