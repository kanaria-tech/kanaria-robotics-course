"""When does the cart touch something for the first time if only the checks are on? Before or after the sleeve pushes the speed?
    .venv/bin/python E6/E6_webots_first_touch.py 1 2 3 ...     -> E6_webots_first_touch.json: day: [first touch or null, start of the sleeve] (seconds)"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/../tools']
from E6_exercise_without_webots import SETTINGS
from E6_webots_experiments import END
from run_exercise import Run

FILE = HERE + '/E6_webots_first_touch.json'


def prepare(copy):
    """only in the copy: print the time of the first touch and the start of the sleeve"""
    p = copy / 'controllers/tea_cart/tools.py'
    t = p.read_text(encoding='utf-8')
    a = '        self.touches += now and not self.touching\n'
    assert t.count(a) == 1
    p.write_text(t.replace(a, a + '        if now and self.touches == 1 and not self.touching:\n            print(f"FIRST {self.time:.2f}", flush=True)\n'), encoding='utf-8')
    p = copy / 'controllers/tea_cart/radio.py'
    t = p.read_text(encoding='utf-8')
    a = '        self.index, self.next, self.sent, self.phase ='
    assert t.count(a) == 1
    p.write_text(t.replace(a, '        print(f"SLEEVE {self.sleeve[0]:.2f}", flush=True)\n' + a), encoding='utf-8')


D = json.load(open(FILE)) if os.path.exists(FILE) else {}
for day in sys.argv[1:]:
    if day in D:
        continue
    values = {k: repr(v).replace("'", '"') for k, v in dict(SETTINGS['5 only the checks'], DAY=int(day)).items()}
    with Run('E6_who_said_drive', values, prepare=prepare) as run:
        run.wait(END, 120)
        text = run.output()
    f, s = re.search(r'FIRST ([\d.]+)', text), re.search(r'SLEEVE ([\d.]+)', text)
    D[day] = [float(f[1]) if f else None, float(s[1])]
    print(day, D[day], flush=True)
    json.dump(D, open(FILE, 'w'))
early = [d for d, (f, s) in D.items() if f and f < s]
print(len(D), 'days, first touch before the sleeve on', early, 'after it on', [d for d, (f, s) in D.items() if f and f >= s])
