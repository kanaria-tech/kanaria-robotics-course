#!/usr/bin/env python3
"""Copies the control panel into the exercises, and checks that all copies are the same.

    python3 copy_panel.py                      every exercise that has a panel gets the present version
    python3 copy_panel.py C3_2_how_sure        only this one (several names are possible)
    python3 copy_panel.py --check              changes nothing; tells what is different or missing (exit code 1), also if the
                                               delivered values in panel_setup.py are not the ones of the program
    python3 copy_panel.py --new E5_which_weed  first step of a conversion: puts the files in and writes a draft of
                                               panel_setup.py from the constants and from the table in the README
    ... --new E1_1_flock_with_bad_radio judge  the same, if the exercise has several controllers

The master copy is this folder. Only panel_setup.py belongs to the exercise.
An exercise without the folder worlds needs no Webots. It also gets start.py and controller.py from the folder without_webots.
"""
import argparse
import ast
import json
import os
import re
import sys
from math import floor, log10
from pathlib import Path

MASTER = Path(__file__).resolve().parent
EXERCISES = MASTER.parent
COURSE = EXERCISES.parent / "lib" / "course.json"
PAGE = Path("plugins/robot_windows/course_panel/course_panel.html")


def fill_footer():
    """Author, school and email in the footer of the page come from source/lib/course.json."""
    c = json.loads(COURSE.read_text(encoding="utf-8"))
    footer = {"author": c["author"], "school": c["school"], "email": c["footerEmail"], "course": c["course"]}
    page = MASTER / "course_panel" / "course_panel.html"
    old = page.read_text(encoding="utf-8")
    new, n = re.subn(r"(?m)^const COURSE = .*?;(?=  //)", lambda m: "const COURSE = " + json.dumps(footer, ensure_ascii=False) + ";", old)
    if n != 1:
        sys.exit("course_panel.html: the line 'const COURSE = ...;  // ...' was not found")
    return page, old, new


def controllers_with_panel(exercise):
    """Controller folders whose programs use the panel."""
    found = []
    for folder in sorted((exercise / "controllers").glob("*/")):
        programs = [p for p in folder.glob("*.py") if p.name != "panel.py"]
        if (folder / "panel.py").exists() or any(
                re.search(r"(?m)^\s*(from|import) panel(_setup)?\b", p.read_text(encoding="utf-8")) for p in programs):
            found.append(folder)
    return found


def exercises(names):
    every = [e for e in sorted(EXERCISES.iterdir()) if e.is_dir() and not e.name.startswith(("_", "."))]
    unknown = set(names) - {e.name for e in every}
    if unknown:
        sys.exit("No such exercise: " + ", ".join(sorted(unknown)))
    return [e for e in every if not names or e.name in names]


def copies(exercise):
    """(master text, place in the exercise) for every file that has to be there."""
    page = (MASTER / "course_panel" / "course_panel.html").read_bytes()
    program = (MASTER / "panel.py").read_bytes()
    found = [(page, exercise / PAGE)] + [(program, c / "panel.py") for c in controllers_with_panel(exercise)]
    if not (exercise / "worlds").exists():
        alone = MASTER / "without_webots"
        found += [((alone / "start.py").read_bytes(), exercise / "start.py")]
        found += [((alone / "controller.py").read_bytes(), c / "controller.py") for c in controllers_with_panel(exercise)]
    return found


def constants(path):
    """The constants at the top of a program, read without running it. (The same as constants_of in panel.py.)"""
    found = {}
    for part in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(part, ast.Assign) and len(part.targets) == 1 and isinstance(part.targets[0], ast.Name):
            try:
                found[part.targets[0].id] = ast.literal_eval(part.value)
            except (ValueError, TypeError):
                pass
    return found


def delivered_values(setup):
    """(names of the parameters, delivered={...}) of a panel_setup.py. None: it does not say what was delivered."""
    names, delivered = [], None
    for part in ast.walk(ast.parse(setup.read_text(encoding="utf-8"))):
        if isinstance(part, ast.Call) and isinstance(part.func, ast.Name):
            if part.func.id in ("Number", "Numbers", "Switch", "Choice", "Several") and part.args and isinstance(part.args[0], ast.Constant):
                names.append(part.args[0].value)
            for k in part.keywords if part.func.id == "Panel" else ():
                if k.arg == "delivered":
                    try:
                        delivered = ast.literal_eval(k.value)
                    except ValueError:
                        raise SystemExit(f"{setup.relative_to(EXERCISES)}: write the values of delivered={{...}} out, without other names") from None
    return names, delivered


