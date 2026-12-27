#!/bin/bash
# codex_audit_exercise.sh A2_1_drawing_arm : independent audit of one exercise by Codex. Run test_panels.py first, it makes the pictures.
# Result: work/audits/ex_A2_1_drawing_arm_codex.md. Takes 5 to 15 minutes, so run it in the background.
set -e
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
X=$1; [ -n "$X" ] && [ -d "source/webots_exercises/$X" ] || { echo "no exercise '$X'"; exit 1; }
D=$(echo "$X" | grep -oE "^[A-E][0-9](_[12])?(_|$)" | sed 's/_$//'); L=${D%%_*}
[ -f "book/chapters/$D.tex" ] || { echo "no chapter $D"; exit 1; }
O=work/audits/ex_$X
sed -e "s#{EXERCISE}#$X#g" -e "s#{DECK}#$D#g" -e "s#{LECTURE}#$L#g" work/codex_audit_exercise_prompt.md > "${O}_prompt.md"
"$HOME/.local/bin/codex" exec --sandbox read-only --skip-git-repo-check -C "$PWD" -o "${O}_codex.md" - < "${O}_prompt.md" > "${O}_codex.log" 2>&1
echo "${O}_codex.md"
