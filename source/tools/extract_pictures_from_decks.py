"""Takes all pictures, animations and equations out of the PowerPoint decks and gives them their full names.

    python3 tools/extract_pictures_from_decks.py FOLDER_WITH_THE_DECKS

Results: pictures/, animations/, equations/. After this, every deck can be built again (node A2/A2_part1_deck.js) without running
any figure script. The table with the names is tools/deck_pictures.json; tools/figure_index.py makes it from the finished decks."""

import glob
import hashlib
import json
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
if len(sys.argv) != 2:
    sys.exit(__doc__)
table = json.load(open(ROOT + '/tools/deck_pictures.json'))  # fingerprint of the file -> names
found = set()
for deck in sorted(glob.glob(os.path.join(sys.argv[1], '*.pptx'))):
    z = zipfile.ZipFile(deck)
    n = 0
    for part in z.namelist():
        if not part.startswith('ppt/media/'):
            continue
        data = z.read(part)
        for name in table.get(hashlib.md5(data).hexdigest(), []):
            os.makedirs(os.path.dirname(f'{ROOT}/{name}'), exist_ok=True)
            with open(f'{ROOT}/{name}', 'wb') as f:
                f.write(data)
            found.add(name)
            n += 1
    print(f'{os.path.basename(deck)}: {n}')
every = {name for names in table.values() for name in names}
print(len(found), 'of', len(every), 'files')
for name in sorted(every - found)[:20]:
    print('  not found:', name)
