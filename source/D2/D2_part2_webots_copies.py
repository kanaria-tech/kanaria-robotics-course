"""Fifty copies instead of one, in Webots, on the road of the exercise D2_2_stay_on_the_road.
Every copy watches its own lap (another starting place, another disturbance) and then takes exams of 10 seconds with 3 pushes of about 35 degrees.
The exercise itself is not changed: tools/run_exercise.py works with a hidden copy, and only this copy gets another end of the program.
The stored results were measured in December 2026 with the first version of the exercise. It drew the pushes one after the other during the exam,
every push took 0.05 s more, and the distance was measured to the nearest point of the road file. The copies were not
measured again. The settings of the exercise were: their averages hardly changed (D2_part2_webots_measurements.json).

    python3 D2/D2_part2_webots_copies.py      writes D2_part2_webots_copies.json; results that are in the file are not measured again

For each copy and each round of corrections: in which step every exam ended (200 = stayed on the road to the end. In the stored results a car that left the
road in the very last step would also have 200; the latest exam that was surely lost ended in step 186. A new run writes 199 for it),
and how many pictures were taken at which distance from the middle line (classes of 2 cm)."""

import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

OUT = ROOT + '/D2/D2_part2_webots_copies.json'
END = '''
def exams(count):
    ends, far = [], [0] * 12
    for n in range(count):
        steps = 0
        for step in car.drive('copies', seconds=10, start=lessons.random(), pushes=three_pushes(KICK, lessons)):
            far[min(11, int(car.distance() / 0.02))] += 1
            car.steer(learner(car.look()))
            steps += 1
        ends.append(min(steps, 199) if car.left_the_road else 200)
    print("EXAMS", len(memory), ends, far, flush=True)

exams(EXAMS)
for n in range(ROUNDS):
    for part in range(2):
        notes = []
        for step in car.drive('copies', seconds=10, start=lessons.random(), pushes=three_pushes(KICK, lessons)):
            pixels = car.look()
            notes.append((pixels, car.teacher()))
            car.steer(learner(pixels))
        memory += notes
    exams(EXAMS)
print("ALL DONE")
car.stop()
'''


def prepare(wobble, rounds, count, own_start=True):
    def change(folder):
        p = folder / 'controllers' / 'young_driver' / 'young_driver.py'
        s = p.read_text()
        head = s[: s.index('# 2. Try')]
        assert 'start=0.0)' in head
        head = head.replace('start=0.0)', 'start=lessons.random())' if own_start else 'start=0.0)').replace('    car.show(pixels, nearest[0][0])\n', '').replace('    car.show(pixels)\n', '')
        if not count:  # only watch the teacher
            head = head.replace('    memory.append(', '    far[min(11, int(car.distance() / 0.02))] += 1\n    memory.append(').replace('memory = []', 'memory, far = [], [0] * 12')
            return p.write_text(head + 'print("EXAMS", len(memory), [], far, flush=True)\nprint("ALL DONE")\ncar.stop()\n')
        p.write_text(head + f'ROUNDS, EXAMS = {rounds}, {count}\n' + END)

    return change


# name: wobble, rounds of corrections, exams for each copy, number of copies
# laps3: three laps one after the other from the copy's own starting place, with a perfect teacher.
# same_lap: every copy watches the lap of the exercise (starting place 0). teacher, teacher_wobble: only the distances of the teacher.
SETS = {'lap': (0.0, 0, 100, 50), 'wobble': (0.5, 0, 100, 50), 'rounds': (0.0, 3, 50, 30), 'same_lap': (0.0, 0, 100, 10), 'laps3': (0.0, 0, 100, 30), 'teacher': (0.0, 0, 0, 10), 'teacher_wobble': (0.5, 0, 0, 10)}


def run(name, seed):
    w, rounds, count, _ = SETS[name]
    with Run('D2_2_stay_on_the_road', {'SEED': str(seed), 'WOBBLE': str(w), 'LAPS': '3' if name == 'laps3' else '1'}, prepare=prepare(w, rounds, count, name != 'same_lap')) as r:
        r.wait('ALL DONE|Error', 1500)
        o = r.output()
    m = re.findall(r'EXAMS (\d+) (\[.*?\]) (\[.*?\])', o)
    if len(m) != rounds + 1:
        sys.exit(f'{name} {seed}: {o[-800:]}')
    return [[int(a), json.loads(b), json.loads(c)] for a, b, c in m]


if __name__ == '__main__':
    J = json.load(open(OUT)) if os.path.exists(OUT) else {}
    todo = [(k, s) for k, v in SETS.items() for s in range(1, v[3] + 1) if f'{k}/{s}' not in J and (not sys.argv[1:] or k in sys.argv[1:])]

    for t in todo:
        J['/'.join(map(str, t))] = q = run(*t)
        json.dump(J, open(OUT, 'w'))
        print(*t, [(n, sum(e == 200 for e in ends), len(ends)) for n, ends, _ in q], flush=True)
