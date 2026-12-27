"""Runs a few settings of the exercise in hidden Webots and keeps the whole way of the cart -> E6_webots_traces.json
track: time, x, y, heading, speed (smoothed), speed of turning (rad/s), speed in this step (not smoothed); every fifth step
    python3 E6/E6_webots_traces.py [day]        day 1 if nothing is given"""
import json, os, re, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/../tools']
from E6_exercise_without_webots import SETTINGS
from E6_webots_experiments import END
from run_exercise import Run

FILE = HERE + '/E6_webots_traces.json'
WANT = ['1 as delivered', '2 names', '4 numbers and key', '5 only the checks', '5 checks and lowest layer', '6 lowest layer', '7 battery, from one']
day = int(sys.argv[1]) if sys.argv[1:] else 1
D = json.load(open(FILE)) if os.path.exists(FILE) else {}
for name in WANT:
    out = os.path.join(tempfile.mkdtemp(), 'trace.json')

    def prepare(copy):
        """only in the copy: write the way and the record into a file at the end"""
        p = copy / 'controllers/tea_cart/tools.py'
        t = p.read_text(encoding='utf-8')
        a = 'self.track.append((self.time, self.x, self.y))'
        b = '        print(f"{cart.end.capitalize()} after'
        assert t.count(a) == 1 and t.count(b) == 1
        t = t.replace(a, 'self.track.append((round(self.time, 2), round(self.x, 3), round(self.y, 3), round(self.heading, 3), round(self.speed, 3), round(self.turning, 3), round(hypot(self.x - old[0], self.y - old[1]) * 1000 / self.dt, 3)))')
        t = t.replace(b, f'        import json; json.dump(dict(track=cart.track[::5], lines=self.lines), open({out!r}, "w"))\n' + b)
        p.write_text(t, encoding='utf-8')

    values = {k: repr(v).replace("'", '"') for k, v in dict(SETTINGS[name], DAY=day).items()}
    with Run('E6_who_said_drive', values, prepare=prepare) as run:
        m = run.wait(END, 120)
        text = run.output()
    D[f'{name} | day {day}'] = dict(json.load(open(out)), text=re.sub(r'(?s)^.*?html\?name=\S*\n', '', text))
    print(name, m[0])
json.dump(D, open(FILE, 'w'))
