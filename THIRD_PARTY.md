# Work of other people

The slides, the book, the programs, the figures and the exercises were made for this course. This page lists what comes from other people, and under which licence. If something is missing or wrong, please write to us; we will correct it.

## Files in this repository

| What | Where | Made by | Licence |
| --- | --- | --- | --- |
| Model of the TurtleBot3 Burger, changed by us | `source/webots_exercises/A1_first_loop/protos` | ROBOTIS, Cyberbotics | Apache License 2.0, text beside the model |
| STIX Two Text, STIX Two Math, Fira Sans, Fira Mono | `book/fonts` | see `book/fonts/OFL.txt` | SIL Open Font License 1.1 |
| `apply_theme.js` | `source/lib` | see `source/lib/apply_theme_LICENSE.txt` | Apache License 2.0 |

All other models, worlds and textures of the exercises are our own. The exercises use no model and no texture of the Webots library, because many of those files may be used only with Webots.

## In the slides and in the book

**Robots in the pictures.** We rendered them from models of the [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) (collected by Google DeepMind). Each model has the licence of its maker:

| Robot | Model from | Licence |
| --- | --- | --- |
| UR5e | Universal Robots; ROS Industrial Consortium | BSD 3-Clause |
| Panda | Franka | Apache License 2.0 |
| G1, Go2 | Unitree | BSD 3-Clause |
| ANYmal C | ANYbotics | BSD 3-Clause |
| X2 | Skydio | Apache License 2.0 |
| TIAGo | PAL Robotics | Apache License 2.0 |
| Shadow Hand | Shadow Robot Company | Apache License 2.0 |
| 2F-85 | Robotiq; ROS-Industrial | BSD 2-Clause |
| Stretch 3 | Hello Robot | Apache License 2.0 |
| Spot | Boston Dynamics; Clearpath Robotics | BSD 3-Clause |
| ALOHA | Trossen Robotics | BSD 3-Clause |
| SO-101 | RobotStudio | Apache License 2.0 |
| TurtleBot3 Burger | ROBOTIS | Apache License 2.0 |

The models are not in this repository; `source/tools/download_models.sh` downloads them. A robot in a picture is an example. It is not a recommendation, and the makers have no part in this course.

**Photo.** The rover Sojourner in lecture A1: NASA/JPL, [PIA01551](https://photojournal.jpl.nasa.gov/catalog/PIA01551).

**Cover of the book.** The painting was made for this book with Codex (OpenAI) after our description, enlarged with [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (BSD 3-Clause), and finished with our own programs in `source/cover`. The orange of drones in the sky is drawn by our own program. We gave it no photo and no picture of another artist.

**Symbols.** They come from the package [react-icons](https://github.com/react-icons/react-icons), and we changed their colours:

| Set | Licence |
| --- | --- |
| [Material Design icons](https://github.com/google/material-design-icons), Google | Apache License 2.0 |
| [Tabler Icons](https://github.com/tabler/tabler-icons) | MIT |
| [Font Awesome 6 Free](https://fontawesome.com) (lecture A1) | CC BY 4.0 |
| [game-icons.net](https://game-icons.net) (lecture A1): Joystick and Towel by Delapouite, Scalpel by Lorc | CC BY 3.0 |

**Networks and data that we used for measurements.** Only our own results are here, not the networks:

| What | Where we used it | Licence |
| --- | --- | --- |
| [YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) nano, tiny and s, Megvii | C3, D4 | Apache License 2.0 |
| OWLv2 (`google/owlv2-base-patch16-ensemble`) and SAM 2.1 (`facebook/sam2.1-hiera-tiny`) | D1 | Apache License 2.0 |
| VitTrack (`object_tracking_vittrack_2023sep`), [OpenCV Zoo](https://github.com/opencv/opencv_zoo) | C3 | Apache License 2.0 |
| Handwritten digits, Alpaydin and Kaynak (1998), [UCI](https://doi.org/10.24432/C50P49) | D4 | CC BY 4.0 |

**Facts, numbers and ideas** from papers, standards and web pages are cited where they are used, and listed at the end of each lecture and chapter. We drew all charts ourselves. No page, table or figure of a standard is copied.

## Programs that you install

Webots (Cyberbotics) and MuJoCo (Google DeepMind) have the Apache License 2.0. The packages in `source/requirements.txt` and `source/package.json` have their own licences. None of them is part of this repository.

## Names

Names of companies, robots and programs belong to their owners. We use them only to say what we mean.
