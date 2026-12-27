"""The exercise D3_1_birthday_cake many times with other random numbers, without Webots.

    .venv/bin/python D3/D3_part1_exercise_many_runs.py          1,000 runs of each setting (two processes, about 6 minutes), writes D3_part1_exercise_many_runs.json
    .venv/bin/python D3/D3_part1_exercise_many_runs.py 50 turn  50 runs of the settings whose name begins with 'turn', only printed

It runs the program of the exercise itself (candles.py and tools.py). Only Webots is replaced by a clock: in this exercise nothing has
a mass, and the arm goes exactly where the program says. Check: with SEED = 3 the results are those of D3_part1_webots_measurements.json.
A line: runs with all twelve candles, runs without any candle, and the 5%, 50% and 95% values of the time, the waiting and the tokens."""

import contextlib, io, json, os, sys, types
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANDLES = ROOT + '/webots_exercises/D3_1_birthday_cake/controllers/candles'
OUT = ROOT + '/D3/D3_part1_exercise_many_runs.json'

T = {'SECONDS_PER_TOKEN': 0.02}
FLOW, WAVES, SLOW = {'OUTPUT': 'flow', **T}, {'OUTPUT': 'compressed', **T}, {'BINS': 256, **T}
V = {f'bins{b}': {'BINS': b} for b in (8, 9, 13, 15, 16, 17, 24, 32, 64, 256)}
V |= {f'bins{b}_chunk{c}': {'BINS': b, 'CHUNK': c} for b, c in ((4, 10), (4, 1), (16, 25), (16, 10))}
V |= {f'largest{l}': {'BINS': 256, 'LARGEST': float(l)} for l in (30, 60, 120)}
for c in (50, 10, 1):
    V |= {f'time_{n}_chunk{c}': {**v, 'CHUNK': c} for n, v in (('bins', SLOW), ('compressed', WAVES), ('flow', FLOW))}
V |= {f'turn{s}_chunk{c}': {**FLOW, 'CAKE_SPEED': s, 'CHUNK': c} for s in (3, 6, 9) for c in (1, 5, 10, 25, 50)}
V['turn6_use10of50'] = {**FLOW, 'CAKE_SPEED': 6}


class Nothing:
    """A motor, a display, a field: takes everything and does nothing."""

    def __getattr__(self, name):
        return lambda *a: Nothing()

    def __iter__(self):
        return iter((0.0, 0.0, 0.0))

    def __getitem__(self, i):
        return 0.0


class Clock:
    """Stands for the Supervisor of Webots."""

    def __init__(self):
        self.steps = 0

    getBasicTimeStep = lambda self: 20.0
    getTime = lambda self: round(self.steps * 0.02, 6)
    getDevice = getFromDef = lambda self, name: Nothing()

    def step(self, dt):
        self.steps += 1
        return 0


class Values:
    """Stands for the control panel: sets the constants and keeps the result."""

    def __init__(self, values):
        self.values = values

    def use(self, program):
        program.update(self.values)

    def show(self, **values):
        pass

    def draw(self, title, drawing):
        pass

    def result(self, **values):
        self.answer = values


def run(job):
    name, seed = job
    fake = types.ModuleType('controller')
    fake.Supervisor = fake.Robot = Clock
    setup = types.ModuleType('panel_setup')
    setup.panel = Values({**V[name], 'SEED': seed})
    sys.modules.update(controller=fake, panel_setup=setup)
    if CANDLES not in sys.path:
        sys.path.insert(0, CANDLES)
    program = open(CANDLES + '/candles.py', encoding='utf-8').read()
    if 'use10' in name:
        assert program.count('party.execute(chunk, tokens)') == 1
        program = program.replace('party.execute(chunk, tokens)', 'party.execute(chunk[:10], tokens)')
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(program, 'candles.py', 'exec'), {})
    a = setup.panel.answer
    return [a['candles'], round(a['time'], 1), round(a['waited'], 1), a['failed'], a['looks'], a['tokens']]


def between(values):
    v = sorted(values)
    return [v[int(q * (len(v) - 1))] for q in (0.05, 0.5, 0.95)]


def largest_step():
    """The arm must never move more than 7 mm per movement and axis, also if a coarse bin asks for 75 mm (2 bins from -150 to +150 mm)."""
    V['jump'] = {'BINS': 2, 'LARGEST': 150.0, 'CHUNK': 1}
    run(('jump', 3))                                       # puts the module tools into sys.modules
    party, steps = sys.modules['tools'].Party, []
    step = party.step

    def measured(self, movement):
        before = list(self.hand)
        step(self, movement)
        steps.append(max(abs(a - b) for a, b in zip(self.hand, before)))

    party.step = measured
    run(('jump', 3))
    party.step = step
    del V['jump']
    return max(steps)


if __name__ == '__main__':
    assert abs(largest_step() - 7.0) < 1e-9
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    W, J = json.load(open(ROOT + '/D3/D3_part1_webots_measurements.json')), {}
    with ProcessPoolExecutor(2) as pool:
        for name in V:
            if len(sys.argv) > 2 and not name.startswith(sys.argv[2]):
                continue
            R = list(pool.map(run, [(name, s) for s in range(1, n + 1)], chunksize=5))
            same = W.get('delivered' if name == 'bins16' else name, {}).get('3')
            if n >= 3 and same and same != R[2]:
                print('   differs from Webots:', name, same, R[2])
            J[name] = dict(runs=n, all_twelve=sum(r[0] == 12 for r in R), none=sum(r[0] == 0 for r in R), candles=between(r[0] for r in R),
                           time=between(r[1] for r in R), waited=between(r[2] for r in R), failed=between(r[3] for r in R), tokens=between(r[5] for r in R))
            print(name, J[name], flush=True)
    if len(sys.argv) == 1:
        json.dump(J, open(OUT, 'w'), indent=0)
