# Lecture E1: code for all figures and animations

- **E1, part 1**: `E1_1_Many_Robots_Without_a_Boss.pptx` (123 slides) is built by `E1/E1_part1_deck.js`
- **E1, part 2**: `E1_2_Many_Robots_in_One_Hall.pptx` (103 slides) is built by `E1/E1_part2_deck.js`
- Exercises: `webots_exercises/E1_1_flock_with_bad_radio`, `webots_exercises/E1_2_small_warehouse`

File names: files of the first edition keep its slide number (`E1_part2_slide14_topic4_conf.gif`). New files have no slide number (`E1_part1_topic1_name.gif`, `E1_part1_G2_name.png`, `E1_part2_topic4_halls.gif`), because slides move. The table is right.

## From the slide to the code

| Slide | Topic | Picture or animation | Script | Part |
| --- | --- | --- | --- | --- |
| part 1, 1 |  | `E1_part1_title_picture.jpg` | `E1_part1_title_picture.py` | all |
| part 1, 3 | Opening | `E1_part1_slide04_opening_two.gif` | `E1_part1_animations_2d.py` | `two` |
| part 1, 4 | Opening | `E1_part1_opening_team.png` | `E1_part1_pictures.py` | `team` |
| part 1, 7 | E1.1 Does a team need a boss? | `E1_part1_slide05_topic1_opener.gif` | `E1_part1_opener_animations.py` | `o1` |
| part 1, 10 | E1.1 Does a team need a boss? | `E1_part1_topic1_boss.gif` | `E1_part1_animations_2d.py` | `boss` |
| part 1, 13 | E1.1 Does a team need a boss? | `E1_part1_topic1_radio.gif` | `E1_part1_animations_2d.py` | `radio` |
| part 1, 14 | E1.1 Does a team need a boss? | `E1_part1_slide11_topic1_gossip.gif` | `E1_part1_animations_2d.py` | `gossip` |
| part 1, 16 | E1.1 Does a team need a boss? | `E1_part1_topic1_pieces.png` | `E1_part1_pictures.py` | `pieces` |
| part 1, 22 | E1.2 How do a hundred robots agree? | `E1_part1_slide15_topic2_opener.gif` | `E1_part1_opener_animations.py` | `o2` |
| part 1, 23 | E1.2 How do a hundred robots agree? | `E1_part1_slide16_topic2_rules.png` | `E1_part1_pictures.py` | `rules` |
| part 1, 25 | E1.2 How do a hundred robots agree? | `E1_part1_slide18_topic2_miss.gif` | `E1_part1_animations_2d.py` | `miss` |
| part 1, 29 | E1.2 How do a hundred robots agree? | `E1_part1_topic2_agree.gif` | `E1_part1_animations_2d.py` | `cons` |
| part 1, 35 | E1.2 How do a hundred robots agree? | `E1_part1_topic2_form.gif` | `E1_part1_animations_formations_ants_drones.py` | `form` |
| part 1, 36 | E1.2 How do a hundred robots agree? | `E1_part1_slide24_topic2_chain.gif` | `E1_part1_animations_formations_ants_drones.py` | `chain` |
| part 1, 38 | E1.2 How do a hundred robots agree? | `E1_part1_topic2_ants.gif` | `E1_part1_animations_formations_ants_drones.py` | `ants` |
| part 1, 40 | E1.2 How do a hundred robots agree? | `E1_part1_topic2_show.gif` | `E1_part1_animations_formations_ants_drones.py` | `show` |
| part 1, 42 | E1.5 How do four maps become one? | `E1_part1_slide28_topic5_opener.gif` | `E1_part1_opener_animations.py` | `o3` |
| part 1, 43 | E1.5 How do four maps become one? | `E1_part1_topic5_explore.gif` | `E1_part1_animations_exploration_and_door.py` | `explore` |
| part 1, 45 | E1.5 How do four maps become one? | `E1_part1_slide30_topic5_meet.gif` | `E1_part1_animations_exploration_and_door.py` | `meet` |
| part 1, 46 | E1.5 How do four maps become one? | `E1_part1_topic5_angle.png` | `E1_part1_pictures.py` | `angle` |
| part 1, 48 | E1.5 How do four maps become one? | `E1_part1_slide32_topic5_clique.png` | `E1_part1_pictures.py` | `clique` |
| part 1, 57 | E1.7 What if all of them learn at the same time? | `E1_part1_slide36_topic7_opener.gif` | `E1_part1_opener_animations.py` | `o4` |
| part 1, 61 | E1.7 What if all of them learn at the same time? | `E1_part1_topic7_door.gif` | `E1_part1_animations_exploration_and_door.py` | `door` |
| part 1, 64 | E1.7 What if all of them learn at the same time? | `E1_part1_topic7_strangers.gif` | `E1_part1_animations_exploration_and_door.py` | `strangers` |
| part 1, 71 | Exercise and wrap-up | `E1_part1_slide45_simulation_sim1.gif` | `E1_shared_webots_recordings_to_gif.py` | all |
| part 1, 98 | Go deeper | `E1_part1_G2_nets.png` | `E1_part1_pictures.py` | `nets` |
| part 1, 108 | Go deeper | `E1_part1_G6_fold.png` | `E1_part1_pictures.py` | `fold` |
| part 1, 115 | Go deeper | `E1_part1_G8_ellipses.png` | `E1_part1_pictures.py` | `ellipses` |
| part 1, 122 | Go deeper | `E1_part1_G10_partners.png` | `E1_part1_pictures.py` | `partners` |
| part 2, 1 |  | `E1_part2_title_picture.jpg` | `E1_part2_title_picture.py` | all |
| part 2, 3 | Opening | `E1_part2_opening_hall.png` | `E1_part2_animations_halls.py` | `hall` |
| part 2, 6 | E1.3 Who fetches which box? | `E1_part2_slide04_topic3_opener.gif` | `E1_part2_opener_animations.py` | `p1` |
| part 2, 10 | E1.3 Who fetches which box? | `E1_part2_slide07_topic3_match.gif` | `E1_part2_animations_2d.py` | `match` |
| part 2, 12 | E1.3 Who fetches which box? | `E1_part2_slide08_topic3_auction.gif` | `E1_part2_animations_2d.py` | `auction` |
| part 2, 15 | E1.3 Who fetches which box? | `E1_part2_slide11_topic3_routes.gif` | `E1_part2_animations_2d.py` | `routes` |
| part 2, 19 | E1.4 How do ten robots pass each other? | `E1_part2_slide13_topic4_opener.gif` | `E1_part2_opener_animations.py` | `p2` |
| part 2, 20 | E1.4 How do ten robots pass each other? | `E1_part2_slide14_topic4_conf.gif` | `E1_part2_animations_2d.py` | `conf` |
| part 2, 22 | E1.4 How do ten robots pass each other? | `E1_part2_slide16_topic4_space.gif` | `E1_part2_animations_2d.py` | `space` |
| part 2, 25 | E1.4 How do ten robots pass each other? | `E1_part2_slide18_topic4_prio.gif` | `E1_part2_animations_traffic_and_lifting.py` | `prio` |
| part 2, 29 | E1.4 How do ten robots pass each other? | `E1_part2_topic4_halls.gif` | `E1_part2_animations_halls.py` | `halls` |
| part 2, 32 | E1.4 How do ten robots pass each other? | `E1_part2_slide22_topic4_late.gif` | `E1_part2_animations_traffic_and_lifting.py` | `late` |
| part 2, 34 | E1.4 How do ten robots pass each other? | `E1_part2_topic4_manners.gif` | `E1_part2_animations_halls.py` | `manners` |
| part 2, 37 | E1.6 Who speaks with the lift? | `E1_part2_slide24_topic6_opener.gif` | `E1_part2_opener_animations.py` | `p3` |
| part 2, 41 | E1.6 Who speaks with the lift? | `E1_part2_slide26_topic6_base.gif` | `E1_part2_animations_traffic_and_lifting.py` | `base` |
| part 2, 49 | E1.6 Who speaks with the lift? | `E1_part2_slide30_topic6_lift.gif` | `E1_part2_animations_traffic_and_lifting.py` | `lift` |
| part 2, 55 | Exercise and wrap-up | `E1_part2_slide33_simulation_sim2.gif` | `E1_shared_webots_recordings_to_gif.py` | all |

