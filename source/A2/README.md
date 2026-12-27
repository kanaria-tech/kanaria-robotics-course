# Lecture A2: code for all figures and animations

- **A2, part 1**: `A2_1_Where_Is_the_Hand.pptx` (109 slides) is built by `A2/A2_part1_deck.js`
- **A2, part 2**: `A2_2_Making_It_Move.pptx` (104 slides) is built by `A2/A2_part2_deck.js`
- Exercises: `webots_exercises/A2_1_drawing_arm`, `webots_exercises/A2_2_lifting_arm`

File names: `A2_part2_topic5_windup.gif` is used in lecture A2, part 2, topic A2.5, and `A2_part1_G4_name.png` in the Go deeper item A2.G4. New files have no slide number, because slides move. Older files still carry the number of the slide in the first edition (`A2_part2_slide14_topic10_swing.gif`); the table below has the present numbers.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |   | `A2_part1_title_picture.jpg` | `A2_part1_title_picture_and_opener_animations.py` | `hero` |
| part 1, 2, 27 | Opening, A2.2 Forward kinematics | `A2_part1_slide02_opening_chain.png` | `A2_part1_pictures_3d.py` | `chain` |
| part 1, 5 | A2.1 Frames and transforms | `A2_part1_slide05_topic1_opener.gif` | `A2_part1_title_picture_and_opener_animations.py` | `t1` |
| part 1, 6 | A2.1 Frames and transforms | `A2_part1_topic1_two_observers.gif` | `A2_part1_animations_3d.py` | `frames3d` |
| part 1, 7, 9 | A2.1 Frames and transforms | `A2_part1_slide07_topic1_body.png` | `A2_part1_pictures_3d.py` | `body` |
| part 1, 8 | A2.1 Frames and transforms | `A2_part1_topic1_right_hand.png` | `A2_part1_pictures_3d.py` | `hand` |
| part 1, 9 | A2.1 Frames and transforms | `A2_part1_slide07_topic1_cam.png` | `A2_part1_pictures_3d.py` | `body` |
| part 1, 10 | A2.1 Frames and transforms | `A2_part1_topic1_vector.gif` | `A2_part1_animations_2d.py` | `vector` |
| part 1, 11 | A2.1 Frames and transforms | `A2_part1_topic1_sincos.gif` | `A2_part1_animations_2d.py` | `sincos` |
| part 1, 12, 13 | A2.1 Frames and transforms | `A2_part1_topic1_turning_car.gif` | `A2_part1_animations_2d.py` | `car` |
| part 1, 14 | A2.1 Frames and transforms | `A2_part1_topic1_columns.png` | `A2_part1_animations_2d.py` | `car` |
| part 1, 15 | A2.1 Frames and transforms | `A2_part1_topic1_camera_walk.png` | `A2_part1_title_picture_and_opener_animations.py` | `top` |
| part 1, 18 | A2.1 Frames and transforms | `A1_slide02_opening_tb3.png` | `A1_turtlebot_model.py` | note: still picture of this model; the command that saved it was not kept |
| part 1, 22 | A2.2 Forward kinematics | `A2_part1_slide26_topic2_opener.gif` | `A2_part1_title_picture_and_opener_animations.py` | `t3` |
| part 1, 23 | A2.2 Forward kinematics | `A2_part1_topic2_two_links.gif` | `A2_part1_animations_2d.py` | `fk` |
| part 1, 24 | A2.2 Forward kinematics | `A2_part1_topic2_worked_example.png` | `A2_part1_animations_2d.py` | `worked` |
| part 1, 25 | A2.2 Forward kinematics | `A2_part1_topic2_workspace.gif` | `A2_part1_animations_2d.py` | `work` |
| part 1, 26 | A2.2 Forward kinematics | `A2_part1_topic2_turn_and_walk.gif` | `A2_part1_animations_2d.py` | `turnwalk` |
| part 1, 30 | A2.3 Inverse kinematics | `A2_part1_slide32_topic3_opener.gif` | `A2_part1_title_picture_and_opener_animations.py` | `t4` |
| part 1, 31 | A2.3 Inverse kinematics | `A2_part1_topic3_two_answers.gif` | `A2_part1_animations_2d.py` | `elbow` |
| part 1, 32 | A2.3 Inverse kinematics | `A2_part1_topic3_flip.gif` | `A2_part1_animations_2d.py` | `flip` |
| part 1, 33, 92 | A2.3 Inverse kinematics | `A2_part1_topic3_triangle.png` | `A2_part1_picture_two_link_triangle.py` | all |
| part 1, 34 | A2.3 Inverse kinematics | `A2_part1_topic3_elbow_angle.png` | `A2_part1_picture_two_link_angles.py` | all |
| part 1, 35 | A2.3 Inverse kinematics | `A2_part1_slide35_topic3_ur8.png` | `A2_part1_pictures_3d.py` | `ur8` |
| part 1, 36 | A2.3 Inverse kinematics | `A2_part1_topic3_steps.gif` | `A2_part1_animations_2d.py` | `numik` |
| part 1, 37, 96 | A2.3 Inverse kinematics | `A2_part1_slide37_topic3_null.gif` | `A2_part1_animations_3d.py` | `null` |
| part 1, 38 | A2.3 Inverse kinematics | `A2_part1_topic3_near_shoulder.gif` | `A2_part1_animations_2d.py` | `singular` |
| part 1, 39 | A2.3 Inverse kinematics | `A2_part1_slide45_topic8_sing_elbow.png` | `A2_part1_pictures_3d.py` | `sing` |
| part 1, 39 | A2.3 Inverse kinematics | `A2_part1_slide45_topic8_sing_good.png` | `A2_part1_pictures_3d.py` | `sing` |
| part 1, 39 | A2.3 Inverse kinematics | `A2_part1_slide45_topic8_sing_shoulder.png` | `A2_part1_pictures_3d.py` | `sing` |
| part 1, 39 | A2.3 Inverse kinematics | `A2_part1_slide45_topic8_sing_wrist.png` | `A2_part1_pictures_3d.py` | `sing` |
| part 1, 41 | A2.7 Euler angles and quaternions | `A2_part1_slide19_topic7_opener.gif` | `A2_part1_title_picture_and_opener_animations.py` | `t2` |
| part 1, 42 | A2.7 Euler angles and quaternions | `A2_part1_topic7_order.gif` | `A2_part1_animations_3d.py` | `order` |
| part 1, 43 | A2.7 Euler angles and quaternions | `A2_part1_slide20_topic7_rpy.gif` | `A2_part1_animations_3d.py` | `rpy` |
| part 1, 44 | A2.7 Euler angles and quaternions | `A2_part1_slide21_topic7_conv_xyz.png` | `A2_part1_pictures_3d.py` | `conv` |
| part 1, 44 | A2.7 Euler angles and quaternions | `A2_part1_slide21_topic7_conv_zyx.png` | `A2_part1_pictures_3d.py` | `conv` |
| part 1, 45 | A2.7 Euler angles and quaternions | `A2_part1_slide22_topic7_gimbal.gif` | `A2_part1_animations_3d.py` | `gimbal` |
| part 1, 46 | A2.7 Euler angles and quaternions | `A2_part1_topic7_gimbal_locked.gif` | `A2_part1_animations_3d.py` | `gimbal` |
| part 1, 47, 83 | A2.7 Euler angles and quaternions | `A2_part1_slide23_topic7_axis.png` | `A2_part1_pictures_3d.py` | `axis` |
| part 1, 48 | A2.7 Euler angles and quaternions | `A2_part1_topic7_order_wxyz.png` | `A2_part1_pictures_3d.py` | `qorder` |
| part 1, 48 | A2.7 Euler angles and quaternions | `A2_part1_topic7_order_xyzw.png` | `A2_part1_pictures_3d.py` | `qorder` |
| part 1, 49, 100 | A2.7 Euler angles and quaternions | `A2_part1_topic7_halfway.gif` | `A2_part1_animations_3d.py` | `slerp` |
| part 1, 51 | A2.8 The Jacobian | `A2_part1_slide40_topic8_opener.gif` | `A2_part1_title_picture_and_opener_animations.py` | `t5` |
| part 1, 52 | A2.8 The Jacobian | `A2_part1_slide41_topic8_jac.gif` | `A2_part1_animations_2d.py` | `jac` |
| part 1, 53 | A2.8 The Jacobian | `A2_part1_topic8_two_arrows.png` | `A2_part1_animations_2d.py` | `arrows` |
| part 1, 54 | A2.8 The Jacobian | `A2_part1_topic8_mix.png` | `A2_part1_animations_2d.py` | `mix` |
| part 1, 55, 107 | A2.8 The Jacobian | `A2_part1_slide44_topic8_ellipse.gif` | `A2_part1_animations_2d.py` | `ellipse` |
| part 1, 56, 57 | A2.8 The Jacobian | `A2_part1_slide47_topic8_torque.gif` | `A2_part1_animations_2d.py` | `torque` |
| part 1, 58, 108 | A2.8 The Jacobian | `A2_part1_topic8_speed_and_force.png` | `A2_part1_animations_2d.py` | `duality` |
| part 1, 60 | Exercise and wrap-up | `A2_part1_slide50_simulation_draw.gif` | `A2_shared_webots_recordings_to_gif.py` | `draw` |
| part 1, 61 | Exercise and wrap-up | `A2_part1_exercise_panel_first.png` | `A2_part1_panel_picture.py` | all |
| part 1, 63 | Exercise and wrap-up | `A2_part1_experiment_elbow.png` | `A2_part1_pictures_experiments.py` | all |
| part 1, 63 | Exercise and wrap-up | `A2_part1_experiment_far.png` | `A2_part1_pictures_experiments.py` | all |
| part 1, 63 | Exercise and wrap-up | `A2_part1_experiment_fast.png` | `A2_part1_pictures_experiments.py` | all |
| part 1, 63 | Exercise and wrap-up | `A2_part1_experiment_long.png` | `A2_part1_pictures_experiments.py` | all |
| part 1, 90 | Go deeper A2.G4 | `A2_part1_G4_joint_axes.png` | `A2_part1_pictures_3d.py` | `screw` |
| part 1, 102 | Go deeper A2.G8 | `A2_part1_G8_six_numbers.png` | `A2_part1_animations_2d.py` | `sixd` |
| part 1, 104 | Go deeper A2.G9 | `A2_part1_G9_axis_and_lever.png` | `A2_part1_pictures_3d.py` | `lever` |
| part 2, 1 |    | `A2_part2_title_picture.jpg` | `A2_part2_animations_3d.py` | `hero2` |
| part 2, 3 | Opening | `A2_part2_opening_arm_of_today.png` | `A2_part2_animations_arm.py` | `today` |
| part 2, 6 | A2.4 Dynamics, the intuition | `A2_part2_slide04_topic4_opener.gif` | `A2_part2_animations_2d.py` | `d1` |
| part 2, 7 | A2.4 Dynamics, the intuition | `A2_part2_slide05_topic4_g_up.png` | `A2_part2_animations_3d.py` | `grav` |
| part 2, 7 | A2.4 Dynamics, the intuition | `A2_part2_slide05_topic4_g_work.png` | `A2_part2_animations_3d.py` | `grav` |
| part 2, 7 | A2.4 Dynamics, the intuition | `A2_part2_slide05_topic4_g_out.png` | `A2_part2_animations_3d.py` | `grav` |
| part 2, 8 | A2.4 Dynamics, the intuition | `A2_part2_topic4_lever.gif` | `A2_part2_animations_arm.py` | `lever` |
| part 2, 9 | A2.4 Dynamics, the intuition | `A2_part2_slide06_topic4_inertia.gif` | `A2_part2_animations_2d.py` | `inertia` |
| part 2, 11 | A2.4 Dynamics, the intuition | `A2_part2_slide07_topic4_couple.gif` | `A2_part2_animations_2d.py` | `couple` |
| part 2, 12 | A2.4 Dynamics, the intuition | `A2_part2_topic4_stickslip.gif` | `A2_part2_animations_arm.py` | `stick` |
| part 2, 16 | A2.4 Dynamics, the intuition | `A2_part2_topic4_three_steps.png` | `A2_part2_animations_arm.py` | `steps` |
| part 2, 17 | A2.4 Dynamics, the intuition | `A2_part2_slide11_topic4_euler.gif` | `A2_part2_animations_2d.py` | `euler` |
| part 2, 18 | A2.4 Dynamics, the intuition | `A2_part2_slide12_topic4_comp.gif` | `A2_part2_animations_3d.py` | `comp` |
| part 2, 19 | A2.10 Trajectories | `A2_part2_slide13_topic10_opener.gif` | `A2_part2_animations_3d.py` | `d2` |
| part 2, 20 | A2.10 Trajectories | `A2_part2_topic10_path_trajectory.gif` | `A2_part2_animations_arm.py` | `path` |
| part 2, 20 | A2.10 Trajectories | `A2_part2_topic10_three_profiles.png` | `A2_part2_animations_arm.py` | `profiles` |
| part 2, 21 | A2.10 Trajectories | `A2_part2_slide14_topic10_swing.gif` | `A2_part2_animations_2d.py` | `swing` |
| part 2, 25 | A2.10 Trajectories | `A2_part2_slide17_topic10_jc.gif` | `A2_part2_animations_2d.py` | `jc` |
| part 2, 28 | A2.5 Feedback and PID | `A2_part2_slide19_topic5_opener.gif` | `A2_part2_animations_3d.py` | `d3` |
| part 2, 29 | A2.5 Feedback and PID | `A2_part2_topic5_open_loop.gif` | `A2_part2_animations_arm.py` | `loops` |
| part 2, 30 | A2.5 Feedback and PID | `A2_part2_topic5_closed_loop.gif` | `A2_part2_animations_arm.py` | `loops` |
| part 2, 31, 32 | A2.5 Feedback and PID | `A2_part2_topic5_p_bars.gif` | `A2_part2_animations_arm.py` | `pbars` |
| part 2, 33 | A2.5 Feedback and PID | `A2_part2_slide21_topic5_p.gif` | `A2_part2_animations_2d.py` | `p` |
| part 2, 34 | A2.5 Feedback and PID | `A2_part2_topic5_d_bars.gif` | `A2_part2_animations_arm.py` | `dbars` |
| part 2, 37 | A2.5 Feedback and PID | `A2_part2_topic5_i_bars.gif` | `A2_part2_animations_arm.py` | `ibars` |
| part 2, 40 | A2.5 Feedback and PID | `A2_part2_topic5_compare.gif` | `A2_part2_animations_arm.py` | `compare` |
| part 2, 41 | A2.5 Feedback and PID | `A2_part2_topic5_windup.gif` | `A2_part2_animations_arm.py` | `windup` |
| part 2, 42 | A2.5 Feedback and PID | `A2_part2_slide26_topic5_vocab.png` | `A2_part2_animations_3d.py` | `vocab` |
| part 2, 47 | A2.6 Feedforward and cascades | `A2_part2_slide32_topic6_opener.gif` | `A2_part2_animations_3d.py` | `d4` |
| part 2, 48, 49 | A2.6 Feedforward and cascades | `A2_part2_slide33_topic6_track.gif` | `A2_part2_animations_2d.py` | `track` |
| part 2, 54 | A2.6 Feedforward and cascades | `A2_part2_slide37_topic6_drone.png` | `A2_part2_animations_3d.py` | `drone` |
| part 2, 56 | A2.9 State space, LQR, MPC | `A2_part2_slide38_topic9_opener.gif` | `A2_part2_animations_2d.py` | `d5` |
| part 2, 57 | A2.9 State space, LQR, MPC | `A2_part2_topic9_four_numbers.png` | `A2_part2_animations_arm.py` | `four` |
| part 2, 58 | A2.9 State space, LQR, MPC | `A2_part2_slide41_topic9_lqr.gif` | `A2_part2_animations_2d.py` | `lqr` |
| part 2, 59 | A2.9 State space, LQR, MPC | `A2_part2_slide43_topic9_mpc.gif` | `A2_part2_animations_2d.py` | `mpc` |
| part 2, 62 | Exercise and wrap-up | `A2_part2_exercise_first_second.gif` | `A2_part2_animations_2d.py` | `first` |
| only as a source of `A2_part2_exercise_first_second.gif` | Exercise and wrap-up | `A2_part2_slide47_simulation_lift.gif` | `A2_shared_webots_recordings_to_gif.py` | `lift` |
| part 2, 63 | Exercise and wrap-up | `A2_part2_exercise_panel_first.png` | `A2_part2_panel_picture.py` | all |
| part 2, 85 | Go deeper A2.G12 | `A2_part2_G12_two_passes.png` | `A2_part2_animations_arm.py` | `passes` |
| part 2, 101 | Go deeper A2.G17 | `A2_part2_G17_circle.png` | `A2_part2_animations_arm.py` | `circle` |
| not used in A2 any more | for A6, see `work/handover_A6.md` | `A2_part2_slide39_topic9_phase.gif` | `A2_part2_animations_2d.py` | `phase` |
| not used in A2 any more | for A6, see `work/handover_A6.md` | `A2_part2_slide42_topic9_region.png` | `A2_part2_animations_3d.py` | `region` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 A2/A2_part1_title_picture_and_opener_animations.py hero
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `A2_part1_animations_2d.py` | Pictures and animations |  |
| `A2_part1_animations_3d.py` | Pictures and animations |  |
| `A2_part1_code_forward_kinematics_ur5e.py` | Program that is shown on a slide |  |
| `A2_part1_code_frames.py` | Program that is shown on a slide |  |
| `A2_part1_deck.js` | Builds the PowerPoint file |  |
| `A2_part1_drawing_traces.json` | Recordings of the drawing exercise: plan and joint sensors in every time step | `A2_part1_webots_experiments.py` |
| `A2_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `A2_part1_numbers.py` | Calculates numbers for charts and text |  |
| `A2_part1_panel_picture.py` | Pictures of the control panel of the drawing exercise, for the slide and for the book |  |
| `A2_part1_picture_two_link_angles.py` | Picture of the angles in the two-link triangle |  |
| `A2_part1_picture_two_link_triangle.py` | Simulation or calculation |  |
| `A2_part1_pictures_3d.py` | Pictures and animations |  |
| `A2_part1_pictures_experiments.py` | Pictures of the experiments, drawn from the recordings | `A2_part1_webots_experiments.py` |
| `A2_part1_title_picture_and_opener_animations.py` | Title picture, animations of the topic openers |  |
| `A2_part1_webots_experiments.py` | Runs the Webots exercise with other settings |  |
| `A2_part2_animations_2d.py` | Pictures and animations |  |
| `A2_part2_animations_3d.py` | Pictures and animations |  |
| `A2_part2_animations_arm.py` | Pictures and animations of the arm of today: P, I and D, open and closed loop, windup, lever, friction, circle |  |
| `A2_part2_arm.py` | The arm of today (one joint, 1.2 kg) and its controllers. All other files of part 2 use it |  |
| `A2_part2_book_figures.py` | Figures of the book chapter: frames of the animations and charts, saved in `book/fig/A2_2/` | `A2_part2_chart_data.py`, the animations |
| `A2_part2_chart_data.json` | Calculates numbers for charts and text |  |
| `A2_part2_chart_data.py` | Calculates numbers for charts and text |  |
| `A2_part2_code_pendulum.py` | Program that is shown on a slide (A2.G13) |  |
| `A2_part2_code_pid_class.py` | Program that is shown on a slide (A2.G16) |  |
| `A2_part2_deck.js` | Builds the PowerPoint file |  |
| `A2_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `A2_part2_numbers.py` | Calculates and prints every number on the slides and in the chapter |  |
| `A2_part2_simulations.py` | Two-link arm, cart and pole, crane, sampled planner: functions that the animations use |  |
| `A2_part2_panel_picture.py` | Pictures of the control panel of the lifting exercise, for the slide and for the book |  |
| `A2_part2_webots_experiments.py` | Runs the Webots exercise with other settings |  |
| `A2_shared_webots_recordings_to_gif.py` | Webots recording to animation. Webots recordings of the two exercises to animations. Written again on 26 December 2026, the first commands were not saved: lift is the same as on the slide, draw is a close copy. |  |
