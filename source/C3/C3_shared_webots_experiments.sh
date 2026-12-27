#!/bin/bash
# Runs an exercise of C3 in a hidden Webots, once for every setting, and prints the results.
#   C3/C3_shared_webots_experiments.sh 1 "F=277.1" "F=277.1 USE_ANGLE=True"     1: C3_1_find_the_dock
#   C3/C3_shared_webots_experiments.sh 2 "USE_BEACONS=True"                     2: C3_2_how_sure
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit
if [ "$1" = 1 ]; then exercise=C3_1_find_the_dock; until='DOCKED|Not docked|Traceback'; else exercise=C3_2_how_sure; until='The truth was|Traceback'; fi
shift
for setting in "$@"; do
  values=()
  for value in $setting; do values+=(--set "$value"); done
  echo "## $setting"
  python3 tools/run_exercise.py "$exercise" --until "$until" --seconds 280 "${values[@]}" | grep -v -e INFO -e "Control panel"
done
