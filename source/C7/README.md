# Lecture C7: code for all figures and animations

- `C7_Which_Movement_Is_the_Best.pptx` (117 slides) is built by `node C7/C7_deck.js`
- Chapter of the book: `book/chapters/C7.tex`, pictures in `book/fig/C7/` (made by `C7_book_pictures.py`: copies of the pictures below; of animations one still picture)
- Exercise: `webots_exercises/C7_full_bowl` (Webots, Python and a browser)

Run all scripts in the folder `source`. The drawing scripts use cairo and numpy. If Python does not find cairo on a Mac, set `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` first. The drawing scripts draw everything, or only the parts that you name: `python C7/C7_pictures.py job many`.

## Where the numbers come from

The planner, the prices and the map of the café are the files of the exercise (`webots_exercises/C7_full_bowl/controllers/waiter/planner.py`, `simple.py`, `cafe_map.py`). No script has its own copy.

| Script | What it does |
| --- | --- |
| `C7_webots_experiments.py` | Runs the exercise in a hidden Webots with many settings, ten bowls for each case with a trolley and one without, and writes every trip to `C7_webots_ten.json`. `trips(name)` gives the bowls that slides, chapter and README count |
| `C7_exercise_without_webots.py` | The same planner and the same café with a body of 20 lines instead of the physics of Webots. Quick, for pictures and for tests with many settings |
| `C7_numbers.py` | Numbers of the main part that are calculated without Webots. Writes `C7_numbers.json`. `python C7/C7_numbers.py seconds` measures the time for one plan |
| `C7_numbers_deeper.py` | Numbers of Go deeper: slopes, quadratic program, collocation, LQR, MPPI and CEM, assumed grip, contact. Writes `C7_numbers_deeper.json` |
| `C7_make_webots_world.py` | Writes the world of the exercise |
| `C7_draw.py` | Colours and drawing helpers of this lecture |

**100 bowls and ten bowls.** `C7_webots_results.json` holds 100 bowls for each case with a trolley. They were measured in December 2026 with the program before its last corrections (the table of the guest in the map, exact limits of the motors, plan B in a bend, the end at exactly 40.0 s). They are still used, for three reasons:

1. Old and new program were compared without Webots, 100 bowls for each setting with the same moments of the trolley. The number of full bowls differs by at most two, the mean time by at most 0.2 s where a trolley drives.
2. In Webots, ten bowls of each setting were driven again with the present program (`C7_webots_ten.json`). `C7_webots_experiments.py show` prints both.
3. One thing did matter: the soup had only one second to come to rest before each trip. After a collision this was too short, and the next trip began with soup that still swung. The bowls that were served but ran over directly after a collision (15 in 5 settings) were driven again with soup at rest, and take the place of the old ones (`AGAIN` in the script). Two of them arrived full now: 95 instead of 94 with the hesitating trolley, and 87 instead of 86 with the watchman and a plan every second.

The bowls without a trolley all come from the present program.

