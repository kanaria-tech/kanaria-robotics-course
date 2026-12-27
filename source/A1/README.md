# Lecture A1: code for all figures and animations

- **A1**: `A1_What_a_Robot_Is.pptx` (104 slides, 23 of them Go deeper) is built by `A1/A1_deck.js`
- Exercise: `webots_exercises/A1_first_loop`

File names: older files have a slide number in their name (`A1_slide14_topic1_name.gif`), which belongs to an earlier version of the deck. New files have none (`A1_topic2_name.gif`, `A1_G8_name.png`), because slides move.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 |  | `A1_title_picture.jpg` | `A1_title_picture.py` | all |
| 2 | Opening | `A1_slide02_opening_tb3.png` | `A1_turtlebot_model.py` | note: still picture of this model; the command that saved it was not kept |
| 4 | Opening | `A1_opening_two_layers.png` | `A1_two_layers_picture.py` | all (made from the rendered deck) |
| 6 | Opening | `A1_slide54_simulation_webots_run.gif` | `A1_webots_recording_to_gif.py` | `gif` |
| 10 | A1.1 What counts as a robot | `A1_slide04_topic1_opener.gif` | `A1_opener_animation_and_dark_gripper.py` | all |
| 11, 13 | A1.1 What counts as a robot | `A1_slide05_topic1_vac.png` | `A1_robot_vacuum_model.py` | note: still picture of this model; the command that saved it was not kept |
| 15 | A1.1 What counts as a robot | `A1_slide09_topic1_brait.gif` | `A1_animations_2d.py` | `brait` |
| 16 | A1.1 What counts as a robot | `A1_topic1_teach_and_repeat.gif` | `A1_new_figures_3d.py` | `repeat` |
| 18 | A1.1 What counts as a robot | `A1_topic1_sojourner_photo.jpg` | `A1_market_pictures.py` | `photo` (a photograph by NASA/JPL, see below) |
| 20 | A1.1 What counts as a robot | `A1_slide14_topic1_t_arm.gif` | `A1_animations_3d.py` | all |
| 20 | A1.1 What counts as a robot | `A1_slide14_topic1_t_wheel.gif` | `A1_animations_3d.py` | `t_wheel` |
| 20 | A1.1 What counts as a robot | `A1_slide14_topic1_t_quad.gif` | `A1_animations_3d.py` | all |
| 20 | A1.1 What counts as a robot | `A1_slide14_topic1_t_hum.gif` | `A1_animations_3d.py` | all |
| 20 | A1.1 What counts as a robot | `A1_slide14_topic1_t_drone.gif` | `A1_animations_3d.py` | all |
| 20 | A1.1 What counts as a robot | `A1_slide14_topic1_t_mm.gif` | `A1_animations_3d.py` | all |
| 20 | A1.1 What counts as a robot | `A1_slide14_topic1_t_hand.gif` | `A1_animations_3d.py` | all |
| 26, 29 | A1.2 What is inside one | `A1_slide18_topic2_tb3_x.png` | `A1_turtlebot_model.py` | note: still picture of this model, taken apart; the command that saved it was not kept |
| 27 | A1.2 What is inside one | `A1_topic2_loop.gif` | `A1_new_figures_2d.py` | `loop` |
| 28 | A1.2 What is inside one | `A1_topic2_tb3_explode.gif` | `A1_new_figures_3d.py` | `tb3x` |
| 32 | A1.2 What is inside one | `A1_topic2_scanner.gif` | `A1_animations_2d.py` | `lidar` |
| 33 | A1.2 What is inside one | `A1_topic2_wheels.gif` | `A1_new_figures_2d.py` | `wheels` |
| 34 | A1.2 What is inside one | `A1_topic2_rule.gif` | `A1_new_figures_2d.py` | `rule` |
| 36 | A1.2 What is inside one | `A1_slide27_topic2_openclosed.gif` | `A1_animations_2d.py` | `openclosed` |
| 37 | A1.2 What is inside one | `A1_topic2_blind_spot.gif` | `A1_new_figures_2d.py` | `spot` |
| 39 | A1.3 Why it is hard | `A1_slide29_topic3_grip_dark.png` | `A1_opener_animation_and_dark_gripper.py` | all |
| 42 | A1.3 Why it is hard | `A1_topic3_spread.gif` | `A1_new_figures_2d.py` | `spread` |
| 43 | A1.3 Why it is hard | `A1_topic3_one_degree.png` | `A1_new_figures_2d.py` | `degree` |
| 44 | A1.3 Why it is hard | `A1_topic3_delay.gif` | `A1_new_figures_2d.py` | `delay` |
| 45 | A1.3 Why it is hard | `A1_topic3_driven_blind.png` | `A1_new_figures_2d.py` | `blind` |
| 46 | A1.3 Why it is hard | `A1_slide35_topic3_grip_low.gif` | `A1_gripper_with_and_without_feedback.py` | all |
| 46 | A1.3 Why it is hard | `A1_slide35_topic3_grip_high.gif` | `A1_gripper_with_and_without_feedback.py` | all |
| 47 | A1.3 Why it is hard | `A1_topic3_thousand_picks.png` | `A1_new_figures_2d.py` | `thousand` |
| 51, 54 | A1.4 Who uses robots | `A1_topic4_factory.jpg` | `A1_market_pictures.py` | `factory` |
| 54 | A1.4 Who uses robots | `A1_topic4_warehouse.jpg` | `A1_market_pictures.py` | `warehouse` |
| 54 | A1.4 Who uses robots | `A1_slide43_topic4_medical_c.jpg` | `A1_surgical_robot_model.py` | note: picture of this model on a light background, cut; the command that cut it was not kept |
| 55 | A1.4 Who uses robots | `A1_topic4_farm.jpg` | `A1_market_pictures.py` | `farm` |
| 55 | A1.4 Who uses robots | `A1_topic4_home.jpg` | `A1_market_pictures.py` | `home` |
| 55 | A1.4 Who uses robots | `A1_topic4_rescue.jpg` | `A1_market_pictures.py` | `rescue` |
| 57, 61 | A1.5 Read a robot | `A1_slide46_topic5_vac_x.png` | `A1_robot_vacuum_model.py` | note: still picture of this model, taken apart; the command that saved it was not kept |
| 59 | A1.5 Read a robot | `A1_topic5_vac_explode.gif` | `A1_new_figures_3d.py` | `vacx` |
| 65 | Exercise | `A1_exercise_panel_run.png` | `A1_panel_pictures.py` | all |
| 66 | Exercise | `A1_exercise_panel_predict.png` | `A1_panel_pictures.py` | all |
| 90 | Go deeper | `A1_G4_window.png` | `A1_new_figures_2d.py` | `window` |
| 91 to 103 | Go deeper | `equations/A1_eq_*.png` | `A1_equations.py` | all |
| 98 | Go deeper | `A1_G8_friction.png` | `A1_new_figures_2d.py` | `friction` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 A1/A1_new_figures_2d.py wheels rule
```

## Where the measured numbers come from

- Table "What we measured" (slide 68) and the exercise: `python3 tools/test_panels.py A1_first_loop --all`. Single runs: `python3 tools/run_exercise.py A1_first_loop --set STOP_AT=0.15`
- The judge (`tools.py` of the exercise) names what the robot touched: a box or the wall. “Stuck” means: at least five seconds within 5 cm and 20 degrees. It looks after every step, also after the last one, and checks the promise at 120 seconds
- Table of the two windows (A1.G4, slide 90): `python3 A1/A1_window_test.py`. The scanner has no ray exactly ahead. Distance number i lies at 179.5 - i degrees, positive to the left (measured with a scanner without noise: the room that we compute with this angle fits within 0.1 mm)
- All calculated numbers: `python3 A1/A1_numbers.py`

## The photograph

`A1_topic1_sojourner_photo.jpg` is a part of the photograph PIA01551, "Newly Deployed Sojourner Rover", made larger. All other pictures of this lecture are our own drawings, renders and simulations.

- Credit line of the page: NASA/JPL. The page has no other copyright note
- Page: https://science.nasa.gov/photojournal/newly-deployed-sojourner-rover/ (seen 27 December 2026)
- Rules of NASA: https://www.nasa.gov/nasa-brand-center/images-and-media/. "You may use this material for educational or informational purposes, including photo collections, textbooks, public exhibits, computer graphical simulations and Internet Web pages." NASA must be named as the source, and the use must not look like a recommendation by NASA
- Entry in the sources: `nasa_pia01551`

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `A1_deck.js` | Builds the PowerPoint file |  |
| `A1_numbers.py` | Prints the numbers that the lecture and the chapter calculate, with the formulas |  |
| `A1_equations.py` | Equations of the Go deeper slides |  |
| `A1_new_figures_2d.py` | Pictures and animations of December 2026, seen from above or drawn |  |
| `A1_new_figures_3d.py` | Animations of December 2026 with 3D models | `A1_turtlebot_split_into_parts.py`, `A1_robot_vacuum_model.py` |
| `A1_animations_2d.py` | Pictures and animations. The parts `loop`, `cloud` and `delay` make older versions that the deck no longer uses |  |
| `A1_animations_3d.py` | Pictures and animations. The parts `tb3x` and `vacx` make older versions that the deck no longer uses | `A1_turtlebot_split_into_parts.py` |
| `A1_book_figures.py` | Figures of the book chapter: frames of the animations and four charts | the animations of this lecture |
| `A1_two_layers_picture.py` | Picture of slide 4: one main slide and its Go deeper slide | `tools/render.sh` of this deck |
| `A1_panel_pictures.py` | Clean pictures of the control panel of the exercise. The picture of a run uses other numbers than the six experiments, so that no result is given away. It also makes `A1_exercise_panel_results.png`, the table after the experiments 1 to 4 (3 has two runs), only to check the page | a recorded run of the exercise |
| `A1_window_test.py` | Go deeper A1.G4: runs hidden copies of the exercise with two shapes of the window |  |
| `A1_gripper_with_and_without_feedback.py` | Simulation of the two grips |  |
| `A1_opener_animation_and_dark_gripper.py` | Animations of the topic openers |  |
| `A1_market_pictures.py` | Robots at work: five own 3D scenes (factory, warehouse, farm, home, rescue), and the photo of Sojourner | `A1_robot_vacuum_model.py`; for the photo the internet, once |
| `A1_robot_vacuum_model.py` | Robot vacuum, modelled from simple shapes (own design), taken apart |  |
| `A1_surgical_robot_model.py` | Sketch of a surgical set-up (own design) |  |
| `A1_title_picture.py` | Title picture |  |
| `A1_turtlebot_model.py` | Pictures of TurtleBot3 | `A1_turtlebot_split_into_parts.py` |
| `A1_turtlebot_split_into_parts.py` | Splits the model of TurtleBot3 into its parts |  |
| `A1_webots_recording_to_gif.py` | Recording of the exercise to an animation (slide 6), with one more camera in the room. Needs Webots | `tools/run_exercise.py` |
| `A1_exercise_textures.py` | The two pictures of the exercise: floor tiles and the side of a wooden box |  |
