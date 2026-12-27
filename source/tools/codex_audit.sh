#!/bin/bash
# codex_audit.sh A3_1 : independent audit of one lecture (deck and chapter) by Codex. Build and render the deck first.
# codex_audit.sh A3_1 2 : second audit, only mistakes and contradictions; needs a rendered PDF in work/render, draws the slides itself.
# Result: work/audits/A3_1_codex.md or A3_1_round2_codex.md. Takes 10 to 25 minutes, so run it in the background.
set -e
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
D=$1; L=${D%%_*}; P=${D#*_}; T=work/codex_audit_prompt.md; N=$D
F=$(ls source/decks/${D}_*.pptx | head -1); R=$(basename "$F" .pptx)
if [ "$L" = "$D" ]; then S=source/$L/${L}_deck.js; else S=source/$L/${L}_part${P}_deck.js; fi
[ -f "$S" ] || { echo "no $S"; exit 1; }
if [ "$2" = 2 ]; then        # the pictures go outside the Desktop: iCloud and PyCharm would work on every one of them
  PDF="work/render/$R/$R.pdf"; [ "$PDF" -nt "$F" ] || { echo "render $F first"; exit 1; }
  T=work/codex_audit_round2_prompt.md; N=${D}_round2; R="$HOME/Library/Caches/kanaria-robotics-course/slides/$D"
  mkdir -p "$R"; pdftoppm -png -r 72 "$PDF" "$R/s"
fi
source/.venv/bin/python source/tools/deck_text.py "$F" >/dev/null
sed -e "s#{DECK}#$D#g" -e "s#{SCRIPT}#$S (and files that it loads)#" -e "s#{RENDER}#$R#" "$T" > "work/audits/${N}_prompt.md"
"$HOME/.local/bin/codex" exec --sandbox read-only --skip-git-repo-check -C "$PWD" -o "work/audits/${N}_codex.md" - < "work/audits/${N}_prompt.md" > "work/audits/${N}_codex.log" 2>&1
grep -cE "^#+ |^\| *[0-9ABC]|^[0-9]+\." "work/audits/${N}_codex.md" || true
echo "work/audits/${N}_codex.md"
