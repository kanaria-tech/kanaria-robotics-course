# Lecture C9: code for all figures and animations

- **C9**: `C9_Can_a_Car_Drive_Itself.pptx` (111 slides) is built by `C9/C9_deck.js`
- Exercise: `webots_exercises/C9_take_the_gap`

File names: `C9_topic4_three_gaps.gif` belongs to topic C9.4, `C9_G7_worst_case.png` to the Go deeper item C9.G7. Formulas are in `equations/` with the prefix `C9_eq_`.

The drawing scripts use cairo. If Python does not find it on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. Run the scripts from the folder `source`, for example `.venv/bin/python C9/C9_animations_1.py`. The three animation scripts take the names of single parts, for example `C9/C9_animations_2.py three_gaps`.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 1 |  | `C9_title_picture.jpg` | `C9_title_picture.py` | all |
| 2 | Opening | `C9_opening_one_ride.gif` | `C9_animations_1.py` | `ride` |
| 6 | C9.1 Why is a road harder than a hall? | `C9_topic1_opener.gif` | `C9_animations_1.py` | `opener1` |
| 11 | C9.1 Why is a road harder than a hall? | `C9_topic1_bus.gif` | `C9_animations_1.py` | `bus` |
| 12 | C9.1 Why is a road harder than a hall? | `C9_topic1_standing_still.png` | `C9_animations_1.py` | `still` |
| 16 | C9.2 Who is driving? | `C9_topic2_opener.gif` | `C9_animations_1.py` | `opener2` |
| 18 | C9.2 Who is driving? | `C9_topic2_roles.png` | `C9_animations_1.py` | `roles` |
| 22 | C9.2 Who is driving? | `C9_topic2_takeover.gif` | `C9_animations_1.py` | `takeover` |
| 23 | C9.2 Who is driving? | `C9_topic2_where_to_stop.png` | `C9_animations_1.py` | `stop_where` |
| 26 | C9.3 What does the car know about the road? | `C9_topic3_opener.gif` | `C9_animations_1.py` | `opener3` |
| 29 | C9.3 What does the car know about the road? | `C9_topic3_pixels.png` | `C9_animations_1.py` | `pixels` |
| 30 | C9.3 What does the car know about the road? | `C9_topic3_position.gif` | `C9_animations_1.py` | `position` |
| 31 | C9.3 What does the car know about the road? | `C9_topic3_layers.png` | `C9_animations_1.py` | `layers` |
| 34 | C9.3 What does the car know about the road? | `C9_topic3_indicator.gif` | `C9_animations_1.py` | `indicator` |
| 35 | C9.3 What does the car know about the road? | `C9_topic3_wider.gif` | `C9_animations_1.py` | `wider` |
| 37 | C9.4 Go now, or wait? | `C9_topic4_opener.gif` | `C9_webots_gif.py` | all |
| 40 | C9.4 Go now, or wait? | `C9_topic4_three_gaps.gif` | `C9_animations_2.py` | `three_gaps` |
| 43 | C9.4 Go now, or wait? | `C9_topic4_unseen.gif` | `C9_animations_2.py` | `unseen` |
| 46 | C9.4 Go now, or wait? | `C9_topic4_parked_cars.gif` | `C9_animations_2.py` | `parked` |
| 47 | C9.4 Go now, or wait? | `C9_topic4_lane_change.png` | `C9_animations_2.py` | `lane_change` |
| 48 | C9.4 Go now, or wait? | `C9_topic4_many_plans.gif` | `C9_animations_2.py` | `bundle` |
| 49 | C9.5 Can a car learn to drive by watching? | `C9_topic5_opener.gif` | `C9_animations_2.py` | `opener5` |
| 50 | C9.5 Can a car learn to drive by watching? | `C9_topic5_three_ways.png` | `C9_animations_2.py` | `three_ways` |
| 52 | C9.5 Can a car learn to drive by watching? | `C9_topic5_recording_and_road.gif` | `C9_animations_2.py` | `learner` |
| 55 | C9.6 When is it good enough? | `C9_topic6_opener.gif` | `C9_animations_2.py` | `opener6` |
| 60 | C9.6 When is it good enough? | `C9_topic6_width.png` | `C9_animations_2.py` | `width` |
| 63 | C9.6 When is it good enough? | `C9_topic6_rides.gif` | `C9_animations_2.py` | `rides_grid` |
| 67 | Exercise and wrap-up | `C9_exercise_webots.gif` | `C9_webots_gif.py` | all |
| 69 | Exercise and wrap-up | `C9_exercise_panel_predict.png` | `C9_panel_pictures.py` | all |
| 83 | C9.G1 Go deeper | `C9_G1_slip.png` | `C9_animations_3.py` | `slip` |
| 86 | C9.G2 Go deeper | `C9_G2_errors.png` | `C9_animations_3.py` | `errors` |
| 90 | C9.G4 Go deeper | `C9_G4_road_coordinates.png` | `C9_animations_3.py` | `frenet` |
| 95 | C9.G6 Go deeper | `C9_G6_two_futures.png` | `C9_animations_3.py` | `modes` |
| 97 | C9.G7 Go deeper | `C9_G7_worst_case.png` | `C9_animations_3.py` | `assume` |
| 99 | C9.G8 Go deeper | `C9_G8_room_in_the_lane.png` | `C9_animations_3.py` | `room` |
| 106 | C9.G12 Go deeper | `C9_G12_weights.png` | `C9_animations_3.py` | `weights` |
| only in the book |  | `C9_exercise_panel_results.png`, `C9_exercise_panel_run.png` | `C9_panel_pictures.py` | all |

