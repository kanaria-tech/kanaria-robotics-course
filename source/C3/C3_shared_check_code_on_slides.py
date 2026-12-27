"""Runs the programs of the slides and chapters of C3 and calculates the answers again: part 1, then part 2"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
bad = [n for n in (1, 2) if subprocess.call([sys.executable, f'{HERE}/C3_part{n}_check_code_on_slides.py'], stdin=subprocess.DEVNULL)]
sys.exit(f'stopped with an error: part {bad}' if bad else 0)
