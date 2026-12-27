# Lecture C1: code for all figures and animations

- **C1, part 1**: `C1_1_How_Do_Robot_Programs_Talk.pptx` (110 slides) is built by `C1/C1_part1_deck.js`
- **C1, part 2**: `C1_2_Why_Does_It_Fail_in_the_Building.pptx` (115 slides) is built by `C1/C1_part2_deck.js`
- Exercises: `webots_exercises/C1_1_mail_robot`, `webots_exercises/C1_2_bad_radio`

File names: `C1_part1_topic2_name.gif` belongs to lecture C1, part 1, topic C1.2; `C1_part1_G4_name.png` to the Go deeper item C1.G4. Older files have a slide number in the name (`C1_part1_slide14_topic2_name.gif`). This is the number of the first version; the table has the present one.

The pictures of the book chapter of part 1 are made by `C1_part1_book_figures.py` (frames of the animations and one chart, in `book/fig/C1_1/`), those of part 2 by `C1_part2_book_figures.py` (`book/fig/C1_2/`).

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |   | `C1_part1_title_picture.jpg` | `C1_part1_title_picture_and_opener_animations.py` | `hero` |
| part 1, 3 | Opening | `C1_part1_opening_jobs.png` | `C1_part1_pictures.py` | `jobs` |
| part 1, 4 | Opening | `C1_part1_slide03_opening_mono.gif` | `C1_part1_animations_topics_services_actions.py` | `mono` |
| part 1, 6 | C1.1 Nodes, topics, services, actions | `C1_part1_slide06_topic1_opener.gif` | `C1_part1_title_picture_and_opener_animations.py` | `o1` |
| part 1, 7 | C1.1 Nodes, topics, services, actions | `C1_part1_topic1_three_ways.gif` | `C1_part1_animations_new.py` | `ways` |
| part 1, 8 | C1.1 Nodes, topics, services, actions | `C1_part1_slide08_topic1_topic.gif` | `C1_part1_animations_topics_services_actions.py` | `topic` |
| part 1, 9 | C1.1 Nodes, topics, services, actions | `C1_part1_topic1_misspelled.png` | `C1_part1_pictures.py` | `misspelled` |
| part 1, 17 | C1.1 Nodes, topics, services, actions | `C1_part1_slide13_topic1_srv.gif` | `C1_part1_animations_topics_services_actions.py` | `srv` |
| part 1, 19 | C1.1 Nodes, topics, services, actions | `C1_part1_slide14_topic1_act.gif` | `C1_part1_animations_topics_services_actions.py` | `act` |
| part 1, 20 | C1.1 Nodes, topics, services, actions | `C1_part1_topic1_cancel.gif` | `C1_part1_animations_new.py` | `cancel` |
| part 1, 29 | C1.1 Nodes, topics, services, actions | `C1_part1_topic1_worker.png` | `C1_part1_pictures.py` | `worker` |
| part 1, 30 | C1.1 Nodes, topics, services, actions | `C1_part1_topic1_worker_measured.gif` | `C1_part1_animations_new.py` | `measured` |
| part 1, 32 | C1.1 Nodes, topics, services, actions | `C1_part1_topic1_watchdog.gif` | `C1_part1_animations_new.py` | `watchdog` |
| part 1, 36 | C1.1 Nodes, topics, services, actions | `C1_part1_topic1_open_network.png` | `C1_part1_pictures.py` | `network` |
| part 1, 37 | C1.2 Frames, robot description, RViz | `C1_part1_slide22_topic2_opener.gif` | `C1_part1_title_picture_and_opener_animations.py` | `o2` |
| part 1, 38 | C1.2 Frames, robot description, RViz | `C1_part1_topic2_three_answers.gif` | `C1_part1_animations_new.py` | `answers` |
| part 1, 41 | C1.2 Frames, robot description, RViz | `C1_part1_slide25_topic2_odom.gif` | `C1_part1_animations_tf_rviz_bags_qos.py` | `odom` |
| part 1, 43 | C1.2 Frames, robot description, RViz | `C1_part1_topic2_late_pose.gif` | `C1_part1_animations_new.py` | `late` |
| part 1, 44 | C1.2 Frames, robot description, RViz | `C1_part1_topic2_late_angle.png` | `C1_part1_pictures.py` | `late` |
| part 1, 45 | C1.2 Frames, robot description, RViz | `C1_part1_topic2_moment.png` | `C1_part1_pictures.py` | `moment` |
| part 1, 46 | C1.2 Frames, robot description, RViz | `C1_part1_slide28_topic2_urdf.png` | `C1_shared_pictures_and_recordings.py` | `urdf` |
| part 1, 48 | C1.2 Frames, robot description, RViz | `C1_part1_slide29_topic2_rviz.gif` | `C1_part1_animations_tf_rviz_bags_qos.py` | `rviz` |
| part 1, 50 | C1.2 Frames, robot description, RViz | `C1_part1_topic2_spin_test.png` | `C1_part1_pictures.py` | `spin` |
| part 1, 51 | C1.3 Recording, quality of service, debugging | `C1_part1_slide31_topic3_opener.gif` | `C1_part1_title_picture_and_opener_animations.py` | `o3` |
| part 1, 52 | C1.3 Recording, quality of service, debugging | `C1_part1_slide32_topic3_bag.gif` | `C1_part1_animations_tf_rviz_bags_qos.py` | `bag` |
| part 1, 56 | C1.3 Recording, quality of service, debugging | `C1_part1_topic3_replay.gif` | `C1_part1_animations_new.py` | `replay` |
| part 1, 58 | C1.3 Recording, quality of service, debugging | `C1_part1_slide35_topic3_qos.gif` | `C1_part1_animations_tf_rviz_bags_qos.py` | `qos` |
| part 1, 60 | C1.3 Recording, quality of service, debugging | `C1_part1_topic3_queue.png` | `C1_part1_pictures.py` | `queue` |
| part 1, 67 | Simulation, summary, questions | `C1_part1_slide41_simulation_ex1.gif` | `C1_shared_pictures_and_recordings.py` | `ex1` |
| part 1, 68 | Simulation, summary, questions | `C1_part1_exercise_panel.png` | `C1_panel_pictures.py` | `1` |
| part 1, 71 | Simulation, summary, questions | `C1_part1_slide43_simulation_map_ok.png` | `C1_shared_pictures_and_recordings.py` | `maps` |
| part 1, 71 | Simulation, summary, questions | `C1_part1_slide43_simulation_map_bad.png` | `C1_shared_pictures_and_recordings.py` | `maps` |
| part 1, 86 | Go deeper C1.G1 | `C1_part1_G1_stages.png` | `C1_part1_pictures.py` | `stages` |
| part 1, 87 | Go deeper C1.G2 | `C1_part1_G2_bytes.png` | `C1_part1_pictures.py` | `bytes` |
| part 1, 90 | Go deeper C1.G3 | `C1_part1_G3_parts.png` | `C1_part1_pictures.py` | `parts` |
| part 1, 91 | Go deeper C1.G3 | `C1_part1_G3_states.png` | `C1_part1_pictures.py` | `states` |
| part 1, 93 | Go deeper C1.G4 | `C1_part1_G4_round.png` | `C1_part1_pictures.py` | `round` |
| part 1, 94 | Go deeper C1.G4 | `C1_part1_G4_gaps.png` | `C1_part1_pictures.py` | `gaps` |
| part 1, 100 | Go deeper C1.G6 | `C1_part1_G6_waiting.png` | `C1_part1_pictures.py` | `waiting` |
| part 1, 101 | Go deeper C1.G6 | `C1_part1_G6_chord.png` | `C1_part1_pictures.py` | `chord` |
| part 1, 104 | Go deeper C1.G7 | `C1_part1_G7_mcap.png` | `C1_part1_pictures.py` | `mcap` |
| part 1, 109 | Go deeper C1.G8 | `C1_part1_G8_age.png` | `C1_part1_pictures.py` | `age` |
| part 2, 1 |   | `C1_part2_title_picture.jpg` | `C1_part2_title_picture_and_opener_animations.py` | `hero` |
| part 2, 2 | Opening | `C1_part2_opening_desk_building.png` | `C1_part2_pictures.py` | `desk` |
| part 2, 4 | Opening | `C1_part2_opening_wifi.png` | `C1_part2_pictures.py` | `wifi` |
| part 2, 8 | C1.4 The last step to the motor | `C1_part2_slide04_topic4_opener.gif` | `C1_part2_title_picture_and_opener_animations.py` | `p4` |
| part 2, 9 | C1.4 The last step to the motor | `C1_part2_slide05_topic4_swap.gif` | `C1_part2_animations_2d.py` | `swap` |
| part 2, 10 | C1.4 The last step to the motor | `C1_part2_topic4_round.gif` | `C1_part2_animations_new.py` | `round` |
| part 2, 17 | C1.4 The last step to the motor | `C1_part2_topic4_mux.gif` | `C1_part2_animations_new.py` | `mux` |
| part 2, 18 | C1.4 The last step to the motor | `C1_part2_topic4_silence.png` | `C1_part2_pictures.py` | `silence` |
| part 2, 20 | C1.4 The last step to the motor | `C1_part2_topic4_late.png` | `C1_part2_pictures.py` | `late` |
| part 2, 21 | C1.5 Hello, who is there? | `C1_part2_slide12_topic5_opener.gif` | `C1_part2_title_picture_and_opener_animations.py` | `p5` |
| part 2, 23 | C1.5 Hello, who is there? | `C1_part2_topic5_discovery.gif` | `C1_part2_animations_new.py` | `discovery` |
| part 2, 24 | C1.5 Hello, who is there? | `C1_part2_topic5_datagrams.png` | `C1_part2_pictures.py` | `datagrams` |
| part 2, 25 | C1.5 Hello, who is there? | `C1_part2_topic5_call_to_all.gif` | `C1_part2_animations_new.py` | `call` |
| part 2, 29 | C1.5 Hello, who is there? | `C1_part2_slide17_topic5_frag.gif` | `C1_part2_animations_2d.py` | `frag` |
| part 2, 31 | C1.5 Hello, who is there? | `C1_part2_topic5_whole_pictures.png` | `C1_part2_pictures.py` | `whole` |
| part 2, 33 | C1.5 Hello, who is there? | `C1_part2_topic5_age.png` | `C1_part2_pictures.py` | `age5` |
| part 2, 34 | C1.5 Hello, who is there? | `C1_part2_topic5_repeat.png` | `C1_part2_pictures.py` | `repeat` |
| part 2, 36 | C1.5 Hello, who is there? | `C1_part2_topic5_clocks.png` | `C1_part2_pictures.py` | `clocks` |
| part 2, 38 | C1.6 The small computer at the motor | `C1_part2_slide21_topic6_opener.gif` | `C1_part2_title_picture_and_opener_animations.py` | `p6` |
| part 2, 40 | C1.6 The small computer at the motor | `C1_part2_slide22_topic6_agent.gif` | `C1_part2_animations_2d.py` | `agent` |
| part 2, 41 | C1.6 The small computer at the motor | `C1_part2_slide26_topic6_watch.gif` | `C1_part2_animations_2d.py` | `watch` |
| part 2, 43 | C1.6 The small computer at the motor | `C1_part2_topic6_memory.png` | `C1_part2_pictures.py` | `memory` |
| part 2, 45 | C1.7 Test before it drives | `C1_part2_slide28_topic7_opener.gif` | `C1_part2_title_picture_and_opener_animations.py` | `p7` |
| part 2, 46 | C1.7 Test before it drives | `C1_part2_slide29_topic7_cont.gif` | `C1_part2_animations_2d.py` | `cont` |
| part 2, 53 | C1.7 Test before it drives | `C1_part2_topic7_server.gif` | `C1_part2_animations_new.py` | `server` |
| part 2, 54 | C1.7 Test before it drives | `C1_part2_topic7_replay.png` | `C1_part2_pictures.py` | `replay7` |
| part 2, 55 | C1.8 When ROS does not fit | `C1_part2_slide36_topic8_opener.gif` | `C1_part2_title_picture_and_opener_animations.py` | `p8` |
| part 2, 57 | C1.8 When ROS does not fit | `C1_part2_topic8_cost.png` | `C1_part2_pictures.py` | `cost` |
| part 2, 59 | C1.8 When ROS does not fit | `C1_part2_topic8_proof.png` | `C1_part2_pictures.py` | `proof` |
| part 2, 64 | Simulation, summary, questions | `C1_part2_slide43_simulation_ex2.gif` | `C1_shared_pictures_and_recordings.py` | `ex2` |
| part 2, 65 | Simulation, summary, questions | `C1_part2_exercise_panel.png` | `C1_panel_pictures.py` | `2` |
| part 2, 70 | Simulation, summary, questions | `C1_part2_simulation_many_runs.png` | `C1_part2_pictures.py` | `runs` |
| part 2, 84 | Go deeper C1.G9 | `C1_part2_G9_priority.png` | `C1_part2_pictures.py` | `priority` |
| part 2, 88 | Go deeper C1.G10 | `C1_part2_G10_life.png` | `C1_part2_pictures.py` | `life` |
| part 2, 91 | Go deeper C1.G11 | `C1_part2_G11_repair.png` | `C1_part2_pictures.py` | `repair11` |
| part 2, 95 | Go deeper C1.G12 | `C1_part2_G12_routers.png` | `C1_part2_pictures.py` | `routers` |
| part 2, 98 | Go deeper C1.G13 | `C1_part2_G13_buffer.png` | `C1_part2_pictures.py` | `buffer` |
| part 2, 99 | Go deeper C1.G13 | `C1_part2_G13_bursts.png` | `C1_part2_pictures.py` | `bursts` |
| part 2, 101 | Go deeper C1.G14 | `C1_part2_G14_four_times.png` | `C1_part2_pictures.py` | `times` |
| part 2, 103 | Go deeper C1.G15 | `C1_part2_G15_parts.png` | `C1_part2_pictures.py` | `chip` |
| part 2, 106 | Go deeper C1.G16 | `C1_part2_G16_frame.png` | `C1_part2_pictures.py` | `frame` |
| part 2, 113 | Go deeper C1.G18 | `C1_part2_G18_packet.png` | `C1_part2_pictures.py` | `packet` |
| part 2, 114 | Go deeper C1.G18 | `C1_part2_G18_frames.png` | `C1_part2_pictures.py` | `frames` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 C1/C1_part1_title_picture_and_opener_animations.py hero
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `C1_facts_and_sources.md` | Facts with their sources |  |
| `C1_part1_animations_new.py` | Animations of the second version |  |
| `C1_part1_animations_tf_rviz_bags_qos.py` | Pictures and animations |  |
| `C1_part1_animations_topics_services_actions.py` | Pictures and animations |  |
| `C1_part1_book_figures.py` | Pictures of the book chapter | the animations and pictures |
| `C1_part1_deck.js` | Builds the PowerPoint file |  |
| `C1_part1_deck_helpers.js` | Helpers for the deck script of part 1 (command and code slides) |  |
| `C1_part1_deck_slides_a.js` | Slides of the deck, loaded by the deck script |  |
| `C1_part1_deck_slides_b.js` | Slides of the deck, loaded by the deck script |  |
| `C1_part1_deck_slides_c_deep.js` | Slides of the deck, Go deeper C1.G1 to C1.G8 |  |
| `C1_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C1_part1_numbers.py` | Calculates and checks every number of part 1 | `C1_part1_measurements.json` |
| `C1_part1_measurements.json` | Results of the measurements with ROS 2 Lyrical | `C1_ros2_programs/part1_measure.py`, `part1_replay_check.py`, `part1_after_audit.py` |
| `C1_part1_pictures.py` | Pictures of the second version | `C1_part1_measurements.json` |
| `C1_part1_title_picture_and_opener_animations.py` | Title picture, animations of the topic openers |  |
| `C1_part1_webots_batch.py` | Runs the Webots exercises with other settings, hidden, with `tools/run_exercise.py` |  |
| `C1_shared_webots_recording.py` | Records both exercises in a hidden Webots: frames for the GIFs, the two maps of part 1 | `C1_shared_pictures_and_recordings.py` |
| `C1_panel_pictures.py` | Photographs the control panels of both exercises | slides, book |
| `C1_part2_animations_2d.py` | Animations of the first version that are still in use |  |
| `C1_part2_animations_new.py` | Animations of the second version |  |
| `C1_part2_bad_radio_many_runs.py` | The exercise `C1_2_bad_radio` without Webots, 200 times for each setting; writes `C1_part2_bad_radio_many_runs.json` | the exercise |
| `C1_part2_bad_radio_against_webots.py` | The same runs in Webots and in the calculation, 5 settings with 11 numbers for LUCK | `C1_part2_bad_radio_against_webots.json` |
| `C1_part2_book_figures.py` | Pictures of the book chapter | the animations and pictures |
| `C1_part2_deck.js` | Builds the PowerPoint file |  |
| `C1_part2_deck_helpers.js` | Helpers for the deck script of part 2 |  |
| `C1_part2_deck_slides_a.js`, `_a2.js`, `_b.js`, `_b2.js` | Slides of the deck: opening and C1.4; C1.5; C1.6 and C1.7; C1.8, exercise, summary |  |
| `C1_part2_deck_slides_c_deep.js` | Slides of the deck, Go deeper C1.G9 to C1.G18 |  |
| `C1_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `C1_part2_measurements.json` | Results of the measurements with ROS 2 Lyrical | `C1_ros2_programs/part2_measure.py`, `part2_measure_control.py`, `part2_measure_driver.py`, `part2_loop_timing.cpp` |
| `C1_part2_measurements_wifi.json` | 1,500 answers of a Wi-Fi router, measured with `ping` |  |
| `C1_part2_numbers.py` | Calculates and checks every number of part 2; writes `C1_part2_numbers.json` | the three result files |
| `C1_part2_pictures.py` | Pictures of the second version | the result files and `C1_part2_numbers.json` |
| `C1_part2_title_picture_and_opener_animations.py` | Title picture, animations of the topic openers |  |
| `C1_shared_deck_helpers.js` | Helpers for the deck script |  |
| `C1_shared_drawing_helpers.py` | Simulation or calculation |  |
| `C1_shared_make_webots_worlds.py` | Writes the world of the Webots exercise |  |
| `C1_shared_pictures_and_recordings.py` | Pictures and animations |  |
| `C1_shared_ros2_control_log.json` | Results |  |
| `C1_shared_webots_results.txt` | Runs the Webots exercise with other settings |  |
| `C1_ros2_programs/` | ROS 2 programs and the scripts that ran them | |
| `C1_ros2_programs/environment.sh` | Loads ROS 2 Lyrical and makes the log folder; the `run_*.sh` scripts load it. The programs look for others only on this computer. This is no lock: work on a computer that is in no network with a robot |  |
| `C1_ros2_programs/robot.py`, `post.launch.py`, `post.urdf`, `post.rviz` | The small robot of part 1. The same files as in the exercise, folder `ros2_version`: change both |  |
| `C1_ros2_programs/part1_*.py` | The programs of the Go deeper part and the measurements of part 1 |  |
| `C1_ros2_programs/part2_two_wheels/` | A driver for ros2_control with a pretended motor board (C1.G10); build it with colcon |  |
| `C1_ros2_programs/part2_chip_node/` | The program of the chip in C with rclc (C1.6, C1.G15), for a laptop with ROS 2 |  |
| `C1_ros2_programs/part2_serial_frame.py` | The serial protocol and its test (C1.G16) |  |
| `C1_ros2_programs/part2_launch_test.py` | A test that starts the real safety node (C1.G17) | `part1_G1_safety_stop.py` |
| `webots_pictures/` | Webots pictures that a script reads | |

**Not run yet with ROS 2 after the last change.** On 27 December 2026 five files in `C1_ros2_programs/` were corrected on a computer without ROS 2: `robot.py`, `post.launch.py`, `environment.sh`, `run_08_bag.sh` and `part1_replay_check.py`. Their parts were tested without ROS, but nobody has started them with ROS 2 since then. The recordings, pictures and measurements of part 1 were made before, with the earlier versions.
