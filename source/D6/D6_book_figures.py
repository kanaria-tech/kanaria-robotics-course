# Copies the pictures of the lecture into the folder of the book (book/fig/D6), at most 1500 dots wide.
# Of an animation the book gets its first frame. hero.jpg is made by D6_title_picture.py.
# Run in the folder source:  .venv/bin/python D6/D6_book_figures.py
import os
import re
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.dirname(HERE)
BOOK = os.path.join(os.path.dirname(SOURCE), 'book')
FROM_GIF = ('topic3_sim', 'topic5_loop')

with open(os.path.join(BOOK, 'chapters', 'D6.tex'), encoding='utf8') as f:
    names = sorted(set(re.findall(r'\{(\w+)\.png\}', f.read())))
for name in names:
    if name in FROM_GIF:
        picture = Image.open(os.path.join(SOURCE, 'animations', 'D6_' + name + '.gif'))
        picture.seek(0)
    else:
        picture = Image.open(os.path.join(SOURCE, 'pictures', 'D6_' + name + '.png'))
    picture = picture.convert('RGB')
    if picture.width > 1500:
        picture = picture.resize((1500, round(picture.height * 1500 / picture.width)), Image.LANCZOS)
    picture.save(os.path.join(BOOK, 'fig', 'D6', name + '.png'), optimize=True)
print(len(names), 'pictures')
