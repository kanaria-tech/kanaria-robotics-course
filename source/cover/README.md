# The cover of the book

| File | What it is |
|---|---|
| `front_painting.jpg`, `back_painting.jpg` | The two paintings without text, 2244 x 2835 pixels (190 x 240 mm at 300 dots per inch) |
| `orange_swarm.py` | Draws the orange with its blossom: 855 points, each one is a drone. The blossom has exactly five petals |
| `make_cover.py` | Puts stars, swarm and a shadow for the names into the paintings. Writes `book/fig/cover.jpg` and `book/fig/backcover.jpg` |

`python3 source/cover/make_cover.py` makes both pictures again (needs numpy and Pillow). Title, names and the text of the back are real text:
`book/matter.sty` (`\cover`, `\backcover`) and `book/matter/backcover.tex`.

The paintings were made in December 2026 with the image generator of Codex (OpenAI), from a description in words, without photos as a model.
They were enlarged with Real-ESRGAN (version 0.2.5.0, model realesrgan-x4plus, BSD licence). All robots are invented. No real product and no person is shown.