Two results have the same name but not the same source. "Own runs in Webots" means the exercise. "Own calculation without Webots" means the simple body, for example for the late plans (C7.5), the price at the end (C7.G5), the assumed grip (C7.G9) and one round per plan (C7.G11). On the dry floor both agree well. On the slippery floor Webots is harder.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| 3 | Opening | `C7_opening_job.png` | `C7_pictures.py` | `job` |
| 4 | Opening | `C7_opening_many.png` | `C7_pictures.py` | `many` |
| 5 | Opening | `C7_opening_run.gif` | `C7_animations.py` | `run` |
| 7 | C7.1 | `C7_topic1_opener.png` | `C7_openers.py` | all |
| 8 | C7.1 | `C7_topic1_three_movements.png` | `C7_pictures.py` | `three` |
| 13 | C7.1 | `C7_topic1_curve.png` | `C7_pictures.py` | `curve` |
| 14 | C7.1 | `C7_topic1_wish_limit.png` | `C7_pictures.py` | `wish` |
| 16 | C7.1 | `C7_topic1_stays.png` | `C7_pictures.py` | `stays` |
| 17 | C7.1 | `C7_topic1_valley.png` | `C7_pictures.py` | `valley` |
| 18 | C7.2 | `C7_topic2_opener.png` | `C7_openers.py` | all |
| 19 | C7.2 | `C7_topic2_same_line.png` | `C7_pictures.py` | `line` |
| 20 | C7.2 | `C7_topic2_quickest.png` | `C7_pictures.py` | `quickest` |
| 21 | C7.2 | `C7_topic2_floor_pushes.png` | `C7_pictures.py` | `floor` |
| 22 | C7.2 | `C7_topic2_grip_circle.png` | `C7_pictures.py` | `circle` |
| 23 | C7.2 | `C7_topic2_stopping.png` | `C7_pictures.py` | `stopping` |
| 24 | C7.2 | `C7_topic2_bowl.png` | `C7_pictures.py` | `bowl` |
| 26 | C7.2 | `C7_topic2_soup_swings.gif` | `C7_animations.py` | `soup` |
| 27 | C7.2 | `C7_topic2_model.png` | `C7_pictures.py` | `model` |
| 29 | C7.3 | `C7_topic3_opener.png` | `C7_openers.py` | all |
| 30 | C7.3 | `C7_topic3_list.png` | `C7_pictures_2.py` | `list` |
| 31 | C7.3 | `C7_topic3_run.png` | `C7_pictures_2.py` | `run` |
| 33 | C7.3 | `C7_topic3_nudge.png` | `C7_pictures_2.py` | `nudge` |
| 34 | C7.3 | `C7_topic3_improve.gif` | `C7_animations.py` | `improve` |
| 35 | C7.3 | `C7_topic3_part.png` | `C7_pictures_2.py` | `part` |
| 36 | C7.3 | `C7_topic3_two_valleys.png` | `C7_pictures_2.py` | `valleys` |
| 37 | C7.3 | `C7_topic3_guesses.png` | `C7_pictures_2.py` | `guesses` |
| 39 | C7.3 | `C7_topic3_dice.png` | `C7_pictures_2.py` | `dice` |
| 40 | C7.4 | `C7_topic4_opener.png` | `C7_openers.py` | all |
| 43 | C7.4 | `C7_topic4_loop.png` | `C7_pictures_2.py` | `loop` |
| 45 | C7.4 | `C7_topic4_look.png` | `C7_pictures_2.py` | `look` |
| 46 | C7.4 | `C7_topic4_pays.png` | `C7_pictures_2.py` | `pays` |
| 47 | C7.4 | `C7_topic4_map.png` | `C7_pictures_2.py` | `map` |
| 48 | C7.4 | `C7_topic4_warm.png` | `C7_pictures_2.py` | `warm` |
| 49 | C7.4 | `C7_topic4_mind.gif` | `C7_animations.py` | `mind` |
| 50 | C7.4 | `C7_topic4_often.png` | `C7_pictures_2.py` | `often` |
| 52 | C7.5 | `C7_topic5_opener.png` | `C7_openers.py` | all |
| 53 | C7.5 | `C7_topic5_promise.png` | `C7_pictures_2.py` | `promise` |
| 55 | C7.5 | `C7_topic5_colleague.png` | `C7_pictures_2.py` | `colleague` |
| 57 | C7.5 | `C7_topic5_slippery.gif` | `C7_animations.py` | `slip` |
| 58 | C7.5 | `C7_topic5_miss.png` | `C7_pictures_2.py` | `miss` |
| 60 | C7.5 | `C7_topic5_late.png` | `C7_pictures_2.py` | `late` |
| 61 | C7.5 | `C7_topic5_late_bars.png` | `C7_pictures_2.py` | `late_bars` |
| 62 | C7.5 | `C7_topic5_plan_b.png` | `C7_pictures_2.py` | `plan_b` |
| 64 | C7.6 | `C7_topic6_opener.png` | `C7_openers.py` | all |
| 65 | C7.6 | `C7_topic6_two_ways.gif` | `C7_animations.py` | `two` |
| 67 | C7.6 | `C7_topic6_bars.png` | `C7_pictures_2.py` | `bars` |
| 69 | C7.6 | `C7_G5_line.png` | `C7_pictures_deeper.py` | `line` |
| 71 | C7.6 | `C7_topic6_layers.png` | `C7_pictures_2.py` | `layers` |
| 72 | Exercise | `C7_exercise_panel.png` | `C7_panel_pictures.py` | all |
| 73 | Exercise | `C7_exercise_world.jpg` | `C7_webots_pictures.py` | `shot`, 4.3 s |
| 89 | C7.G1 | `C7_G1_limit.png` | `C7_pictures_deeper.py` | `limit` |
| 90 | C7.G2 | `C7_G2_sweep.png` | `C7_pictures_deeper.py` | `sweep` |
| 93 | C7.G3 | `C7_G3_walls.png` | `C7_pictures_deeper.py` | `walls` |
| 94 | C7.G3 | `C7_G3_profile.png` | `C7_pictures_deeper.py` | `profile` |
| 96 | C7.G4 | `C7_G4_three.png` | `C7_pictures_deeper.py` | `three` |
| 100 | C7.G5 | `C7_G5_gains.png` | `C7_pictures_deeper.py` | `gains` |
| 105 | C7.G7 | `C7_G7_dice.png` | `C7_pictures_deeper.py` | `dice` |
| 107 | C7.G8 | `C7_G8_too_late.png` | `C7_pictures_deeper.py` | `late` |
| 110 | C7.G9 | `C7_G9_belief.png` | `C7_pictures_deeper.py` | `belief` |
| 113 | C7.G10 | `C7_G10_slope.png` | `C7_pictures_deeper.py` | `slope` |
| 115 | C7.G11 | `C7_G11_rounds.png` | `C7_pictures_deeper.py` | `rounds` |

The title picture `C7_title_picture.jpg` is made by `C7_title_picture.py`. The formulas `equations/C7_eq_*.png` are made by `C7_equations.py` (needs LaTeX). `C7_webots_pictures.py` takes pictures of a copy of the exercise in a hidden Webots; the name of its folder must not contain a space. `C7_exercise_panel_predict.png` is not on a slide.
