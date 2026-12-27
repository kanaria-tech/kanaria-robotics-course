# Code for figures that only the book has

Most figures of the book are the pictures of the decks. Their code is in the folder of the lecture; `FIGURE_INDEX.html` gives the figure number and the page of the book. The scripts here make the rest: the cover, PowerPoint charts drawn again as PDF, and single frames of animations.

Put the decks into `decks` first. Then, for lecture A2, part 2:

```
python3 Book/Book_extract_figures_from_deck.py A2_2      # text, pictures and charts of the deck, to Book/x and Book/fig/A2_2
python3 Book/Book_A2_part2_charts.py                     # charts of this part that got another layout
python3 Book/Book_frames_from_animations.py strip A2_2 s14_a 0,40,80,120 --cols 2 --abc      # frames of an animation side by side
```

| Script | What it does |
| --- | --- |
| `Book_extract_figures_from_deck.py` | Takes everything out of a deck. `A2_2` is lecture A2, part 2 |
| `Book_redraw_charts.py` | Draws a PowerPoint chart as PDF. The other scripts use it |
| `Book_frames_from_animations.py` | Frames of an animation as one figure. Its first lines explain the options |
| `Book_A2_part2_charts.py`, `Book_A3_part1_charts.py`, ... | Charts of one part of a lecture |
| `Book_cover_picture.py` | Cover. Run `A1/A1_turtlebot_split_into_parts.py` first |

The LaTeX source of the book is in `Introduction_to_Robotics_Book_LaTeX.zip`.
