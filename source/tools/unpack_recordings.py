"""Turns the recordings of the Webots exercises (recordings/*.mp4) into single pictures, where the scripts look for them (for example A5/rec1a/000.jpg).

    python3 tools/unpack_recordings.py

Needs ffmpeg and the zip with the recordings, unpacked into the main folder."""

import json
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
for r in json.load(open(ROOT + '/tools/recordings.json')):
    film = f'{ROOT}/recordings/{r["film"]}'
    if not os.path.exists(film):
        print('missing', film)
        continue
    os.makedirs(f'{ROOT}/{r["folder"]}', exist_ok=True)
    subprocess.run(
        [
            'ffmpeg',
            '-y',
            '-loglevel',
            'error',
            '-i',
            film,
            '-start_number',
            str(r['first']),
            '-q:v',
            '1',
            '-qmin',
            '1',
            f'{ROOT}/{r["folder"]}/%03d.{r["ext"]}',
        ],
        check=True,
    )
    print(r['folder'] + ':', r['frames'], 'pictures of', r['what'])
