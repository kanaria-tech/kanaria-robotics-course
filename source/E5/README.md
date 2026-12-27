# Lecture E5: code for all figures and animations

- **E5**: `E5_Where_Do_Robots_Work.pptx` (55 slides) is built by `E5/E5_deck.js`
- Exercise: `webots_exercises/E5_which_weed`

File names: `E5_slide14_topic2_name.gif` is used in lecture E5, slide 14, topic E5.2.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 |   | `E5_title_picture.jpg` | `E5_title_picture_and_opener_animations.py` | `hero` |
| 5 | E5.1 Agriculture | `E5_slide05_topic1_opener.gif` | `E5_title_picture_and_opener_animations.py` | `o1` |
| 7 | E5.1 Agriculture | `E5_slide07_topic1_see.gif` | `E5_animations_weeding_and_recording.py` | `see` |
| 8 | E5.1 Agriculture | `E5_slide08_topic1_cut.gif` | `E5_animations_cutting_payback_surgery.py` | `cut` |
| 10 | E5.1 Agriculture | `E5_slide10_topic1_mature.png` | `E5_animations_weeding_and_recording.py` | `young` |
| 10 | E5.1 Agriculture | `E5_slide10_topic1_young.png` | `E5_animations_weeding_and_recording.py` | `young` |
| 14 | E5.2 Factories and warehouses | `E5_slide14_topic2_opener.gif` | `E5_title_picture_and_opener_animations.py` | `o2` |
| 16 | E5.2 Factories and warehouses | `E5_slide16_topic2_pay.gif` | `E5_animations_cutting_payback_surgery.py` | `pay` |
| 20 | E5.3 Medicine and surgery | `E5_slide20_topic3_opener.gif` | `E5_opener_animations_more.py` | `o3` |
| 21 | E5.3 Medicine and surgery | `E5_slide21_topic3_tremor.gif` | `E5_animations_cutting_payback_surgery.py` | `tremor` |
| 22 | E5.3 Medicine and surgery | `E5_slide22_topic3_pivot.gif` | `E5_animations_cutting_payback_surgery.py` | `pivot` |
| 27 | E5.4 Space, water, disasters | `E5_slide27_topic4_opener.gif` | `E5_opener_animations_more.py` | `o4` |
| 29 | E5.4 Space, water, disasters | `E5_slide29_topic4_mars.gif` | `E5_animations_mars_underwater_relay.py` | `mars` |
| 31 | E5.4 Space, water, disasters | `E5_slide31_topic4_auv.gif` | `E5_animations_mars_underwater_relay.py` | `auv` |
| 32 | E5.4 Space, water, disasters | `E5_slide32_topic4_relay.gif` | `E5_animations_mars_underwater_relay.py` | `relay` |
| 34 | E5.5 Dual use | `E5_slide34_topic5_opener.gif` | `E5_opener_animations_more.py` | `o5` |
| 38 | E5.6 Companies and careers | `E5_slide38_topic6_opener.gif` | `E5_opener_animations_more.py` | `o6` |
| 47 |  Look back at the course | `E5_slide47_simulation_robot.png` | `E5_title_picture_and_opener_animations.py` | `still` |
| 50 |  Exercise and wrap-up | `E5_slide50_simulation_rec.gif` | `E5_animations_weeding_and_recording.py` | `rec` |
| 52 |  Exercise and wrap-up | `E5_slide52_simulation_strips.gif` | `E5_animations_weeding_and_recording.py` | `strips` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 E5/E5_title_picture_and_opener_animations.py hero
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `E5_animations_cutting_payback_surgery.py` | Pictures and animations | `E5_numbers.py` |
| `E5_animations_mars_underwater_relay.py` | Pictures and animations |  |
| `E5_animations_weeding_and_recording.py` | Pictures and animations |  |
| `E5_camera_calibration.py` | Simulation or calculation |  |
| `E5_chart_data.json` | Calculates numbers for charts and text |  |
| `E5_cutting_animation.json` | Results |  |
| `E5_deck.js` | Builds the PowerPoint file |  |
| `E5_deck_slides_dual_use.js` | Slides of the deck, loaded by the deck script |  |
| `E5_equations.py` | Equations in LaTeX, saved as pictures |  |
| `E5_exercise_variants.py` | The exercise in plain Python, without Webots |  |
| `E5_exercise_without_webots.py` | The exercise in plain Python, without Webots. run weeder.py with the stand-in camera; fast.run(world='bed', SPEED=.5, ...) -> (text, Bed) |  |
| `E5_facts_and_sources.md` | Facts with their sources |  |
| `E5_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `E5_numbers.py` | Calculates numbers for charts and text. all calculated numbers and chart data of E5 -> E5_chart_data.json | `E5_train_weed_detector.py` |
| `E5_opener_animations_more.py` | Title picture, animations of the topic openers |  |
| `E5_title_picture_and_opener_animations.py` | Title picture, animations of the topic openers |  |
| `E5_train_weed_detector.py` | Simulation or calculation. collect detections on other beds (own renderer) and fit the three numbers |  |
| `E5_webots_experiments.py` | Runs the Webots exercise with other settings |  |
| `E5_webots_experiments_dead_plants.py` | Runs the Webots exercise with other settings |  |
| `E5_webots_results_calibration.txt` | Runs the Webots exercise with other settings |  |
| `E5_webots_results_dead_plants_old_bed.txt` | Runs the Webots exercise with other settings |  |
| `E5_webots_results_dead_plants_young_bed.txt` | Runs the Webots exercise with other settings |  |
| `E5_webots_results_old_bed.txt` | Runs the Webots exercise with other settings |  |
| `E5_webots_results_young_bed.txt` | Runs the Webots exercise with other settings |  |
| `E5_fake_webots/` | Stand-in for the Webots library, so that the exercise runs in plain Python | |
| `intermediate/` | Results of long calculations, so that you do not have to repeat them | |
