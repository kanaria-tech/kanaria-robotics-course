#!/usr/bin/env python3
"""Makes the pictures of the README.md of the repository, in docs/readme/. They are small copies, so they are kept in git.

    source/.venv/bin/python source/tools/readme_pictures.py                 all
    source/.venv/bin/python source/tools/readme_pictures.py banner motion   only these: banner facts motion layers book exercise worlds today

Needs source/animations and source/pictures (extract_pictures_from_decks.py), for "layers" the PDF of lecture A2_2 (render.sh)
and for "book" the finished book. The PDFs are looked for in work/render and work/build, or in the folder PDFS.
Only animations with our own robot models are used here."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "docs" / "readme"
MOVES, PICTURES = ROOT / "source" / "animations", ROOT / "source" / "pictures"
sys.path.insert(0, str(ROOT / "source" / "cover"))
NIGHT, INK, GREY, PAPER, CARD = (32, 46, 58), (23, 32, 42), (91, 107, 122), (255, 255, 255), (239, 243, 247)
TEAL, ORANGE, VIOLET, AMBER = (13, 138, 138), (229, 86, 43), (91, 79, 184), (243, 167, 51)


def font(size, weight="Regular"):
    return ImageFont.truetype(str(ROOT / "book" / "fonts" / f"FiraSans-{weight}.ttf"), size)


def rounded(picture, radius):
    """The picture with round corners, as RGBA."""
    big = Image.new("L", (picture.width * 3, picture.height * 3), 0)
    ImageDraw.Draw(big).rounded_rectangle((0, 0, big.width - 1, big.height - 1), radius * 3, fill=255)
    out = picture.convert("RGBA")
    out.putalpha(big.resize(picture.size, Image.LANCZOS))
    return out


def put(ground, picture, xy, radius=10, shadow=True):
    """Lays a picture with round corners and a soft shadow on the ground."""
    if shadow:
        dark = Image.new("L", ground.size, 0)
        ImageDraw.Draw(dark).rounded_rectangle((xy[0], xy[1] + 6, xy[0] + picture.width, xy[1] + picture.height + 6), radius, fill=80)
        ground.paste((20, 30, 45), (0, 0), dark.filter(ImageFilter.GaussianBlur(12)))
    r = rounded(picture, radius)
    ground.paste(r, xy, r)


def film(name, frames, size, box=None, part=(0, 1)):
    """An animation as a list of pictures. box: the part of the picture that we keep (0 to 1). part: from where to where in time, (0, 3) is three times."""
    gif = Image.open(MOVES / f"{name}.gif")
    times = []
    for k in range(gif.n_frames):
        gif.seek(k)
        times.append(gif.info.get("duration", 60))
    starts = np.concatenate([[0], np.cumsum(times)])
    out = []
    for t in np.linspace(part[0], part[1], frames, endpoint=False) * starts[-1]:
        gif.seek(int(np.searchsorted(starts, t % starts[-1], side="right")) - 1)
        p = gif.convert("RGB")
        if box:
            p = p.crop((int(box[0] * p.width), int(box[1] * p.height), int(box[2] * p.width), int(box[3] * p.height)))
        scale = max(size[0] / p.width, size[1] / p.height)
        p = p.resize((round(p.width * scale), round(p.height * scale)), Image.LANCZOS)
        x, y = (p.width - size[0]) // 2, (p.height - size[1]) // 2
        out.append(p.crop((x, y, x + size[0], y + size[1])))
    return out


def save_gif(frames, name, ms, colours=128, keep=()):
    """One palette for all frames and no dithering: flat colours stay quiet, and the file stays small. keep: small but important colours."""
    sample = Image.new("RGB", (frames[0].width, frames[0].height * 4 + 40 * len(keep)))
    for k, colour in enumerate(keep):
        sample.paste(colour, (0, frames[0].height * 4 + 40 * k, sample.width, frames[0].height * 4 + 40 * k + 40))
    for k in range(4):
        sample.paste(frames[k * len(frames) // 4], (0, k * frames[0].height))
    palette = sample.quantize(colours, method=Image.Quantize.MEDIANCUT)
    flat = [np.asarray(f.quantize(palette=palette, dither=Image.Dither.NONE)) for f in frames]
    same, out = 255, []                                                         # colour 255 means: as in the frame before
    for k, now in enumerate(flat):
        p = Image.fromarray(np.where((now == flat[k - 1]) & (k > 0), same, now).astype(np.uint8), "P")
        p.putpalette(palette.getpalette())
        out.append(p)
    out[0].save(OUT / name, save_all=True, append_images=out[1:], duration=ms, loop=0, optimize=False, disposal=1, transparency=same)


def page(pdf, number, dpi):
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(number), "-l", str(number), "-singlefile", str(pdf), f"{folder}/p"], check=True)
        return Image.open(f"{folder}/p.png").convert("RGB")


def pdf_of(kind):
    places = [Path(os.environ["PDFS"])] if "PDFS" in os.environ else [ROOT / "work" / "render" / "A2_2_Making_It_Move", ROOT / "work" / "build"]
    return next(p / kind for p in places if (p / kind).exists())


def banner():
    """The painting of the cover on the right, title and swarm on the left."""
    from orange_swarm import draw
    w, h = 1800, 900
    art = Image.open(ROOT / "source" / "cover" / "front_painting.jpg").convert("RGB")
    art = art.crop((0, 400, art.width, 2560))
    art = art.resize((round(art.width * h / art.height), h), Image.LANCZOS)
    a = np.asarray(art, np.float32)
    x0 = w - art.width
    sky = np.array([4, 14, 74], np.float32)
    ground = np.full((h, w, 3), sky, np.float32) * np.linspace(0.75, 1.1, h)[:, None, None]
    fade = np.clip((np.arange(art.width) - 10) / 210, 0, 1)[None, :, None] ** 1.4
    ground[:, x0:] = ground[:, x0:] * (1 - fade) + a * fade
    p = Image.fromarray(np.uint8(np.clip(ground, 0, 255)))
    p = draw(p, 1432, 126, 60, power=1.2)
    d = ImageDraw.Draw(p)
    d.text((80, 190), "Introduction", font=font(112, "SemiBold"), fill=(255, 255, 255))
    d.text((80, 310), "to Robotics", font=font(112, "SemiBold"), fill=(255, 255, 255))
    d.text((84, 465), "Slides, a book, and an exercise", font=font(42), fill=(255, 190, 80))
    d.text((84, 517), "for every lecture", font=font(42), fill=(255, 190, 80))
    d.text((84, 640), "Özgür Yılmaz, Assoc. Prof.", font=font(32, "Medium"), fill=(255, 255, 255))
    p.save(OUT / "banner.jpg", quality=88, optimize=True)


def facts():
    """The course in six numbers. Rounded down by hand, look at them before a release."""
    numbers = (("50+", "lectures", TEAL), ("5,900", "slides", TEAL), ("800+", "animations", ORANGE), ("50+", "exercises", ORANGE),
               ("2,700", "pages in the book", VIOLET), ("1,900+", "sources", VIOLET))
    w, h = 1800, 210
    p = Image.new("RGB", (w, h), CARD)
    d = ImageDraw.Draw(p)
    for k, (number, word, colour) in enumerate(numbers):
        x = w * (k + 0.5) / len(numbers)
        d.text((x, 84), number, font=font(78, "SemiBold"), fill=colour, anchor="mm")
        d.text((x, 156), word, font=font(30), fill=GREY, anchor="mm")
        if k:
            d.line((w * k / len(numbers), 50, w * k / len(numbers), 165), fill=(208, 216, 225), width=2)
    p.save(OUT / "facts.png", optimize=True)


def grid(tiles, columns, size, frames, gap=12, under=34):
    """Tiles with a word below each one. tiles: (animation, word, box, part)"""
    films = [film(name, frames, size, box, part) for name, _, box, part in tiles]
    rows = (len(tiles) + columns - 1) // columns
    w, h = columns * size[0] + (columns + 1) * gap, rows * (size[1] + under) + (rows + 1) * gap
    label, out = font(19, "Medium"), []
    for k in range(frames):
        p = Image.new("RGB", (w, h), NIGHT)
        d = ImageDraw.Draw(p)
        for j, (_, word, _, _) in enumerate(tiles):
            x, y = gap + (j % columns) * (size[0] + gap), gap + (j // columns) * (size[1] + under + gap)
            p.paste(films[j][k], (x, y))
            d.text((x + size[0] / 2, y + size[1] + under / 2 + 1), word, font=label, fill=(226, 234, 242), anchor="mm")
        out.append(p)
    return out


def motion():
    all_of_it = (0, 1)
    tiles = [("A4_part1_slide23_topic3_opener", "Gears and motors", None, all_of_it),
             ("A4_part2_slide11_topic6_opener", "Soft arms", None, all_of_it),
             ("A5_part1_slide31_topic5_opener", "Rovers", None, all_of_it),
             ("D2_part1_topic2_opener", "Legs", None, (0, 3)),
             ("B1_part2_slide26_topic5_opener", "Under water", None, all_of_it),
             ("C4_part1_slide05_topic1_opener", "Maps", None, all_of_it),
             ("C5_part1_slide05_topic1_opener", "Finding a way", None, all_of_it),
             ("C5_part2_topic4_opener", "Cars", None, all_of_it),
             ("D3_part1_slide05_topic1_opener", "From words to actions", None, all_of_it),
             ("E1_part1_slide15_topic2_opener", "Swarms", None, all_of_it)]
    save_gif(grid(tiles, 5, (226, 226), 50), "motion.gif", 110, 96)


def worlds():
    all_of_it = (0, 1)
    tiles = [("C5_part1_simulation_labyrinth", "C5: through the labyrinth", (0.0, 0.05, 1, 1), all_of_it),
             ("B1_part2_slide46_simulation_ex2", "B1: first flight", (0, 0, 1, 0.56), all_of_it),
             ("C6_part2_exercise_tea_time", "C6: tea time", (0, 0.17, 1, 1), all_of_it),
             ("A2_part1_slide50_simulation_draw", "A2: teach an arm to draw", None, all_of_it),
             ("E1_part2_slide33_simulation_sim2", "E1: a small warehouse", (0.2, 0, 1, 1), all_of_it),
             ("C9_exercise_webots", "C9: take the gap", None, all_of_it)]
    save_gif(grid(tiles, 3, (384, 214), 54), "worlds.gif", 130, 128)


def today():
    all_of_it = (0, 1)
    tiles = [("D2_part2_topic4_opener", "D2: diffusion policies", None, all_of_it),
             ("D3_part2_slide32_topic8_opener", "D3: world models", None, all_of_it),
             ("C4_part2_topic7_opener", "C4: Gaussian splatting", None, all_of_it),
             ("C2_part2_topic3_opener", "C2: from simulation to reality", None, all_of_it)]
    save_gif(grid(tiles, 4, (285, 285), 50), "today.gif", 110, 96)


def layers():
    """The same idea twice: a main slide and its Go deeper slide."""
    pdf = pdf_of("A2_2_Making_It_Move.pdf")
    w, h = 1800, 700
    p = Image.new("RGB", (w, h), CARD)
    d = ImageDraw.Draw(p)
    for x, number, colour, head, text in ((40, 34, TEAL, "The main part", "for everybody: a picture, plain words, school mathematics"),
                                          (920, 94, VIOLET, "Go deeper", "for specialists: the formulas behind it, one click away")):
        d.rounded_rectangle((x, 38, x + 10, 104), 5, fill=colour)
        d.text((x + 28, 32), head, font=font(38, "SemiBold"), fill=INK)
        d.text((x + 28, 78), text, font=font(25), fill=GREY)
        slide = page(pdf, number, 200)
        put(p, slide.resize((840, round(840 * slide.height / slide.width)), Image.LANCZOS), (x, 140), 12)
        d = ImageDraw.Draw(p)
    p = p.crop((0, 0, w, 660))
    p.save(OUT / "layers.png", optimize=True)


def book():
    """The cover and two pages of the book."""
    pdf = pdf_of("book.pdf")
    first = next(k for k in range(150, 260) if "Now, past and trend" in subprocess.run(
        ["pdftotext", "-f", str(k), "-l", str(k), str(pdf), "-"], capture_output=True, text=True).stdout)
    first -= first % 2                                                          # a left page has an even number
    w, h, tall = 1800, 770, 680
    p = Image.new("RGB", (w, h), CARD)
    cover = page(pdf, 1, 200)
    cover = cover.resize((round(cover.width * tall / cover.height), tall), Image.LANCZOS)
    two = [page(pdf, first + k, 200) for k in range(2)]
    two = [t.resize((round(t.width * tall / t.height), tall), Image.LANCZOS) for t in two]
    left = (w - cover.width - 2 * two[0].width - 40) // 2
    put(p, cover, (left, 42), 6)
    spread = Image.new("RGB", (2 * two[0].width, tall))
    for k, t in enumerate(two):
        spread.paste(t, (k * t.width, 0))
    fold = np.asarray(spread, np.float32)
    away = np.abs(np.arange(spread.width) - spread.width / 2)
    fold *= (1 - 0.20 * np.exp(-away / 14))[None, :, None]
    put(p, Image.fromarray(np.uint8(fold)), (left + cover.width + 40, 42), 6)
    p.save(OUT / "book.png", optimize=True)


def exercise():
    """The control panel beside the running world: museum at night."""
    w, h, frames = 1200, 580, 80
    panel = Image.open(PICTURES / "C4_part1_exercise_panel_first.png").convert("RGB")
    panel = panel.resize((400, round(400 * panel.height / panel.width)), Image.LANCZOS)
    size = (736, 359)
    run = film("C4_part1_slide46_simulation_ex1", frames, size)
    ground = Image.new("RGB", (w, h), CARD)
    put(ground, panel, (22, 66), 10)
    put(ground, run[0], (444, 66), 10)
    d = ImageDraw.Draw(ground)
    d.text((24, 18), "In your browser", font=font(25, "SemiBold"), fill=INK)
    d.text((446, 18), "In the simulator", font=font(25, "SemiBold"), fill=INK)
    for k, (word, text, colour) in enumerate((("Guess", "What will happen?", VIOLET), ("Run", "Change a value, press Run", ORANGE), ("Compare", "Were you right, and why?", TEAL))):
        x = 446 + k * 246
        d.ellipse((x, 456, x + 38, 494), fill=colour)
        d.text((x + 19, 474), str(k + 1), font=font(22, "SemiBold"), fill=PAPER, anchor="mm")
        d.text((x + 48, 448), word, font=font(23, "SemiBold"), fill=INK)
        d.text((x + 48, 477), text, font=font(15), fill=GREY)
    out = []
    for f in run:
        p = ground.copy()
        r = rounded(f, 10)
        p.paste(r, (444, 66), r)
        out.append(p)
    save_gif(out, "exercise.gif", 125, 160, (VIOLET, ORANGE, TEAL, (238, 236, 249)))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = {f.__name__: f for f in (banner, facts, motion, layers, book, exercise, worlds, today)}
    for name in sys.argv[1:] or jobs:
        jobs[name]()
    for f in sorted(OUT.iterdir()):
        print(f"{f.name:16} {f.stat().st_size / 1e6:5.2f} MB  {Image.open(f).size if f.suffix != '.md' else ''}")
