# Installation

- [For students: the exercises](#for-students-the-exercises), about 15 minutes, no account, no other packages
- [For teachers: slides and book](#for-teachers-slides-and-book)
- [For people who want to change the course](#for-people-who-want-to-change-the-course)

## For students: the exercises

**1. Python 3**, version 3.8 or newer: https://www.python.org. On Windows, tick the box "Add python.exe to PATH" in the installer.
You do not need any other package.

**2. Webots R2027a**: https://cyberbotics.com. It is free and open source. The exercises were made and measured with this version.
Three exercises (A0, D0 and D5) need only Python, so you can start with them before Webots is installed.

**3. The exercises**: download this repository (green button "Code", then "Download ZIP") and unpack it to a folder in which you can write. You want only one exercise? The page "Releases" has a zip file for each one, for example `A3_1_blind_spots.zip`.

**4. Start.** Open a terminal in the folder `source/webots_exercises`:

| | |
| --- | --- |
| macOS, Linux | `python3 start.py` |
| Windows | `py start.py` |

A page opens in your browser. At the top it says whether Python and Webots were found, and what to do if not. Choose an exercise and press **Open**.
Webots opens, and a moment later the control panel of the exercise opens in your browser.

Other ways to start:

```
python3 start.py --check        only checks the computer
python3 start.py B1_1           starts one exercise without the page
```

or in Webots: File > Open World, then the `.wbt` file in the folder `worlds` of the exercise.

The exercises need no internet, and they send nothing to anybody. Webots itself may offer to send technical data to its makers. You can switch this off in its preferences.

### If something does not work

| What you see | What helps |
| --- | --- |
| "command not found: python3" | Install Python (step 1), then open a new terminal. On Windows use `py` |
| The page does not open | Copy the address from the terminal (`http://127.0.0.1:...`) into your browser. Leave the terminal open |
| The page does not find Webots | Install it in the usual place, or set the variable `WEBOTS_HOME` to its folder and start again |
| Webots shows an error about Python | Open the preferences of Webots, tab General, field "Python command", and write the full path of your Python program there |
| The control panel does not open | Copy the address behind "Control panel:" from the console at the bottom of Webots |
| The robot does not move | Press play in Webots, or **Run** in the control panel. Read the console: a mistake in a program is printed in red, with its line |
| macOS does not want to open Webots | Open System Settings > Privacy & Security and allow it there |
| macOS: Webots closes while it starts | We saw this when the mouse was at the right or the lower edge of the screen. Move it to the middle and start again |
| Your numbers are a little different from ours | This is normal on another computer |

## For teachers: slides and book

Download the slides (`.pptx`) and the book (`.pdf`) from the page "Releases".

- **PowerPoint** shows everything, also the animations. In **LibreOffice Impress** the slides work too; the font Carlito replaces Calibri. In a PDF you see the first picture of each animation.
- **Notes:** every slide has notes: times, questions for the class, answers, sources. Use the presenter view.
- **Links:** a small violet label at the bottom of a slide jumps to its "Go deeper" slides, and there is a way back.
- You want to change a slide only for your class? Change your copy of the `.pptx`. You want to change it for everybody? Change the script that builds it, see below.

## For people who want to change the course

The slides are built by JavaScript programs, the figures by Python programs and the book by LaTeX. This was done and tested on macOS (Apple silicon).

```
brew install node python@3.13 ffmpeg poppler cairo
brew install --cask font-carlito libreoffice

cd source
npm install
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
bash tools/download_models.sh            # robot models of other people, about 2.6 GB, needed for 3D figures
```

For the book you also need XeLaTeX from TeX Live 2022 or newer. The fonts of the book are in `book/fonts`.

```
cd source && node A1/A1_deck.js                      # builds the slides of A1 into source/decks
.venv/bin/python tools/check_deck.py decks/A1_What_a_Robot_Is.pptx
cd .. && book/build.sh chapter A1                    # one chapter
book/build.sh                                        # the whole book, about 3 minutes
```

On a Mac the picture programs must find cairo: `export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib`.

Pictures and animations are results, so they are not in the repository. But they are inside the finished slides. Download the slides from the page "Releases" and take the pictures out, before you build:

```
cd source && python3 tools/extract_pictures_from_decks.py FOLDER_WITH_THE_DECKS
```

Read [docs/HOWTO.md](docs/HOWTO.md) for the rest: names, checks, tests of the exercises, references.
