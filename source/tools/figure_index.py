#!/usr/bin/env python3
"""Which script made which picture? Makes source/FIGURE_INDEX.html and FIGURE_INDEX.csv from the finished decks,
and tools/deck_pictures.json, the table for extract_pictures_from_decks.py.

    source/.venv/bin/python source/tools/figure_index.py

Every picture of a deck is found again by its content in pictures/, animations/ and equations/. The script that made it is the one
with a line "# FIGURE name", or else the one that names the file. Build all decks first."""
import base64
import csv
import hashlib
import html
import io
import json
import re
import sys
import zipfile
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

SOURCE = Path(__file__).resolve().parent.parent
FOLDERS = {"pictures": "picture", "animations": "animation"}
COLUMNS = ["kind", "name", "lecture", "slides", "topic", "slide title", "script", "command", "description"]


def deck_pictures(path):
    """[(sha1 of the picture, slide number, topic, title, alternative text)] of one deck, and small copies"""
    found, small, topic = [], {}, ""
    for number, slide in enumerate(Presentation(path).slides, 1):
        texts = [s.text_frame.text.strip() for s in slide.shapes if s.has_text_frame and s.text_frame.text.strip()]
        title = slide.shapes.title.text_frame.text.strip() if slide.shapes.title is not None else (texts[0] if texts else "")
        for t in texts[:3]:                                      # an opener shows the number of its topic alone; a deeper slide begins with it
            m = re.fullmatch(r"(?:GO DEEPER\s+)?([A-E]\d\.G?\d+)", t)
            topic = m.group(1) if m else topic
        for shape in slide.shapes:
            if shape.shape_type != MSO_SHAPE_TYPE.PICTURE:
                continue
            blob = shape.image.blob
            key = hashlib.sha1(blob).hexdigest()
            found.append((key, number, topic, title, shape._element.nvPicPr.cNvPr.get("descr") or ""))
            if key not in small and shape.image.ext != "svg":
                picture = Image.open(io.BytesIO(blob)).convert("RGBA")
                picture.thumbnail((200, 130))
                flat = Image.new("RGB", picture.size, (241, 244, 246))
                flat.paste(picture, mask=picture)
                out = io.BytesIO()
                flat.save(out, "JPEG", quality=60)
                small[key] = base64.b64encode(out.getvalue()).decode()
    return path.stem, found, small


def fingerprints(path):
    """fingerprints of all pictures and equations in one deck"""
    with zipfile.ZipFile(path) as z:
        return {hashlib.md5(z.read(n)).hexdigest() for n in z.namelist() if n.startswith("ppt/media/")}


def scripts():
    """name of a picture -> (script, command)"""
    makers, texts = {}, {}
    for path in sorted(SOURCE.glob("[A-E][0-9]/*.py")) + sorted(SOURCE.glob("Book/*.py")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(SOURCE).as_posix()
        texts[rel] = text
        for m in re.finditer(r"^\s*# FIGURE:? +(\S+\.(?:png|jpg|gif))(.*(?:\n\s*#(?! FIGURE).*)*)", text, re.M):
            command = re.search(r"only this one: *(python3? \S+(?: [\w.-]+)*)", m.group(2))
            makers.setdefault(m.group(1), (rel, command.group(1) if command else f"python3 {rel}"))
    return makers, texts


def main():
    decks = sorted((SOURCE / "decks").glob("*.pptx"))
    names = {hashlib.sha1(p.read_bytes()).hexdigest(): p for f in FOLDERS for p in sorted((SOURCE / f).iterdir()) if p.suffix in (".png", ".jpg", ".gif")}
    makers, texts = scripts()
    rows, small, lost = {}, {}, Counter()
    with ProcessPoolExecutor() as pool:
        used = set().union(*pool.map(fingerprints, decks))
        for deck, found, thumbs in pool.map(deck_pictures, decks):
            lecture = re.match(r"[A-E]\d(_\d)?", deck).group(0)
            for key, slide, topic, title, words in found:
                if key not in names:
                    lost[lecture] += 1                            # icons and equations
                    continue
                path = names[key]
                row = rows.setdefault((lecture, path.name), {"kind": FOLDERS[path.parent.name], "name": path.name, "lecture": lecture, "slides": [],
                                                             "topic": topic, "slide title": title, "description": words})
                if slide not in row["slides"]:
                    row["slides"].append(slide)
                small[path.name] = thumbs.get(key, "")
    unknown = []
    for row in rows.values():
        script, command = makers.get(row["name"], ("", ""))
        if not script:
            near = [r for r, t in texts.items() if row["name"] in t or f"'{Path(row['name']).stem}'" in t]
            near.sort(key=lambda r: not r.startswith(row["lecture"][:2]))
            if not near:                                         # the script adds the lecture itself: 'topic1_count' for C8_topic1_count.png
                end = re.sub(r"^[A-E]\d_(part\d_)?", "", Path(row["name"]).stem)
                near = [r for r, t in texts.items() if r.startswith(row["lecture"][:2] + "/") and re.search(rf"\b{re.escape(end)}\b", t)]
            script, command = (near[0], f"python3 {near[0]}") if near else ("", "")
        if not script:
            unknown.append(row["name"])
        row.update(script=script, command=command, slides=" ".join(map(str, row["slides"])))
    lines = [[row[c] for c in COLUMNS] for row in rows.values()]
    with open(SOURCE / "FIGURE_INDEX.csv", "w", newline="", encoding="utf-8-sig") as f:
        csv.writer(f).writerows([COLUMNS] + lines)
    data = [r + [small.get(r[1], "")] for r in lines]
    page = (Path(__file__).with_name("figure_index_page.html")).read_text(encoding="utf-8")
    (SOURCE / "FIGURE_INDEX.html").write_text(page.replace("/*DATA*/", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")), encoding="utf-8")
    print(f"{len(decks)} decks, {len(lines)} pictures and animations. No script found for {len(unknown)}: {' '.join(sorted(set(unknown))[:60])}")
    table = {}
    for folder in ("pictures", "animations", "equations"):
        for p in sorted((SOURCE / folder).iterdir()):
            if p.suffix in (".png", ".jpg", ".gif") and (key := hashlib.md5(p.read_bytes()).hexdigest()) in used:
                table.setdefault(key, []).append(f"{folder}/{p.name}")
    (SOURCE / "tools/deck_pictures.json").write_text(json.dumps(dict(sorted(table.items(), key=lambda x: x[1])), indent=0) + "\n", encoding="utf-8")
    print(f"tools/deck_pictures.json: {sum(map(len, table.values()))} files")
    print("Other pictures in the decks (icons, equations):", sum(lost.values()))


if __name__ == "__main__":
    sys.exit(main())
