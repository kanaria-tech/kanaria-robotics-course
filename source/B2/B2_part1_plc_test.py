"""Test of the PLC program that is printed in B2.G11. The program is read from the chapter, translated line by line into Python and run against a
simulated cell: a robot, a belt, a door, buttons that are pressed at any time, a robot that dies or never answers.

    python3 B2/B2_part1_plc_test.py [chapter.tex]     (also checks that the slides show the same lines)

The program is never run on a real PLC. The test shows that the ORDER of the machines is right. It says nothing about the protection of people."""

import os, random, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTER = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(ROOT) + '/book/chapters/B2_1.tex'
DT = 0.01  # one round
LIMIT = 10.0


def program(text):
    return next(p for p in re.findall(r'\\begin\{lstlisting\}[^\n]*\n(.*?)\\end\{lstlisting\}', text, re.S) if 'END_CASE' in p)


# ---------------------------------------------------------------- structured text -> Python
def translate(text):
    T = re.findall(r':=|\d+|[A-Za-z_][\w.]*|[<>]=?|[=:;,()]', re.sub(r'\(\*.*?\*\)', ' ', text, flags=re.S))
    out, i = [], 0
    word = {'AND': 'and', 'OR': 'or', 'NOT': 'not', 'TRUE': 'True', 'FALSE': 'False', '=': '=='}

    def expression(end):
        nonlocal i
        e, depth = [], 0
        while depth or T[i] not in end:
            depth += {'(': 1, ')': -1}.get(T[i], 0)
            t = T[i]
            e.append(word.get(t, t if re.fullmatch(r'\d+|[()<>=]+', t) else f"v['{t}']" if '.' not in t else "v['{}'].{}".format(*t.split('.'))))
            i += 1
        i += 1
        return ' '.join(e)

    def block(tab, end):
        nonlocal i
        while i < len(T) and T[i] not in end:
            if T[i] == 'IF':
                i += 1
                out.append(tab + 'if ' + expression(('THEN',)) + ':')
                block(tab + '  ', ('END_IF',))
                i += 1
            elif T[i] == 'CASE':
                i += 1
                out.append(tab + 'case = ' + expression(('OF',)))
                n = 0
                while T[i] != 'END_CASE':
                    out.append(tab + ('el' if n else '') + f'if case == {T[i]}:')
                    i, n = i + 2, n + 1
                    block(tab + '  ', ('END_CASE',) + tuple('0123456789'))
                i += 1
            elif T[i] == ';':
                i += 1
            elif T[i + 1] == ':=':
                name, i = T[i], i + 2
                out.append(f"{tab}v['{name}'] = " + expression((';',)))
            else:  # call of a function block: name(IN := ..., PT := ...)
                name, i, args = T[i], i + 2, []
                while T[i - 1] != ')':
                    key, i = T[i], i + 2
                    args.append(key + '=' + expression((',', ')')))
                out.append(f"{tab}v['{name}'](" + ', '.join(args) + ')')

    block('', ())
    return compile('\n'.join(out), 'plc', 'exec')


class R_TRIG:
    Q = old = False

    def __call__(s, CLK):
        s.Q, s.old = CLK and not s.old, CLK


class TON:
    Q, t = False, 0.0

    def __call__(s, IN, PT):
        s.t = s.t + DT if IN else 0.0
        s.Q = IN and s.t >= PT - 1e-9


# ---------------------------------------------------------------- the cell
class Cell:
    """ready, busy and done as in the robot program of B2.G11. The hand is over the belt from 0.5 s to 1.2 s of a job, the part is lifted at 0.8 s"""

    def __init__(s, code):
        s.code = code
        s.v = dict(start_button=False, reset_button=False, door_closed=True, part_is_there=False, robot_ready=True, robot_busy=False, robot_done=False, running=False, alarm=False, step=0, start_robot=False, belt=False, limit=LIMIT, pressed=R_TRIG(), cleared=R_TRIG(), watch=TON())
        s.t = s.job = s.way = s.wait = 0.0
        s.state, s.dead, s.deaf, s.late = 'ready', False, False, False
        s.jobs, s.faults, s.old = 0, set(), {}

    def home(s):
        """a person has brought the robot home by hand and has started its program again"""
        s.state, s.dead, s.deaf, s.late = 'ready', False, False, False

    def round(s, **inputs):
        v = s.v
        v.update(inputs)
        # robot
        may = v.get('robot_may_move', True)
        if s.state == 'ready' and v['start_robot'] and not s.deaf:
            s.state, s.job = 'busy', 0.0
        elif s.state == 'busy' and may and not s.dead:
            s.job += DT
            if abs(s.job - 0.8) < DT / 2:
                v['part_is_there'] = False
            if s.job >= 2.0:
                s.state, s.job = 'done', 0.0
        elif s.state == 'done':
            s.job += DT
            if s.job >= 0.1 and not s.late:
                s.state = 'ready'
                s.jobs += 1
        v['robot_ready'], v['robot_busy'], v['robot_done'] = (s.state == x for x in ('ready', 'busy', 'done'))
        # belt: a new part comes after 1 s
        s.way = s.way + DT if v['belt'] and not v['part_is_there'] else 0.0 if v['part_is_there'] else s.way
        if s.way >= 1.0:
            v['part_is_there'] = True
        old = {k: v.get(k, False) for k in ('belt', 'start_robot', 'robot_may_move', 'running')}
        edge_start = v['start_button'] and not s.old.get('start_button', False)
        edge_reset = v['reset_button'] and not s.old.get('reset_button', False)
        alarm = v['alarm']
        exec(s.code, {'v': v})
        s.old = dict(start_button=v['start_button'], reset_button=v['reset_button'])
        s.t += DT
        # what must never happen
        on = [k for k in ('belt', 'start_robot', 'robot_may_move', 'running') if v.get(k, False) and not old[k]]
        if v['belt'] and s.state != 'ready':
            s.faults.add('the belt runs while the robot is at work')
        if on and not old['running'] and not edge_start:
            s.faults.add('something starts without a new press of start')
        if on and (edge_reset or v['reset_button']) and not edge_start and not old['running']:
            s.faults.add('reset starts something')
        if v['reset_button'] and v['belt'] and not old['belt'] and s.state != 'ready':
            s.faults.add('reset starts the belt while the robot is at work')
        if (alarm or not v['door_closed']) and any(v.get(k, False) for k in ('belt', 'start_robot', 'robot_may_move', 'running')):
            s.faults.add('an output is on although there is an alarm or the door is open')
        if edge_reset and alarm and not v['alarm'] and s.state != 'ready':
            s.faults.add('reset is accepted although the robot is not ready')
        blocked = v['running'] and s.state != 'done' and (s.dead and s.state == 'busy' or s.deaf and v['start_robot']) or v['running'] and s.late and s.state == 'done' or v['running'] and s.state == 'busy' and v['step'] == 0
        s.wait = s.wait + DT if blocked else 0.0
        if s.wait > LIMIT + 3:
            s.faults.add('the robot is blocked for a long time and there is no alarm')

    def go(s, seconds, **inputs):
        for _ in range(round(seconds / DT)):
            s.round(**inputs)
        return s

    def press(s, button, seconds=0.2):
        return s.go(seconds, **{button: True}).go(0.05, **{button: False})


