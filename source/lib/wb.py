"""Webots for the scripts of this package: runs a COPY of a world in a hidden Webots. Only one Webots runs at a time on this
computer, the others wait (the queue of tools/run_exercise.py). macOS, Linux and Windows.
  wb.py run  world.wbt [--t 90] [--until REGEX (always give it, a free-running world keeps the others waiting)] [--set 'NAME=value' ...] [--ctl path/to/controller.py]   prints the output of the programs
  wb.py shot world.wbt out.png [--steps 20] [--vp "..."]                 one picture of the 3D view with overlays (as large as the hidden window)
  wb.py rec  world.wbt outdir --frames 100 --every 7 [--vp "..."] [--set ...]   every N-th step as outdir/NNN.jpg
--set changes a line 'NAME = ...' at the start of a line in the controller (the exercise itself is never touched). vp string: from webots_viewpoint import vp; vp(pos,look,fov)
"""

import argparse, glob, os, re, signal, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

# WB_NORENDER=1 in the environment: 'run' without drawing the main 3D view (cameras, lasers and displays still work); faster on a busy machine
JUNK = re.compile(r'locale|UTF-8|If this causes|for more info|started regularly|as root|sound engine|X11 conn|XIO|requests \(|^\s*$|Starting controller')
CAMERA = '''from controller import Supervisor
s = Supervisor()
t = int(s.getBasicTimeStep())
for i in range(%d):
    for _ in range(%d):
        s.step(t)
    s.exportImage(%s, %d)
s.step(t)
s.step(t)
print("SHOTCAM has finished", flush=True)
while s.step(t) != -1:
    pass
'''


def constants(sets, ctl):
    """['SPEED=1.0'] -> {'SPEED': '1.0'}, or {'follow.py:SPEED': '1.0'} if the program is named"""
    pairs = [s.split('=', 1) for s in sets]
    return {(os.path.basename(ctl) + ':' if ctl else '') + n.strip(): v.strip() for n, v in pairs}


def words(run):
    return '\n'.join(l for l in run.output(True).split('\n') if not JUNK.search(l))


def quiet():
    return ['--no-rendering'] if os.environ.get('WB_NORENDER') else []


def run(world, t=90, until=None, sets=(), ctl=None):
    with Run(world, constants(sets, ctl), options=quiet()) as r:
        r.wait(until or r'(?!)', min(t, 300))
        return words(r)


def cam(world, frames, every, out, vp=None, sets=(), ctl=None, single=None):
    def prepare(copy):
        w = copy / 'worlds' / os.path.basename(world)
        src = w.read_text(encoding='utf-8')
        if vp:
            src = re.sub(r'Viewpoint \{.*?\n\}', lambda m: 'Viewpoint {\n%s\n}' % vp.replace(';', '\n'), src, count=1, flags=re.S)
        w.write_text(src + '\nRobot { name "shotcam" controller "shotcam" supervisor TRUE }\n', encoding='utf-8')
        place = repr(os.path.abspath(single)) if single else repr(os.path.abspath(out) + '/%03d.jpg') + ' % i'
        (copy / 'controllers/shotcam').mkdir()
        (copy / 'controllers/shotcam/shotcam.py').write_text(CAMERA % (frames, every, place, 100 if single else 95), encoding='utf-8')

    # Linux without a screen: the window can fill the invisible screen. On a Mac it must stay hidden.
    full = sys.platform.startswith('linux') and not os.environ.get('DISPLAY')
    with Run(world, constants(sets, ctl), mode='realtime', prepare=prepare, show=full, options=['--fullscreen'] if full else []) as r:
        if not r.wait('SHOTCAM has finished', 560):
            print(words(r)[-1500:])


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, lambda *a: (_ for _ in ()).throw(SystemExit(1)))
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('cmd', choices=('run', 'shot', 'rec'))
    a.add_argument('world')
    a.add_argument('out', nargs='?')
    a.add_argument('--t', type=float, default=90)
    a.add_argument('--until')
    a.add_argument('--set', action='append', default=[])
    a.add_argument('--ctl')
    a.add_argument('--vp')
    a.add_argument('--steps', type=int, default=20)
    a.add_argument('--frames', type=int, default=60)
    a.add_argument('--every', type=int, default=7)
    z = a.parse_args()
    if z.cmd == 'run':
        print(run(z.world, z.t, z.until, z.set, z.ctl))
    elif z.cmd == 'shot':
        cam(z.world, 1, z.steps, None, z.vp, z.set, z.ctl, z.out)
        print(z.out, os.path.exists(z.out) and os.path.getsize(z.out))
    else:
        os.makedirs(z.out, exist_ok=True)
        [os.remove(f) for f in glob.glob(z.out + '/*.jpg')]
        cam(z.world, z.frames, z.every, z.out, z.vp, z.set, z.ctl)
        print(len(glob.glob(z.out + '/*.jpg')), 'frames in', z.out)
