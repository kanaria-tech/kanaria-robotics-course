#!/usr/bin/env python3
"""Packs every exercise into its own zip file, for the page "Releases". The slides name these files.

    python3 source/tools/pack_exercises.py FOLDER        writes FOLDER/<exercise>.zip and FOLDER/all_exercises.zip

Only files that are saved in git go into a zip, so no results of your own runs are in it."""

import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLACE = "source/webots_exercises"


def pack(target, *names):
    subprocess.run(["git", "archive", "--format=zip", "-9", "-o", str(target), f"HEAD:{PLACE}", *names], cwd=ROOT, check=True)
    with zipfile.ZipFile(target) as z:
        return sum(not n.endswith("/") for n in z.namelist())


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    listed = subprocess.run(["git", "ls-tree", "-d", "--name-only", f"HEAD:{PLACE}"], cwd=ROOT, check=True, capture_output=True, text=True).stdout.split()
    exercises = [n for n in listed if n[0] != "_"]
    for name in exercises:
        pack(out / f"{name}.zip", name, "LICENSE.txt")
    files = pack(out / "all_exercises.zip")
    size = sum(f.stat().st_size for f in out.glob("*.zip")) / 1e6
    print(f"{len(exercises)} exercises and all_exercises.zip ({files} files), together {size:.1f} MB in {out}")


if __name__ == "__main__":
    main()
