"""Pictures of the control panel of the exercise E2_after_you. They must not answer the question of experiment 1:
the chosen answer is a usual wrong one (3), and the picture of the run is taken before the first person is reached.

    .venv/bin/python E2/E2_panel_pictures.py      -> pictures/E2_exercise_panel_first.png, E2_exercise_panel_run.png"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'E1'))
from E1_panel_pictures import take  # noqa: E402

take('E2_after_you', 'E2', 0, 0, "live.state === 'running' && live.time > 4 && live.time < 5", answer=2)
