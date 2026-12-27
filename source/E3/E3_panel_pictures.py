"""Pictures of the control panel of the exercise E3_guardian. The run has values that are in none of the seven experiments, and the
picture is taken in the middle of it: so it does not answer the first guess (how many contacts, and at which door).

    .venv/bin/python E3/E3_panel_pictures.py            -> pictures/E3_exercise_panel_first.png, E3_exercise_panel_run.png
    .venv/bin/python E3/E3_panel_pictures.py world      -> pictures/E3_exercise_world.png (without Webots: a part of the recording
                                                           animations/E3_slide45_simulation_rec.gif, before the cart meets anybody)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'E1'))
from E1_panel_pictures import SOURCE, take  # noqa: E402

if sys.argv[1:] == ['world']:
    from PIL import Image
    im = Image.open(SOURCE / 'animations' / 'E3_slide45_simulation_rec.gif')
    im.seek(40)                                              # the cart is at B, and the three dummies stand in their doors
    im.convert('RGB').crop((0, 4, im.width, 366)).save(SOURCE / 'pictures' / 'E3_exercise_world.png', optimize=True)
    sys.exit()

take('E3_guardian', 'E3', 0, 0, "live.state === 'running' && live.time > 30 && live.time < 45",
     values={'RULE': '"field"', 'FIELD': '2.2', 'DRIVER': '"full speed"'})
