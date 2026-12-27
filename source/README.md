# Introduction to Robotics: the code

The programs behind the lectures: slides, pictures, animations, equations, simulations, learning experiments, and the exercises.

**You only want to do the exercises?** Go to [webots_exercises](webots_exercises) and run `python3 start.py`. You need nothing else from this folder.

**You look for the code of one figure?** Open `FIGURE_INDEX.html` in a browser. It shows every picture and animation with its lecture, its slides, the script that made it and the command that makes it again. `FIGURE_INDEX.csv` is the same table for a spreadsheet.

## Two similar numbers

**`A2_1` with a line below is part 1 of lecture A2** (a deck and a chapter). **`A2.1` with a dot is topic 1 of lecture A2.** Topic A2.4, for example, is in the deck `A2_2`. `A2.G1` is the first "Go deeper" item of lecture A2.

## Where is what

| Folder | Content |
| --- | --- |
| `A0` to `E8` | One folder for each lecture: the deck scripts (`*_deck.js`), the figure scripts, the calculations behind the numbers, and a `README.md` |
| `<lecture>/intermediate` | Results of long calculations and trainings, so that you do not have to repeat them |
| `lib` | Helpers for all lectures: 2D drawing (`cv.py`, `canvas2d.py`), 3D robots with MuJoCo (`mjr.py`, `scene3d.py`, `room.py`), animations (`gif.py`), equations (`eq.py`), slides (`deck.js`, `head.js`), the references (`references.json`, `references.d`) |
| `webots_exercises` | The exercises, the start page (`start.py`) and the control panel (`_panel`) |
| `Book` | Scripts for figures that only the book has |
| `tools` | Checks, tests, and the tools below |
| `pictures`, `animations`, `equations`, `decks` | Results. They are not in the repository |

## Getting started

Install the programs as described in [INSTALL.md](../INSTALL.md), last part. Then you need the pictures. They are inside the finished decks, so download the decks (page "Releases") and take them out:

```
python3 tools/extract_pictures_from_decks.py FOLDER_WITH_THE_DECKS
```

Now you can change a slide and build its deck again, in a few seconds:

```
node A2/A2_part2_deck.js                         # writes decks/A2_2_Making_It_Move.pptx
.venv/bin/python tools/check_deck.py decks/A2_2_Making_It_Move.pptx
```

or change a figure and make it again. The index names the command:

```
.venv/bin/python A2/A2_part2_animations_2d.py swing
```

Every script can be started from any folder. 3D figures need the robot models (`bash tools/download_models.sh`, about 2.6 GB).

## Which tool does what

| Tool | What it does |
| --- | --- |
| `tools/check_deck.py` | Text that leaves its box or the slide, missing notes, missing descriptions of pictures |
| `tools/render.sh` | Pictures of all slides of a deck, made with LibreOffice |
| `tools/test_panels.py` | Runs an exercise and its control panel without a window and checks both |
| `tools/test_start.py` | Tests the start page |
| `tools/run_exercise.py` | Runs a Webots exercise without a window, with other values if you like |
| `tools/refs_tex.js` | Makes the list of sources of the book from the references |
| `tools/build_decks.py` | Builds the slides of all lectures, or of those that you name. Needed after a change in `lib` |
| `tools/pack_exercises.py` | Packs every exercise into its own zip file, for the page "Releases" |
| `tools/lecture_table.py` | Makes the list of lectures and the plan of the visits in the front page |
| `tools/readme_pictures.py` | Makes the pictures of the front page, in `docs/readme` |
| `tools/living_table.py` | Makes the tables of the book page "What grows old, and when to look again" from `lib/living.json`. With `--check` it also finds sections that do not exist any more |
| `tools/figure_index.py` | Makes the figure index and the table of the pictures in the decks |

## How to visit a lecture again

Most of the course does not grow old. `lib/living.json` names the sections that do, and how often somebody should look: twice a year, once a year, every two years, or every five years. Slide 9 of lecture A1 and the last pages of the book show the same list.

1. Open the sections in `book/chapters/<lecture>.tex` and in `<lecture>_deck.js`. The numbers are the same.
2. Open the source of each fact. Change the fact and its date in all places: slides, notes, chapter, exercise, `<lecture>_facts_and_sources.md`, and the date in `lib/references.d`.
3. Build the deck and the chapter, then run `tools/check_deck.py`. If the exercise has changed, run `tools/test_panels.py`, too.

## What you should know before you run something

- We work on macOS with Apple silicon. Other systems are not tested.
- Long trainings and searches gave their results once; they are in the `intermediate` folders. A new run gives similar numbers, not the same.
- The last step of a few old pictures, a cut or a camera position, was not saved. The index says "No script found" there.
- Numbers on the slides come from the scripts with `numbers`, `simulation` or `webots` in their names, and the results are stored beside them.

## Work of other people

- Robots in the figures: [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie), with one licence file for each robot, and [TurtleBot3](https://github.com/ROBOTIS-GIT/turtlebot3) (Apache License 2.0). They are downloaded, not included. The exercise `A1_first_loop` contains a changed TurtleBot3 Burger with its licence.
- Object detector: [YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) (Apache License 2.0). Downloaded, not included.
- `lib/apply_theme.js` has the Apache License 2.0, see `lib/apply_theme_LICENSE.txt`.
- Symbols on the slides come from the package react-icons.
