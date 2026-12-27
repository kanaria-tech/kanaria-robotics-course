"""Helper code of the weeding robot. You do not have to change anything here, but reading is allowed."""
import json
import os
import random
from math import exp, hypot, log, pi
from controller import Supervisor

VALVE = 0.15          # seconds between the command and the first drop
OPEN = 0.10           # seconds: a valve cannot open for a shorter time
CAMERA, BAR = 0.45, -0.45    # metres in front of and behind the middle of the robot
HEIGHT = 1.02         # metres: camera above the leaves
ROW_Y, STEP, FIRST = (-0.36, 0.0, 0.36), 0.30, 0.35   # planting plan
WEIGHTS = (21.19, -0.951, -14.69)    # the network: only three numbers, trained on other beds


class Plant:
    def __init__(self, x, y):
        self.x, self.y, self.scores, self.sizes, self.done = x, y, [], [], False

    @property
    def p(self):
        return sum(self.scores) / len(self.scores)

    @property
    def size(self):
        return sum(self.sizes) / len(self.sizes)


class Bed:
    def __init__(self, speed, nozzle, rows, miss, kill, cut):
        self.speed, self.width, self.rows, self.miss, self.kill, self.cut = speed, nozzle / 100, rows, miss, kill, cut
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        name = os.path.splitext(os.path.basename(self.robot.getWorldPath()))[0]
        self.truth = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '.json')))   # only for the report
        self.motor, self.sensor = self.robot.getDevice('drive'), self.robot.getDevice('position')
        self.sensor.enable(self.dt)
        self.motor.setVelocity(speed)
        self.motor.setPosition(12.6)
        self.camera = self.robot.getDevice('camera')
        self.camera.enable(self.dt)
        self.board = self.robot.getDevice('board')
        self.k = 0
        self.plants, self.shots, self.spots, self.view = [], [], [], None
        self.dice = random.Random(3)
        self.f = 80 / 0.6044          # focal length in pixels: 80 / tan(half of the opening angle)
        self.ml, self.time, self.x = 0.0, 0.0, -1.2

    # ---------------------------------------------------------------- driving
    def step(self):
        if self.robot.step(self.dt) == -1:
            return False
        self.k += 1
        x = self.sensor.getValue()
        self.x = -1.2 if x != x else x - 1.2
        self.time = self.k * self.dt / 1000
        self.valves()
        return self.x < 10.85

    def new_picture(self):
        return self.k % 20 == 5

    # ---------------------------------------------------------------- seeing
    def find_plants(self):
        """connected green areas; those that touch the border of the picture are left out"""
        w, h, im = 160, 120, self.camera.getImage()
        self.image = im
        b, g, r = im[0::4], im[1::4], im[2::4]
        green = [gi > ri + 10 and gi > bi + 10 for gi, ri, bi in zip(g, r, b)]
        seen, out = bytearray(w * h), []
        for start in range(w * h):
            if not green[start] or seen[start]:
                continue
            seen[start], stack, area = 1, [start], []
            while stack:
                i = stack.pop()
                area.append(i)
                c = i % w
                for j in ((i - 1) if c else -1, (i + 1) if c < w - 1 else -1, i - w, i + w):
                    if 0 <= j < w * h and green[j] and not seen[j]:
                        seen[j] = 1
                        stack.append(j)
            if len(area) < 9:
                continue
            us, vs = [i % w for i in area], [i // w for i in area]
            if min(us) == 0 or max(us) == w - 1 or min(vs) == 0 or max(vs) == h - 1:
                continue
            n = len(area)
            u, v = sum(us) / n + .5, sum(vs) / n + .5
            out.append(dict(x=self.x + CAMERA + (60 - v) / self.f * HEIGHT, y=(80 - u) / self.f * HEIGHT,
                            size=200 * HEIGHT / self.f * (n / pi) ** .5,                       # diameter in cm
                            colour=sum(r[i] for i in area) / max(1, sum(g[i] for i in area)),    # red divided by green
                            box=(min(us), min(vs), max(us), max(vs))))
        self.found = out
        return out

    def network(self, spot):
        """how sure is it that this is a weed?  0 to 1"""
        s = WEIGHTS[0] + WEIGHTS[1] * spot['size'] + WEIGHTS[2] * spot['colour']
        if self.rows:                 # Bayes: how likely is this place for a lettuce, how likely for a weed?
            d = 100 * min(hypot(spot['y'] - y, (spot['x'] - FIRST + STEP / 2) % STEP - STEP / 2) for y in ROW_Y)
            lettuce, weed = exp(-d * d / (2 * 2.0 ** 2)) / (2 * pi * 2.0 ** 2), 1 / (30 * 36)
            s += max(-5, min(5, log(weed / max(lettuce, 1e-9))))
        spot['p'] = 1 / (1 + exp(-s))
        return spot['p']

    def remember(self, spot, p):
        for q in self.plants:
            if hypot(q.x - spot['x'], q.y - spot['y']) < 0.04:
                q.scores.append(p)
                q.sizes.append(spot['size'])
                break
        else:
            q = Plant(spot['x'], spot['y'])
            q.scores.append(p)
            q.sizes.append(spot['size'])
            self.plants.append(q)
        if spot is self.found[-1]:
            self.draw()

    # ---------------------------------------------------------------- acting
    def under_the_nozzles(self, lead):
        reach = self.x + BAR + self.speed * (lead + OPEN / 2)
        out = [q for q in self.plants if not q.done and q.x <= reach]
        for q in out:
            q.done = True
        return out

    def spray(self, plant):
        n = int((plant.y + 0.60) // self.width)
        self.shots.append([self.time + VALVE + self.dice.gauss(0, 0.012), n, None])
        plant.sprayed = True

    def valves(self):
        for s in self.shots:
            if s[2] is None and self.time >= s[0]:
                s[2] = self.x + BAR
            elif s[2] is not None and len(s) == 3 and self.time >= s[0] + OPEN:
                a, b = s[2] - 0.02, self.x + BAR + 0.02
                s.append(b)
                y = -0.60 + s[1] * self.width
                self.wet(a, b, y, y + self.width)

    def wet(self, a, b, y0, y1):
        self.ml += (b - a) * (y1 - y0) * 100          # 1 millilitre for 100 square centimetres
        self.spots.append((a, b, y0, y1))
        i = len(self.spots) - 1
        node = self.robot.getFromDef('S%d' % i)
        if node:
            node.getField('scale').setSFVec3f([b - a, y1 - y0, 1])
            node.getField('translation').setSFVec3f([(a + b) / 2, (y0 + y1) / 2, 0.001])
        for t in self.truth:
            if not t.get('dead') and self.hits((a, b, y0, y1), t):
                t['dead'] = True
                self.robot.getFromDef(t['n'] + 'C').getField('baseColor').setSFColor([0.55, 0.30, 0.10] if t['n'][0] == 'W' else [0.90, 0.20, 0.12])

    @staticmethod
    def hits(s, t):
        """a plant dies if the liquid reaches its inner half"""
        dx, dy = max(s[0] - t['x'], 0, t['x'] - s[1]), max(s[2] - t['y'], 0, t['y'] - s[3])
        return hypot(dx, dy) < t['r'] / 2

    # ---------------------------------------------------------------- showing
    def draw(self):
        d, im, w = self.board, self.image, 160
        rows = []
        for v in range(120):
            line = b''.join(im[4 * i:4 * i + 4] * 3 for i in range(v * w, v * w + w))
            rows.append(line * 3)
        pic = d.imageNew(b''.join(rows), d.BGRA, 480, 360)
        d.setColor(0x17212B)
        d.fillRectangle(0, 0, 760, 372)
        d.imagePaste(pic, 274, 6, False)
        d.imageDelete(pic)
        d.setFont('Arial', 13, True)
        for s in self.found:
            u0, v0, u1, v1 = [3 * k + (6 if i % 2 else 274) for i, k in enumerate(s['box'])]
            weed = s['p'] > self.cut
            d.setColor(0xFF6A3C if weed else 0x5CE0E0)
            for k in range(3):
                d.drawRectangle(u0 - 3 - k, v0 - 3 - k, u1 - u0 + 9 + 2 * k, v1 - v0 + 9 + 2 * k)
            d.drawText('%.2f' % s['p'], u0 - 2, max(6, v0 - 22))
        w_, l_ = [t for t in self.truth if t['n'][0] == 'W'], [t for t in self.truth if t['n'][0] == 'L']
        d.setFont('Arial', 17, True)
        for i, (text, col) in enumerate((('orange: weed', 0xFF6A3C), ('teal: lettuce', 0x5CE0E0), ('%.1f s   %.2f m/s' % (self.time, self.speed), 0xFFFFFF),
                                         ('weeds hit: %d' % sum(1 for t in w_ if t.get('dead')), 0xFFFFFF), ('lettuces hit: %d' % sum(1 for t in l_ if t.get('dead')), 0xFFB43C), ('liquid: %.0f ml' % self.ml, 0xFFFFFF))):
            d.setColor(col)
            if text:
                d.drawText(text, 20, 136 + 32 * i)

    def report(self):
        weeds, crops = [t for t in self.truth if t['n'][0] == 'W'], [t for t in self.truth if t['n'][0] == 'L']
        near = lambda t: min(self.plants, key=lambda q: hypot(q.x - t['x'], q.y - t['y']), default=None)
        missed = [t for t in weeds if not t.get('dead')]
        unseen = doubt = beside = 0
        for t in missed:
            q = near(t)
            if q is None or hypot(q.x - t['x'], q.y - t['y']) > max(0.03, t['r'] * .6):
                unseen += 1
            elif getattr(q, 'sprayed', False):
                beside += 1
            else:
                doubt += 1
        dead = [t for t in crops if t.get('dead')]
        wrong = sum(1 for t in dead if getattr(near(t), 'sprayed', False) and hypot(near(t).x - t['x'], near(t).y - t['y']) < 0.05)
        a, b, c, m = self.miss * len(missed), self.kill * len(dead), 0.1 * self.ml, self.time
        print('REPORT   %.2f m/s, CUT %.2f, nozzle %.0f cm, planting plan %s' % (self.speed, self.cut, self.width * 100, 'used' if self.rows else 'not used'))
        print('  weeds    %3d: %d hit, %d missed (%d taken for lettuce, %d not found alone, %d shot beside)' % (len(weeds), len(weeds) - len(missed), len(missed), doubt, unseen, beside))
        print('  lettuces %3d: %d killed (%d taken for weeds, %d by a shot for a neighbour)' % (len(crops), len(dead), wrong, len(dead) - wrong))
        print('  liquid   %.0f ml (the whole bed would need 1200 ml), time %.0f s' % (self.ml, m))
        print('  COST     missed %d + killed %d + liquid %.0f + time %.0f = %.0f cents   (doing nothing: %d cents)' % (a, b, c, m, a + b + c + m, self.miss * len(weeds)))
        print('End of the report', flush=True)
        self.motor.setVelocity(0)