def wrong_values(setup):
    """The buttons of the experiments use the delivered values. They must be the ones that the program really has."""
    where, folder = setup.relative_to(EXERCISES), setup.parent
    names, delivered = delivered_values(setup)
    if not names:
        return []
    if delivered is None:
        return [f"{where}: no delivered={{...}}, so the buttons take what they do not name from the program, also if a student has changed it"]
    program = folder / f"{folder.name}.py"
    calls = [c for c in ast.walk(ast.parse(program.read_text(encoding="utf-8"))) if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == "use"]
    real = {}
    for other in [program] + [folder / a.value for c in calls for a in c.args if isinstance(a, ast.Constant)]:
        real = {**constants(other), **real}
    return [f"{where}: {n} is delivered with {delivered.get(n, 'nothing')!r}, but the program has {real.get(n, 'nothing')!r}"
            for n in sorted(set(names) | set(delivered)) if n not in delivered or n not in real or repr(delivered[n]) != repr(real[n])]


def problems(exercise):
    found = []
    for text, place in copies(exercise):
        if not place.exists():
            found.append(f"missing: {place.relative_to(EXERCISES)}")
        elif place.read_bytes() != text:
            found.append(f"different from the master copy: {place.relative_to(EXERCISES)}")
    setups = sorted((exercise / "controllers").glob("*/panel_setup.py"))
    if not setups:
        found.append(f"{exercise.name}: no panel_setup.py")
    for setup in setups:
        found += wrong_values(setup)
    for world in sorted((exercise / "worlds").glob("*.wbt")):
        if not re.search(r"(?m)^\s*supervisor TRUE", world.read_text(encoding="utf-8")):
            found.append(f"{exercise.name}/worlds/{world.name}: no robot with 'supervisor TRUE', so the page cannot restart the simulation")
        if len(re.findall(r'(?m)^\s*window "course_panel"', world.read_text(encoding="utf-8"))) != 1:
            found.append(f"{exercise.name}/worlds/{world.name}: the robot with the panel needs the line  window \"course_panel\"")
    for stray in ("panel_results.json",):
        if (exercise / stray).exists():
            found.append(f"{exercise.name}/{stray}: results of a run, delete the file before the release")
    return found


# ------------------------------------------------------------------ the draft for a new exercise
def nice(x):
    """The next number of the kind 1, 2, 5, 10, 20, 50 ..."""
    size = 10 ** floor(log10(x))
    return round(next(k for k in (1, 2, 5, 10) if k * size >= x * 0.999) * size, 9)


def draft_parameter(name, value, comment):
    words = re.sub(r"^[a-z]", lambda m: m.group().upper(), comment.split(". ")[0].strip()) or name.replace("_", " ").capitalize()
    label, quoted = json.dumps(words, ensure_ascii=False), re.findall(r'"([^"]*)"', comment)
    if isinstance(value, bool):
        return f'Switch("{name}", {label})'
    if isinstance(value, (int, float)):
        whole = isinstance(value, int)
        high = nice(max(3 * abs(value), 5 if whole else 1))
        return f'Number("{name}", {label}, {-high if value < 0 else 0}, {high}, step={max(1, nice(high / 100)) if whole else nice(high / 100)}, unit="")'
    if isinstance(value, str):
        return f'Choice("{name}", {label}, {json.dumps(list(dict.fromkeys([value] + quoted)), ensure_ascii=False)})'
    if isinstance(value, list):
        return f'Several("{name}", {label}, {json.dumps(list(dict.fromkeys(value + quoted)), ensure_ascii=False)})'
    if isinstance(value, tuple) and value and all(type(v) in (int, float) for v in value):
        parts = ", ".join(f'("?", {-nice(3 * -v) if v < 0 else 0}, {nice(3 * abs(v) or 1)}, {1 if isinstance(v, int) else 0.1})' for v in value)
        return f'Numbers("{name}", {label}, parts=[{parts}])'
    return f'Number("{name}", {label}, 0.0, 10.0, step=0.1, off="off")' if value is None else f"# TODO {name} = {value!r}"


def draft_runs(change):
    """`KD = 1`, then `KD = 3` becomes two runs."""
    runs = [{}]
    for name, value in re.findall(r'\b([A-Z][A-Z0-9_]+) = (\[[^\]]*\]|\([^)]*\)|"[^"]*"|[^`,;|\s]+)', change):
        if name in runs[-1]:
            runs.append(dict(runs[-1]))
        runs[-1][name] = value
    texts = ["{" + ", ".join(f'"{n}": {v}' for n, v in r.items()) + "}" for r in runs]
    return texts[0] if len(texts) == 1 else "[" + ", ".join(texts) + "]"