# ---------------------------------------------------------------- cases
def cases(code):
    R = {}

    def case(name, c, ok):
        R[name] = (bool(ok) and not c.faults, sorted(c.faults))

    c = Cell(code).press('start_button').go(60)
    case(f'normal work, {c.jobs} parts in one minute', c, c.jobs >= 15 and not c.v['alarm'])
    c = Cell(code).go(5)
    case('nobody presses start', c, not c.v['running'])
    for what, name in (('dead', 'the robot stops in the middle'), ('deaf', 'the robot never answers'), ('late', 'the robot never becomes ready')):
        c = Cell(code).press('start_button').go(5)
        while c.state != 'busy' or c.job < 0.6:
            c.round()
        setattr(c, what, True)
        c.go(20)
        stopped = c.v['alarm'] and not c.v['running'] and not c.v['belt']
        c.press('reset_button').go(3)  # too early: the robot is not at home
        refused = c.v['alarm'] or what == 'deaf'
        c.home()
        c.press('reset_button').go(3)
        still = not c.v['running'] and not c.v['belt'] and not c.v['alarm']
        n = c.jobs
        c.press('start_button').go(20)
        case(name + ': alarm, reset, start', c, stopped and refused and still and c.jobs > n)
    c = Cell(code).press('start_button').go(5)
    while c.state != 'busy' or c.job < 0.6:
        c.round()
    c.press('reset_button').go(3)
    case('reset is pressed while the robot works', c, True)
    c = Cell(code).press('start_button').go(5)
    while c.state != 'busy' or c.job < 0.6:
        c.round()
    c.go(3, door_closed=False)
    off = not c.v['running']
    c.go(3, door_closed=True)
    still = not c.v['running'] and not c.v['belt']
    n = c.jobs
    c.press('start_button').go(20)
    case('the door opens and closes, then start', c, off and still and c.jobs > n)
    c = Cell(code).go(2, start_button=True, door_closed=False).go(5, door_closed=True)
    case('start is held while the door closes', c, not c.v['running'])
    c = Cell(code)
    c.state, c.dead = 'busy', True
    c.press('start_button').go(20)
    case('start while the robot is not ready', c, c.v['alarm'])
    c.home()
    c.go(3, reset_button=True, start_button=True).go(3)
    case('reset and start are pressed together', c, not c.v['running'])
    return R


def chance(code, n=300, seconds=120):
    """n cells in which buttons, door and faults change at any time"""
    F = {}
    jobs = 0
    for seed in range(n):
        r, c = random.Random(seed), Cell(code)
        b = dict(start_button=False, reset_button=False, door_closed=True)
        for _ in range(round(seconds / DT)):
            for k, up, down in (('start_button', 0.004, 0.05), ('reset_button', 0.003, 0.05), ('door_closed', 0.02, 0.0005)):
                if r.random() < (down if b[k] else up):
                    b[k] = not b[k]
            x = r.random()
            if x < 0.0004:
                setattr(c, r.choice(('dead', 'deaf', 'late')), True)
            elif x < 0.0012 and not c.v['running']:
                c.home()
            c.round(**b)
        jobs += c.jobs
        for f in c.faults:
            F[f] = F.get(f, 0) + 1
    return jobs, F


if __name__ == '__main__':
    P = program(open(CHAPTER).read())
    code = translate(P)
    good = True
    for k, (ok, faults) in cases(code).items():
        good &= ok
        print('ok   ' if ok else 'WRONG', k, '; '.join(faults))
    jobs, F = chance(code)
    good &= not F
    print(f'300 cells with buttons, door and faults at any time, 2 minutes each, {jobs} parts:', F or 'nothing forbidden happened')
    deck = open(ROOT + '/B2/B2_part1_deck.js').read()
    missing = [l for l in P.splitlines() if l.strip() and l.strip() not in deck]
    good &= not missing
    print('lines that the slides do not show:', missing or 'none')
    sys.exit(0 if good else 1)