The charts on the slides are PowerPoint charts. Their numbers come from `C9_numbers.json`, `C9_rides.json` and `C9_learner.json`.

## Order

1. `C9_make_webots_world.py` (only if the world changes)
2. `C9_numbers.py`, `C9_rides.py`, `C9_learner.py`, `C9_rare.py`
3. `C9_title_picture.py`, `C9_animations_1.py`, `C9_animations_2.py`, `C9_animations_3.py`, `C9_equations.py`, `C9_webots_gif.py`, `C9_panel_pictures.py`
4. `C9_deck.js` and `C9_book_figures.py`

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `C9_deck.js` | Builds the PowerPoint file | all pictures and `C9_*.json` |
| `C9_numbers.py` | Ways, speeds, car model, lane keeping, columns of cars, gaps, distances, Poisson. Writes `C9_numbers.json` | the exercise (its taxi) |
| `C9_rides.py` | 10,000 rides for each rule with the program of the exercise. Writes `C9_rides.json` and `C9_grid.json` | the exercise |
| `C9_learner.py` | Two networks that copy a driver, exam on a recording and on the road, with and without checker. Writes `C9_learner.json` |  |
| `C9_rare.py` | Rare cases with weights. Writes `C9_rare.json` | the exercise |
| `C9_draw.py` | Helpers for drawing: roads, cars, texts, saving |  |
| `C9_animations_1.py` | Opening, C9.1 to C9.3 | `C9_numbers.py` |
| `C9_animations_2.py` | C9.4 to C9.6 | the exercise, `C9_learner.py`, `C9_rides.py` |
| `C9_animations_3.py` | Pictures of Go deeper |  |
| `C9_equations.py` | All formulas as pictures (needs TeX) |  |
| `C9_title_picture.py` | Title picture, rendered with MuJoCo |  |
| `C9_make_webots_world.py` | Writes the world of the exercise |  |
| `C9_webots_pictures.py` | Takes pictures of the running exercise (used by the next file) | the exercise |
| `C9_webots_gif.py` | Two animations from Webots | the exercise |
| `C9_panel_pictures.py` | Pictures of the control panel, taken with a browser without a window | the exercise |
| `C9_book_figures.py` | Figures of the chapter | all pictures and `C9_*.json` |
| `C9_facts_and_sources.md` | Facts, where they were checked, and what was left out |  |