def draft_experiments(readme):
    """The rows of the first table that begins with "No." (or with an empty field and "Change")."""
    rows, found = readme.splitlines(), []
    start = next((i for i, row in enumerate(rows) if re.match(r"\|\s*(No\.?\s*\||\|\s*Change)", row)), len(rows))
    for row in rows[start + 2:]:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if not row.startswith("|") or len(cells) < 3:
            break
        if len(cells) > 3:                               # tables with room for the answer of the student have no question
            cells[2] = "What do you expect?"
        found.append(f'''        # README, {cells[0]}: {cells[1]}
        Experiment("TODO title {cells[0]}", {json.dumps(cells[2], ensure_ascii=False)},
                   {draft_runs(cells[1])}, answers=["TODO", "TODO"]),''')
    return found


def draft(exercise, controller):
    source = (controller / f"{controller.name}.py").read_text(encoding="utf-8")
    parameters, delivered = [], []
    for part in ast.parse(source).body:
        if isinstance(part, ast.Assign) and isinstance(part.targets[0], ast.Name) and re.fullmatch(r"[A-Z][A-Z0-9_]*", part.targets[0].id):
            try:
                value = ast.literal_eval(part.value)
            except ValueError:
                continue
            row = source.splitlines()[part.lineno - 1]
            parameters.append(draft_parameter(part.targets[0].id, value, row.partition("#")[2].strip()))
            if not parameters[-1].startswith("#"):
                delivered.append(f'"{part.targets[0].id}": {value!r}')
    readme = (exercise / "README.md").read_text(encoding="utf-8")
    title = re.sub(r"^.*?:\s*", "", re.sub(r"\s*\(lecture [^)]*\)", "", readme.splitlines()[0]).lstrip("# ")) or exercise.name
    experiments = draft_experiments(readme)
    nl = "\n"
    return f'''"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Numbers, Panel, Plot, Several, Switch, Track, Value

panel = Panel(
    lecture="{exercise.name[0]}{exercise.name[1]}{', part ' + exercise.name[3] if exercise.name[3:4].isdigit() else ''}",
    title={json.dumps(title, ensure_ascii=False)},
    text="TODO: two or three short sentences: what is this, and what is my job?",
    delivered={{{", ".join(delivered)}}},
    parameters=[
{nl.join("        " + p + ("," if not p.startswith("#") else "") for p in parameters)}
    ],
    experiments=[
{nl.join(experiments)}
    ],
    live=[Value("TODO", "TODO", "m", 2)],
    plots=[Plot("TODO", ["TODO"], unit="m")],
    results=[Value("time", "Time", "s", 1)],
)
'''


def new(exercise, controller):
    folders = [c for c in sorted((exercise / "controllers").glob("*/")) if (c / f"{c.name}.py").exists()]
    if controller:
        folders = [c for c in folders if c.name == controller]
    if len(folders) != 1:
        sys.exit(f"Which controller? {', '.join(c.name for c in sorted((exercise / 'controllers').glob('*/')))}")
    setup = folders[0] / "panel_setup.py"
    if setup.exists():
        sys.exit(f"{setup} exists already")
    setup.write_text(draft(exercise, folders[0]), encoding="utf-8")
    print(f"Draft written: {setup.relative_to(EXERCISES)}. Now follow the checklist in _panel/README.md.")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("names", nargs="*", help="exercises; without a name: all that have a panel")
    a.add_argument("--check", action="store_true")
    a.add_argument("--new", action="store_true")
    z = a.parse_args()
    if z.new:
        new(exercises(z.names[:1])[0] if z.names else a.error("--new needs an exercise"), z.names[1] if len(z.names) > 1 else None)
        z.names = z.names[:1]
    page, old, filled = fill_footer()
    if old != filled:
        if z.check:
            print("different from course.json: the footer of the master page")
        else:
            page.write_text(filled, encoding="utf-8")
    chosen = [e for e in exercises(z.names) if controllers_with_panel(e)]
    if z.check:
        found = [p for e in chosen for p in problems(e)]
        print("\n".join(found) if found else f"{len(chosen)} exercises have the panel. All copies are identical with the master copy.")
        sys.exit(1 if found or old != filled else 0)
    for e in chosen:
        for text, place in copies(e):
            if not place.exists() or place.read_bytes() != text:
                place.parent.mkdir(parents=True, exist_ok=True)
                half = place.with_name(place.name + ".new")
                half.write_bytes(text)
                os.replace(half, place)                  # in one step: a test that is running never sees half a file
                print("copied:", place.relative_to(EXERCISES))
    print(f"{len(chosen)} exercises have the panel.")


if __name__ == "__main__":
    main()
