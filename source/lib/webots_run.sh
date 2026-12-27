#!/bin/bash
# webots_run.sh world.wbt : runs a copy of one Webots world hidden and prints what the controller prints. T = seconds until it is stopped
# (only one Webots at a time on this computer: it waits in the queue of tools/run_exercise.py)
exec python3 "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/wb.py" run "$1" --t "${T:-90}"
