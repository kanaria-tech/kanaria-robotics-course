# Lecture D3: code for all figures and animations

- **D3, part 1**: `D3_1_From_Words_to_Actions.pptx` (116 slides) is built by `D3/D3_part1_deck.js`
- **D3, part 2**: `D3_2_What_They_Cannot_Do_Yet.pptx` (117 slides) is built by `D3/D3_part2_deck.js`
- Exercises: `webots_exercises/D3_1_birthday_cake`, `webots_exercises/D3_2_honest_test`

File names: `D3_part1_topic2_name.gif` belongs to lecture D3, part 1, topic D3.2; `D3_part1_G4_name.png` to the Go deeper item D3.G4. Older files have a slide number in the name (`D3_part1_slide14_topic2_name.gif`). This number is no longer right. Use the table.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |   | `D3_part1_title_picture.jpg` | `D3_part1_title_picture_and_animations_3d.py` | `hero` |
| part 1, 5 | Opening | `D3_part1_slide04_opening_say.gif` | `D3_part1_title_picture_and_animations_3d.py` | `say` |
| part 1, 7 | D3.1 How can a chatbot move an arm? | `D3_part1_slide05_topic1_opener.gif` | `D3_shared_opener_animations.py` | `o1` |
| part 1, 8 | D3.1 How can a chatbot move an arm? | `D3_part1_slide06_topic1_next.gif` | `D3_part1_animations_2d.py` | `next` |
| part 1, 10 | D3.1 How can a chatbot move an arm? | `D3_part1_topic1_tokens.png` | `D3_part1_figures_2d.py` | `tokens` |
| part 1, 11 | D3.1 How can a chatbot move an arm? | `D3_part1_slide07_topic1_patch.gif` | `D3_part1_animations_2d.py` | `patch` |
| part 1, 13 | D3.1 How can a chatbot move an arm? | `D3_part1_slide08_topic1_attn.gif` | `D3_part1_animations_2d.py` | `attn` |
| part 1, 14 | D3.1 How can a chatbot move an arm? | `D3_part1_slide09_topic1_kitchen.png` | `D3_part1_title_picture_and_animations_3d.py` | `kitchen` |
| part 1, 15 | D3.1 How can a chatbot move an arm? | `D3_part1_topic1_point.png` | `D3_part1_figures_2d.py` | `point` |
| part 1, 18 | D3.1 How can a chatbot move an arm? | `D3_part1_topic1_loop.gif` | `D3_part1_figures_2d.py` | `loop` |
| part 1, 23 | D3.2 How do you write down a movement? | `D3_part1_slide13_topic2_opener.gif` | `D3_shared_opener_animations.py` | `o2` |
| part 1, 26 | D3.2 How do you write down a movement? | `D3_part1_topic2_drift.png` | `D3_part1_figures_2d.py` | `drift` |
| part 1, 27 | D3.2 How do you write down a movement? | `D3_part1_topic2_ruler.png` | `D3_part1_figures_2d.py` | `ruler` |
| part 1, 28 | D3.2 How do you write down a movement? | `D3_part1_slide15_topic2_bins.gif` | `D3_part1_animations_2d.py` | `bins` |
| part 1, 30 | D3.2 How do you write down a movement? | `D3_part1_slide17_topic2_slow.gif` | `D3_part1_animations_2d.py` | `slow` |
| part 1, 31 | D3.2 How do you write down a movement? | `D3_part1_slide18_topic2_dct.gif` | `D3_part1_animations_2d.py` | `dct` |
| part 1, 33 | D3.2 How do you write down a movement? | `D3_part1_slide19_topic2_mean.png` | `D3_part1_animations_2d.py` | `flow` |
| part 1, 34 | D3.2 How do you write down a movement? | `D3_part1_slide20_topic2_flow.gif` | `D3_part1_animations_2d.py` | `flow` |
| part 1, 35 | D3.2 How do you write down a movement? | `D3_part1_topic2_arrow.gif` | `D3_part1_figures_2d.py` | `arrow` |
| part 1, 39 | D3.2 How do you write down a movement? | `D3_part1_slide22_topic2_chunk.gif` | `D3_part1_animations_2d.py` | `chunk` |
| part 1, 41 | D3.3 Where do the examples come from? | `D3_part1_slide24_topic3_opener.gif` | `D3_shared_opener_animations.py` | `o3` |
| part 1, 45 | D3.3 Where do the examples come from? | `D3_part1_topic3_hand.gif` | `D3_part1_figures_2d.py` | `hand` |
| part 1, 47 | D3.3 Where do the examples come from? | `D3_part1_slide28_topic3_rb_so.png` | `D3_part1_title_picture_and_animations_3d.py` | `robots` |
| part 1, 47 | D3.3 Where do the examples come from? | `D3_part1_slide28_topic3_rb_panda.png` | `D3_part1_title_picture_and_animations_3d.py` | `robots` |
| part 1, 47 | D3.3 Where do the examples come from? | `D3_part1_slide28_topic3_rb_stretch.png` | `D3_part1_title_picture_and_animations_3d.py` | `robots` |
| part 1, 47 | D3.3 Where do the examples come from? | `D3_part1_slide28_topic3_rb_aloha.png` | `D3_part1_title_picture_and_animations_3d.py` | `robots` |
| part 1, 47 | D3.3 Where do the examples come from? | `D3_part1_slide28_topic3_rb_g1.png` | `D3_part1_title_picture_and_animations_3d.py` | `robots` |
| part 1, 48 | D3.3 Where do the examples come from? | `D3_part1_topic3_six.png` | `D3_part1_figures_2d.py` | `six` |
| part 1, 52 | D3.4 How do you compare two robot models? | `D3_part1_topic4_opener.gif` | `D3_part1_figures_2d.py` | `opener4` |
| part 1, 57 | D3.4 How do you compare two robot models? | `D3_part1_topic4_rates.png` | `D3_part1_figures_2d.py` | `rates` |
| part 1, 65 | This week in simulation | `D3_part1_end_cake.jpg` | `D3_part1_webots_picture.py` | all |
| part 1, 66 | This week in simulation | `D3_part1_exercise_panel_first.png` | `D3_shared_panel_pictures.py` | `D3_1` |
| part 1, book only | This week in simulation | `D3_part1_exercise_panel_run.png` | `D3_shared_panel_pictures.py` | `D3_1` |
| part 1, 68 | This week in simulation | `D3_part1_slide40_simulation_cake.gif` | `D3_part1_webots_recording_to_gif.py` | all |
| part 1, 70 | This week in simulation | `D3_part1_end_zero.png` | `D3_part1_figures_2d.py` | `zero` |
| part 1, 89 | D3.G2 Choosing what the numbers mean | `D3_part1_G2_frames.png` | `D3_part1_figures_2d.py` | `frames` |
| part 1, 96 | D3.G4 Flow matching, step by step | `D3_part1_G4_field.png` | `D3_part1_figures_2d.py` | `field` |
| part 1, 108 | D3.G8 Symmetry, time, learning without labels | `D3_part1_G8_symmetry.png` | `D3_part1_figures_2d.py` | `symmetry` |
| part 2, 1 |   | `D3_part2_title_picture.jpg` | `D3_part2_pictures_3d.py` | `hero` |
| part 2, 4 | Opening | `D3_part2_opening_film.jpg` | `D3_part2_pictures_3d.py` | `film` |
| part 2, 4 | Opening | `D3_part2_opening_kitchen.jpg` | `D3_part2_pictures_3d.py` | `film` |
| part 2, 6 | Opening | `D3_part2_slide03_opening_sweep.gif` | `D3_part2_animations_2d_and_recording.py` | `sweep` |
| part 2, 7 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_slide05_topic5_opener.gif` | `D3_shared_opener_animations.py` | `o5` |
| part 2, 8 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_topic5_rules.png` | `D3_part2_figures_2d.py` | `rules` |
| part 2, 10 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_topic5_sees.png` | `D3_part2_figures_2d.py` | `sees` |
| part 2, 15 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_slide08_topic5_late.gif` | `D3_part2_animations_2d_and_recording.py` | `late` |
| part 2, 19 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_topic5_horizon.png` | `D3_part2_figures_2d.py` | `horizon` |
| part 2, 20 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_slide11_topic5_wam0.jpg` | `D3_part2_title_picture_and_pictures_3d.py` | `wam` |
| part 2, 20 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_slide11_topic5_wam1.jpg` | `D3_part2_title_picture_and_pictures_3d.py` | `wam` |
| part 2, 20 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_slide11_topic5_wam2.jpg` | `D3_part2_title_picture_and_pictures_3d.py` | `wam` |
| part 2, 20 | D3.5 Why does it work in the film and fail in my kitchen? | `D3_part2_slide11_topic5_wam3.jpg` | `D3_part2_title_picture_and_pictures_3d.py` | `wam` |
| part 2, 23 | D3.6 How do you teach a model your own task? | `D3_part2_slide13_topic6_opener.gif` | `D3_shared_opener_animations.py` | `o6` |
| part 2, 27 | D3.6 How do you teach a model your own task? | `D3_part2_slide17_topic6_places.png` | `D3_part2_pictures_3d.py` | `places` |
| part 2, 28 | D3.6 How do you teach a model your own task? | `D3_part2_topic6_places.png` | `D3_part2_figures_2d.py` | `places` |
| part 2, 34 | D3.6 How do you teach a model your own task? | `D3_part2_topic6_recorded.png` | `D3_part2_figures_2d.py` | `recorded` |
| part 2, 40 | D3.7 How can a slow network steer a fast hand? | `D3_part2_slide25_topic7_opener.gif` | `D3_shared_opener_animations.py` | `o7` |
| part 2, 42 | D3.7 How can a slow network steer a fast hand? | `D3_part2_slide27_topic7_dual.gif` | `D3_part2_figures_2d.py` | `dual` |
| part 2, 49 | D3.8 Can a robot calculate what will happen? | `D3_part2_slide32_topic8_opener.gif` | `D3_shared_opener_animations.py` | `o8` |
| part 2, 53 | D3.8 Can a robot calculate what will happen? | `D3_part2_slide35_topic8_push.gif` | `D3_part2_animations_2d_and_recording.py` | `push` |
| part 2, 55 | D3.8 Can a robot calculate what will happen? | `D3_part2_topic8_drift.png` | `D3_part2_figures_2d.py` | `drift` |
| part 2, 56 | D3.8 Can a robot calculate what will happen? | `D3_part2_topic8_blind.png` | `D3_part2_figures_2d.py` | `blind` |
| part 2, 57 | D3.8 Can a robot calculate what will happen? | `D3_part2_topic8_force.gif` | `D3_part2_figures_2d.py` | `force` |
| part 2, 60 | D3.9 How do you find out whether it works? | `D3_part2_slide39_topic9_opener.gif` | `D3_shared_opener_animations.py` | `o9` |
| part 2, 66 | D3.9 How do you find out whether it works? | `D3_part2_slide44_topic9_arena.gif` | `D3_part2_figures_2d.py` | `arena` |
| part 2, 71 | This week in simulation | `D3_part2_slide48_simulation_test.gif` | `D3_part2_animations_2d_and_recording.py` | `ex` |
| part 2, 72 | This week in simulation | `D3_part2_exercise_panel_first.png` | `D3_shared_panel_pictures.py` | `D3_2` |
| part 2, book only | This week in simulation | `D3_part2_exercise_panel_run.png` | `D3_shared_panel_pictures.py` | `D3_2` |
| part 2, 73 | This week in simulation | `D3_part2_exercise_scenes.png` | `D3_part2_figures_2d.py` | `scenes` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 D3/D3_part1_title_picture_and_animations_3d.py hero
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `D3_facts_and_sources.md` | Facts with their sources |  |
| `D3_part1_animations_2d.py` | Pictures and animations | `D3_part1_title_picture_and_animations_3d.py` |
| `D3_part1_book_figures.py` | All figures of the book chapter: pictures out of the animations, and charts | `D3_part1_calculations.json`, `D3_part1_toy_vla_seeds.json`, `D3_part1_webots_measurements.json` |
| `D3_part1_calculations.json` | Results of `D3_part1_numbers.py` |  |
| `D3_part1_deck.js` | Builds the PowerPoint file | `D3_part1_calculations.json`, `D3_part1_toy_vla_seeds.json`, `D3_part1_webots_measurements.json` |
| `D3_part1_equations.py` | Equations in LaTeX, saved as pictures |  |
| `D3_part1_exercise_many_runs.json` | Results of `D3_part1_exercise_many_runs.py` |  |
| `D3_part1_exercise_many_runs.py` | The program of the exercise 1,000 times for each setting, with other random errors of the camera; a clock stands for Webots |  |
| `D3_part1_exercise_without_webots.py` | Older copy of the exercise in plain Python, from the time when its numbers were chosen |  |
| `D3_part1_figures_2d.py` | Pictures and animations made in December 2026 | `D3_part1_title_picture_and_animations_3d.py` |
| `D3_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `D3_part1_numbers.json` | Old results, no longer used by the deck |  |
| `D3_part1_numbers.py` | Calculates all numbers of the slides that are not measured: attention, bins, waves, flow with exact arrows and with a trained network, symmetry, memory |  |
| `D3_part1_title_picture_and_animations_3d.py` | Title picture, animations of the topic openers |  |
| `D3_part1_toy_vla_seeds.json` | Results of `D3_part1_toy_vla_seeds.py` |  |
| `D3_part1_toy_vla_seeds.py` | Trains the toy robots 12 times for every bar and gives mean and spread | `D3_shared_toy_vla.py` |
| `D3_part1_webots_measurements.json` | Results of `D3_part1_webots_measurements.py` |  |
| `D3_part1_webots_measurements.py` | Measures the exercise again, with up to five random errors of the camera |  |
| `D3_part1_webots_picture.py` | Makes the still picture of the cake for the exercise slide |  |
| `D3_part1_webots_recording_to_gif.py` | Webots recording to animation |  |
| `D3_part1_webots_results.json` | Runs the Webots exercise with other settings |  |
| `D3_part2_animations_2d_and_recording.py` | Four older animations that are still used: the block that travels, the belt, planning a push, the recording of the exercise (without the folder `rec_t` only its text lines are written again) | `D3_part2_train_exercise_networks.py`, `D3_part2_webots_sweep_controller.py`, `D3_part2_world_model_of_pushing.py` |
| `D3_part2_book_figures.py` | All figures of the book chapter: pictures out of the animations, and charts | the number files of part 2 |
| `D3_part2_calculations.json` | Results of `D3_part2_numbers.py` |  |
| `D3_part2_collect_training_pictures.py` | Pictures and animations. makes the training pictures with the camera of the exercise world (run as controller 'buyer' in a copy) |  |
| `D3_part2_deck.js` | Builds the PowerPoint file | `D3_part2_calculations.json`, `_lemon_network.json`, `_pushing_repeated.json`, `_toy_vla_seeds.json`, `_webots_measurements.json` |
| `D3_part2_equations.py` | Equations in LaTeX, saved as pictures |  |
| `D3_part2_exercise_networks.json` | The three trained networks A, B and C of the exercise |  |
| `D3_part2_figures_2d.py` | Drawings and animations made in December 2026 | the number files of part 2 and `intermediate/` |
| `D3_part2_lemon_network.json` | Results of `D3_part2_lemon_network.py` |  |
| `D3_part2_lemon_network.py` | 16 small networks say where the lemon lies: success against the distance from the training | `D3_shared_kitchen_scene.py` |
| `D3_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `D3_part2_numbers.py` | Calculates all numbers of the slides that are not measured: age of a picture, steps, chunks, slow and fast parts, ranges, comparisons, shortcut, ranking, simulators |  |
| `D3_part2_pictures_3d.py` | Title picture, film and kitchen, five places for the lemon | `D3_part1_title_picture_and_animations_3d.py` |
| `D3_part2_pushing_repeated.json` | Results of `D3_part2_pushing_repeated.py` |  |
| `D3_part2_pushing_repeated.py` | The pushing robot with six trainings: error, drift, planning with and without a look, too hopeful plans, force of a heavy block | `D3_part2_world_model_of_pushing.py` |
| `D3_part2_title_picture_and_pictures_3d.py` | Only the four pictures of the world action model | `D3_part1_title_picture_and_animations_3d.py` |
| `D3_part2_toy_vla_seeds.json` | Results of `D3_part2_toy_vla_seeds.py` |  |
| `D3_part2_toy_vla_seeds.py` | Toy robots with 12 trainings: number of places, error against success | `D3_shared_toy_vla.py` |
| `D3_part2_train_exercise_networks.py` | The exercise in plain Python, without Webots | `D3_part2_collect_training_pictures.py` |
| `D3_part2_webots_experiments.py` | Runs the Webots exercise with other settings |  |
| `D3_part2_webots_measurements.json` | Results of `D3_part2_webots_measurements.py` |  |
| `D3_part2_webots_measurements.py` | Measures the exercise again with 20 and 100 trials, eleven sets of scenes and own tests; compares the networks scene by scene (`pairs`) |  |
| `D3_part2_webots_results.json` | Runs the Webots exercise with other settings |  |
| `D3_part2_webots_sweep_controller.py` | Runs the Webots exercise with other settings. Makes D3/intermediate/webots_sweep.bin: 152 pictures of the travelling block, the turned camera and the falling night. Runs inside Webots: use it as controller "buyer" in a copy of webots_exercises/D3_2_honest_test |  |
| `D3_part2_world_model_of_pushing.json` | Results |  |
| `D3_part2_world_model_of_pushing.py` | Simulation or calculation. A real little world model: learn from random pushes in MuJoCo what a push does to a block, then plan by imagination. |  |
| `D3_shared_kitchen_scene.py` | Simulation or calculation. kitchen table with an SO-101 arm for D3: scene, inverse kinematics, one demonstration (lemon into the blue bowl) |  |
| `D3_shared_opener_animations.py` | Title picture, animations of the topic openers | `D3_part1_title_picture_and_animations_3d.py` |
| `D3_shared_panel_pictures.py` | Clean pictures of the control panels of the two exercises | `tools/test_panels.py` |
| `D3_shared_toy_vla.py` | Simulation or calculation. Miniature of a VLA for the lecture: picture (24x32, RGB) + word (colour) -> where must the hand go? |  |
| `D3_shared_toy_vla_experiments.py` | Simulation or calculation |  |
| `D3_shared_toy_vla_results.json` | Results |  |
| `intermediate/` | Results of long calculations, so that you do not have to repeat them | |
