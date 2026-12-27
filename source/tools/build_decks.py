#!/usr/bin/env python3
"""Builds the slides of all lectures, two decks at a time.

    python3 source/tools/build_decks.py                 every deck
    python3 source/tools/build_decks.py C3 D6           all decks of these lectures
    python3 source/tools/build_decks.py --not E1 E2     every deck except those of these lectures

After a change in source/lib (course map, living table, list of sources) every deck has to be built again."""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]


def build(script):
    """Runs one deck script and returns (script, worked, last lines of its messages)."""
    run = subprocess.run(['node', str(script.relative_to(SOURCE))], cwd=SOURCE, capture_output=True, text=True)
    return script, run.returncode == 0, ' '.join((run.stdout + run.stderr).strip().split('\n')[-2:])


def main():
    names = sys.argv[1:]
    leave_out = names[:1] == ['--not']
    names = set(names[1:] if leave_out else names)
    scripts = sorted(f for f in SOURCE.glob('[A-E][0-9]/*_deck.js') if ' ' not in f.name)
    if names:
        scripts = [f for f in scripts if (f.parent.name in names) != leave_out]
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(build, scripts))
    for script, worked, message in results:
        if not worked:
            print('FAILED', script.name, message)
    good = sum(worked for _, worked, _ in results)
    print(f'{good} of {len(results)} decks built')
    return good < len(results)


if __name__ == '__main__':
    sys.exit(main())