Run a script without a part name to make everything in it. Run it with one or more part names to make only these, for example:

```
python3 E1/E1_part1_animations_2d.py two
```

## All files

| File | What it is | Needs the results of |
| --- | --- | --- |
| `E1_facts_and_sources.md` | Facts with their sources |  |
| `E1_panel_pictures.py` | Pictures of the control panels of both exercises (`E1_part1_exercise_panel_*.png`, `E1_part2_exercise_panel_*.png`). E2 and E3 use it, too |  |
| `E1_part1_animations_2d.py` | Pictures and animations | `E1_part1_numbers.py`, `E1_part1_mowing_team.py` |
| `E1_part1_animations_exploration_and_door.py` | Pictures and animations | `E1_part1_corridor_learning.py`, `E1_part1_exploration_simulation.py` |
| `E1_part1_animations_formations_ants_drones.py` | Pictures and animations | `E1_part1_numbers.py` |
| `E1_part1_book_figures.py` | Frames and charts for the book chapter | all pictures, animations and results of part 1 |
| `E1_part1_corridor_learning.json` | Results |  |
| `E1_part1_corridor_learning.py` | Simulation. Two robots, one narrow corridor with a niche: independent Q-learning, a joint learner, 200 trainings, partners that never met, many partners, a common rule (known to all, or only to A), a group |  |
| `E1_part1_deck.js` | Builds the PowerPoint file | `E1_part1_deck_slides_a.js`, `_b.js`, `_c.js` |
| `E1_part1_deck_slides_a.js` | Slides of the opening, E1.1 and E1.2, loaded by the deck script |  |
| `E1_part1_deck_slides_b.js` | Slides of E1.5, E1.7, the exercise and the end, loaded by the deck script |  |
| `E1_part1_deck_slides_c.js` | Slides “Go deeper”, loaded by the deck script |  |
| `E1_part1_drone_show.json` | Results |  |
| `E1_part1_equations.py` | Equations of part 1 in LaTeX, saved as pictures |  |
| `E1_part1_exercise_measured.json` | Results of the exercise in Webots, ten starts for each setting |  |
| `E1_part1_exploration_offices.json` | Results |  |
| `E1_part1_exploration_offices.py` | Simulation. The exploration in 40 random offices, with 1 to 12 robots | `E1_part1_exploration_simulation.py` |
| `E1_part1_exploration_simulation.json` | Results of the first edition, no longer used |  |
| `E1_part1_exploration_simulation.py` | Simulation. Robots explore an office by driving to frontiers; used by the animation and by the 40 offices |  |
| `E1_part1_flock_simulation.py` | Simulation. Prototype of the exercise with the same rules, without Webots; used by the animation of the flock |  |
| `E1_part1_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `E1_part1_measure_exercise.py` | Runs the Webots exercise with ten starts for each setting (hidden, with `tools/run_exercise.py`) |  |
| `E1_part1_mowing_team.json` | Results |  |
| `E1_part1_mowing_team.py` | Simulation. Ten robots mow a field, with a boss or without one; every message is calculated, 300 runs for each case |  |
| `E1_part1_numbers.json` | Results |  |
| `E1_part1_numbers.py` | Calculates the other numbers for charts and text of part 1 |  |
| `E1_part1_opener_animations.py` | Title picture, animations of the topic openers |  |
| `E1_part1_pictures.py` | Pictures | `E1_part1_corridor_learning.py` |
| `E1_part1_title_picture.py` | Title picture | `E1_part1_animations_formations_ants_drones.py` |
| `E1_part2_animations_2d.py` | Pictures and animations: assignment, auction, routes, conflicts, cells and time |  |
| `E1_part2_animations_halls.py` | Pictures and animations: the hall from above, three halls, push and make room | `E1_part2_ten_robots.py`, `E1_part2_paths.py` |
| `E1_part2_animations_traffic_and_lifting.py` | Animations: corridor, late robot, base and horizon, lift. The part `jam` belongs to the first edition |  |
| `E1_part2_book_figures.py` | Frames and charts for the book chapter | all pictures, animations and results of part 2 |
| `E1_part2_check_slide_code.py` | Takes every program out of the slide files and tests it. Needs the schema files of VDA 5050 as an argument |  |
| `E1_part2_deck.js` | Builds the PowerPoint file. It adds up the minutes in the notes and stops if a line of a program is too long | `E1_part2_deck_slides_a.js`, `_b.js`, `_c.js`, all results of part 2 |
| `E1_part2_deck_slides_a.js` | Slides of the opening, E1.3 and E1.4, loaded by the deck script |  |
| `E1_part2_deck_slides_b.js` | Slides of E1.6, the exercise and the end, loaded by the deck script |  |
| `E1_part2_deck_slides_c.js` | Slides “Go deeper”, loaded by the deck script |  |
| `E1_part2_equations.py` | Equations of part 2 in LaTeX, saved as pictures |  |
| `E1_part2_exercise_measured.json` | Results of the exercise in Webots, 20 settings, each compared with the same program without Webots |  |
| `E1_part2_make_webots_world.py` | Writes the world of the Webots exercise |  |
| `E1_part2_measure_exercise.py` | Runs 20 settings of the Webots exercise (hidden, with `tools/run_exercise.py`) and compares them with the same program without Webots |  |
| `E1_part2_numbers.json` | Results |  |
| `E1_part2_numbers.py` | Calculates the numbers for assignment, auctions, lift, chargers and lost messages |  |
| `E1_part2_opener_animations.py` | Title picture, animations of the topic openers |  |
| `E1_part2_paths.json` | Results |  |
| `E1_part2_paths.py` | Simulation. Order of planning, conflict-based search, push and make room, late robots, in the hall of the exercise. The argument `late` repeats only the late robots | `E1_part2_ten_robots.py` |
| `E1_part2_second_road.json` | Results |  |
| `E1_part2_second_road.py` | Simulation. A second road behind the packing tables, 100 random lists of orders | `E1_part2_ten_robots.py` |
| `E1_part2_signs.json` | Results |  |
| `E1_part2_signs.py` | One-way signs: complete, and with the gap of the exercise. Shortest ring, 1,000 lists of orders for each setting, who waits for whom | `E1_part2_ten_robots.py` |
| `E1_part2_ten_robots.json` | Results |  |
| `E1_part2_ten_robots.py` | Simulation. Ten robots and forty boxes, 200 random lists of orders for each traffic rule and each way to give out the jobs |  |
| `E1_part2_title_picture.py` | Title picture |  |
| `E1_part2_warehouse_many_starts.json` | Results |  |
| `E1_part2_warehouse_many_starts.py` | Simulation. Every setting of the exercise with 100 random lists of orders | `E1_part2_ten_robots.py` |
| `E1_shared_equations.py` | Equations of the first edition. Part 1 still uses `cons` and `frame` from here, part 2 uses nothing |  |
| `E1_shared_webots_recordings_to_gif.py` | Webots recording to animation |  |
