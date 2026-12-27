# Lecture E4: code for all figures and animations

- **E4**: `E4_Does_It_All_Fit_Together.pptx` (127 slides) is built by `E4/E4_deck.js`
- Exercise: `webots_exercises/E4_one_small_wish`
- Chapter: `book/chapters/E4.tex`

File names: `E4_topic2_name.gif` belongs to topic E4.2, `E4_G3_name.png` to the Go deeper item E4.G3. Files called `E4_slideNN_...` belong to the first version of the deck.

The drawing scripts use cairo. If Python does not find it on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first, and do not start them with `nohup`, because it removes this setting.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 |  | `E4_title_picture.jpg` | `E4_title_picture_and_opener_animations.py` | `hero` |
| 5 | Opening | `E4_opening_exploded.png` | `E4_title_picture_and_opener_animations.py` | `port` |
| 6 | Opening | `E4_opening_courier.png` | `E4_title_picture_and_opener_animations.py` | `port` |
| 7 | E4.1 Requirements and budgets | `E4_topic1_opener.gif` | `E4_title_picture_and_opener_animations.py` | `o1` |
| 11 | E4.1 | `E4_topic1_stop.gif` | `E4_new_figures.py` | `stop` |
| 14 | E4.1 | `E4_topic1_wish_question.png` | `E4_animations_2d_and_recording.py` | `wish` |
| 15 | E4.1 | `E4_topic1_wish.gif` | `E4_animations_2d_and_recording.py` | `wish` |
| 16 | E4.1 | `E4_topic1_spiral.gif` | `E4_animations_2d_and_recording.py` | `spiral` |
| 21 | E4.2 Integration and finding a fault | `E4_topic2_opener.gif` | `E4_title_picture_and_opener_animations.py` | `o2` |
| 24 | E4.2 | `E4_topic2_ariane.png` | `E4_new_figures.py` | `ariane` |
| 25 | E4.2 | `E4_topic2_bang.gif` | `E4_animations_2d_and_recording.py` | `bang` |
| 27 | E4.2 | `E4_topic2_cables.png` | `E4_animations_2d_and_recording.py` | `cables` |
| 28 | E4.2 | `E4_topic2_circuit.png` | `E4_new_figures.py` | `circuit` |
| 29 | E4.2 | `E4_topic2_drop.gif` | `E4_animations_2d_and_recording.py` | `drop` |
| 30 | E4.2 | `E4_topic2_spikes.png` | `E4_animations_2d_and_recording.py` | `noise` |
| 31 | E4.2 | `E4_topic2_noise.gif` | `E4_animations_2d_and_recording.py` | `noise` |
| 32 | E4.2 | `E4_topic2_usb.png` | `E4_new_figures.py` | `usb` |
| 34 | E4.2 | `E4_topic2_halve.gif` | `E4_animations_2d_and_recording.py` | `halve` |
| 38 | E4.3 Buy or build | `E4_topic3_opener.gif` | `E4_title_picture_and_opener_animations.py` | `o3` |
| 46 | E4.4 Failures and repair | `E4_topic4_opener.gif` | `E4_title_picture_and_opener_animations.py` | `o4` |
| 48 | E4.4 | `E4_topic4_disks.gif` | `E4_new_figures.py` | `disks` |
| 50 | E4.4 | `E4_topic4_chain.png` | `E4_new_figures.py` | `chain` |
| 51 | E4.4 | `E4_topic4_avail.gif` | `E4_animations_2d_and_recording.py` | `avail` |
| 53 | E4.4 | `E4_topic4_ring.gif` | `E4_animations_2d_and_recording.py` | `ring` |
| 55 | E4.4 | `E4_topic4_fleet0.png` | `E4_animations_2d_and_recording.py` | `fleet` |
| 56 | E4.4 | `E4_topic4_fleet1.png` | `E4_animations_2d_and_recording.py` | `fleet` |
| 57 | E4.5 What could go wrong | `E4_topic5_opener.gif` | `E4_title_picture_and_opener_animations.py` | `o5` |
| 64 | E4.5 | `E4_topic5_rpn.png` | `E4_animations_2d_and_recording.py` | `rpn` |
| 66, 119 | E4.5, E4.G8 | `E4_topic5_tree.gif` | `E4_animations_2d_and_recording.py` | `tree` |
| 67 | E4.5 | `E4_topic5_common.png` | `E4_new_figures.py` | `common` |
| 70 | E4.6 Versions of everything | `E4_topic6_opener.gif` | `E4_title_picture_and_opener_animations.py` | `o6` |
| 72 | E4.6 | `E4_topic6_calib.gif` | `E4_animations_2d_and_recording.py` | `calib` |
| 74 | E4.6 | `E4_topic6_hash.gif` | `E4_animations_2d_and_recording.py` | `hash` |
| 77 | E4.6 | `E4_topic6_roll.gif` | `E4_animations_2d_and_recording.py` | `roll` |
| 78 | E4.6 | `E4_topic6_ab.png` | `E4_new_figures.py` | `ab` |
| 79 | Exercise | `E4_exercise_recording.gif` | `E4_animations_2d_and_recording.py` | `recsmall` |
| 80 | Exercise | `E4_exercise_panel_first.png` | `E4_panel_pictures.py` |  |
| 101 | E4.G2 | `E4_G2_drawing.png` | `E4_new_figures.py` | `drawing` |
| 106 | E4.G3 | `E4_G3_ground.png` | `E4_new_figures.py` | `ground` |
| 108 | E4.G3 | `E4_G3_loop.png` | `E4_new_figures.py` | `loop` |
| 113 | E4.G5 | `E4_G5_blocks.png` | `E4_new_figures.py` | `blocks` |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 E4/E4_new_figures.py stop disks
```

All other pictures of the slides are native charts, tables and shapes in the deck script.

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `E4_deck.js` | Builds the PowerPoint file; loads the five parts below |  |
| `E4_deck_slides_a.js` to `_e.js` | The slides: a opening and E4.1, b E4.2 and E4.3, c E4.4 and E4.5, d E4.6, exercise and end, e Go deeper |  |
| `E4_numbers.py` | Calculates every number of the deck and the chapter, prints it, and writes `E4_chart_data.json` |  |
| `E4_chart_data.json` | Values of the charts | `E4_numbers.py` |
| `E4_equations.py` | Equations in LaTeX, saved as pictures (needs TeX in the path) |  |
| `E4_animations_2d_and_recording.py` | Pictures and animations of the topics; `recsmall` makes the small recording from `E4_slide54_simulation_rec.gif` | `E4_numbers.py` |
| `E4_new_figures.py` | Pictures and animations that are new in the revision of December 2026 | `E4_numbers.py` |
| `E4_title_picture_and_opener_animations.py` | Title picture, pictures of the courier, animations of the topic openers | `E4_courier_robot_model.py` |
| `E4_book_figures.py` | Figures of the chapter: single frames, copies and charts, to `../book/fig/E4/` | the pictures and animations |
| `E4_courier_robot_model.py` | The courier as a MuJoCo model made of simple parts |  |
| `E4_exercise_designs.py` | The exercise in plain Python, without Webots |  |
| `E4_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `E4_panel_pictures.py` | Pictures of the control panel for the deck and the chapter |  |
| `E4_webots_experiments.py` | Runs the experiments of the exercise in a hidden Webots; results in `E4_webots_results.txt` and `.json` |  |
| `E4_webots_moment_of_the_picture.py` | Runs design 4 (or 0, 5) with the nurse at ten places, 3.84 cm apart: how much of the measured way is luck? Result of design 4 in `E4_webots_moment_of_the_picture.txt` |  |
| `E4_tool_show_courier_model.py` | Small tool for looking at the model |  |
| `E4_facts_and_sources.md` | Facts with their sources |  |
