#!/bin/bash
# book/build.sh                    the complete book            -> work/build/book.pdf
# book/build.sh chapter A2_1       one chapter, in seconds      -> work/build/A2_1.pdf
# book/build.sh chapter FILE.tex   a test copy of a chapter     -> work/build/FILE.pdf
# Always starts clean, in a folder of its own: several builds can run at the same time, and book/ stays clean.
# Prints errors, undefined references, overfull boxes above 5 pt and the number of pages. Exit code 1: LaTeX reported an error.
# Another place for the results: BUILD_DIR=/some/folder book/build.sh
set -u
export LC_ALL=en_US.UTF-8 max_print_line=10000
book=$(cd "$(dirname "$0")" && pwd)
root=$(dirname "$book")
start=$(date +%s)
die() { echo "$*" >&2; exit 1; }

# ---------- what to build
name=book source=
case "${1:-}" in
  '') ;;
  chapter)
    [ -n "${2:-}" ] || die "Which chapter? For example: build.sh chapter A2_1"
    if [ -f "$book/chapters/${2%.tex}.tex" ]; then source="$book/chapters/${2%.tex}.tex"
    elif [ -f "$2" ]; then source="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
    else die "No chapter $2"; fi
    name=$(basename "$source" .tex) ;;
  *) sed -n '2,7s/^# //p' "$0"; exit 1 ;;
esac

# ---------- TeX: the TeX Live of this project if it is there, else the one in PATH
for t in "$HOME"/.local/texlive-robobook/bin/*/; do [ -x "$t/xelatex" ] && PATH="$t:$PATH"; done
command -v xelatex >/dev/null || die "No xelatex found. Install TeX Live 2022 or newer."

# ---------- a clean folder with links to the sources
if [ -n "${BUILD_DIR:-}" ]; then out=$BUILD_DIR; elif [ -d "$root/source" ]; then out="$root/work/build"; else out="$book/build"; fi
mkdir -p "$out" && out=$(cd "$out" && pwd) || exit 1
dir=$(mktemp -d "$out/.$name.XXXXXX") || exit 1
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM
for f in book.tex robobook.sty matter.sty index.ist course.tex refs.tex chapters matter fig fonts; do [ -e "$book/$f" ] && ln -s "$book/$f" "$dir/$f"; done

# ---------- names and sources from source/lib. A chapter keeps its own copy, the complete book also updates book/
if [ -d "$root/source/tools" ] && command -v node >/dev/null; then
  to=$dir; [ $name = book ] && to=$book
  for g in course refs; do node "$root/source/tools/${g}_tex.js" "$to/$g.tex" >"$dir/node.txt" 2>&1 || { echo "WARNING: ${g}_tex.js failed, the old $g.tex is used:"; grep -m1 Error "$dir/node.txt"; }; done
fi
cd "$dir" || exit 1

# ---------- one chapter: the head of book.tex, the chapter, its answers and its index.
# Page numbers of other chapters come from the last complete build (work/build/book.labels), if there was one
if [ -n "$source" ]; then
  ln -s "$source" chapter-source.tex
  deck=$(sed -n 's/^\\lecture{.*{\([A-Z0-9_]*\)}[^{}]*$/\1/p' chapter-source.tex | head -1)
  n=$(grep '^\\input{chapters/' book.tex | grep -n "{chapters/$deck}" | cut -d: -f1)
  labels="$out/book.labels"; [ -f "$labels" ] || labels=/dev/null
  {
    sed '/^\\begin{document}/q' book.tex
    echo '\makeatletter\def\newlabel#1#2{\ifcsundef{r@#1}{\expandafter\gdef\csname r@#1\endcsname{#2}}{}}'
    grep -v "section\.${n:-0}\." "$labels"
    echo '\makeatother\openanswers\mainmatter'
    echo "\\setcounter{chapter}{$((${n:-1} - 1))}"
    sed -n "s/^.newlabel{l:$deck}{{[^}]*}{\([0-9]*\)}.*/\\\\setcounter{page}{\1}/p" "$labels"
    cat <<'T'
\input{chapter-source}
\frontchapter{Answers}{app:answers}
\immediate\closeout\ansfile
{\small\input{\jobname.ans}}
\clearpage\typeout{[[Index]]}\markboth{Index}{Index}
\printindex
\end{document}
T
  } >one.tex
  job=one
else job=book; fi

# ---------- run until the page numbers no longer change; the PDF is made once, at the end
runs=0
while :; do
  runs=$((runs + 1))
  xelatex -no-pdf -interaction=nonstopmode -file-line-error $job >/dev/null 2>&1 </dev/null
  [ -f $job.xdv ] || break
  [ $runs -lt 6 ] && grep -qE 'Rerun to get|may have changed|No file .*\.(toc|ptc)' $job.log || break
done
[ -f $job.xdv ] && { xdvipdfmx -q -E -o $job.pdf $job.xdv >pdf.txt 2>&1 || rm -f $job.pdf; }

# ---------- report. [[A2_1]] in the log says which chapter is being typeset
awk '
  /^\[\[.*\]\]/ { match($0, /\]\]/); at = substr($0, 3, RSTART - 3) }
  function put(k, s) { if ((k, at, s) in seen) return 0; seen[k, at, s] = 1; n[k]++; if (n[k] <= 40) list[k] = list[k] "  " (at == "" ? "" : at ": ") s "\n"; return 1 }
  /^[^ ]*\.(tex|sty|ans|aux|ind|toc):[0-9]+: / || /^! / { want = put(1, $0); next }
  want && /^l\.[0-9]+/ { list[1] = list[1] "      " substr($0, 1, 160) "\n"; want = 0 }
  /^LaTeX Warning: (Reference|Citation|Hyper reference).*undefined/ || /^Package robobook Warning/ { sub(/^(LaTeX|Package robobook) Warning: /, ""); put(2, $0) }
  /^LaTeX Warning: Label .* multiply defined/ { sub(/^LaTeX Warning: /, ""); put(2, $0) }
  /^Overfull/ { w = $0; sub(/^[^(]*\(/, "", w); if (w + 0 > 5) put(3, $0) }
  /^Missing character/ || /Float too large/ { put(4, $0) }
  END {
    t[1] = "ERRORS"; t[2] = "UNDEFINED REFERENCES AND SOURCES"; t[3] = "OVERFULL BOXES ABOVE 5 PT"; t[4] = "MISSING CHARACTERS, FLOATS THAT ARE TOO LARGE"
    for (k = 1; k <= 4; k++) if (n[k]) printf "%s: %d\n%s%s", t[k], n[k], list[k], (n[k] > 40 ? "  ...\n" : ""); else printf "%s: none\n", t[k]
    exit n[1] > 0
  }' $job.log
bad=$?
cp $job.log "$out/$name.log"
[ -f $job.pdf ] || { rm -f "$out/$name.pdf"; tail -5 pdf.txt 2>/dev/null; die "NO PDF. Log: $out/$name.log"; }
pages=$(sed -n 's/^Output written on .*(\([0-9]*\) pages*.*/\1/p' $job.log)
[ $job = book ] && grep -E '^\\newlabel\{(t|l|app):|^\\deep@from' book.aux >labels.txt && mv -f labels.txt "$out/book.labels"
mv -f $job.pdf "$out/$name.pdf"
echo "$pages pages, $runs runs, $(($(date +%s) - start)) s: $out/$name.pdf"
exit $bad
