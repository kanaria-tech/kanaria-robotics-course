"""The grasp that forgives most errors. The program of D1.G14, with the six things of the exercise D1_2_hold_it.   python3 D1/D1_part2_code_robust_choice.py"""
import os, sys

import numpy as np


def robust_choice(grasps, works, sigma, n=100):
    """works(g, e): True or False for one error e. Returns the grasp with the best mean and its mark in a new test"""
    if len(grasps) == 0:
        return None, 0.0
    rng = np.random.default_rng(0)
    draw = lambda: rng.normal(0, sigma, (n, len(sigma)))
    E = draw()                       # the same errors for all grasps
    S = [np.mean([works(g, e) for e in E]) for g in grasps]
    print(f'chosen with {max(S):.2f}', end=', ')
    best = grasps[int(np.argmax(S))]
    mark = np.mean([works(best, e) for e in draw()])        # new errors: the mark of a winner is too good
    return best, mark


if __name__ == '__main__':
    HERE = os.path.dirname(os.path.abspath(__file__))
    sys.path[:0] = [HERE, HERE + '/../webots_exercises/D1_2_hold_it/controllers/hold']
    import tools
    from D1_part2_robust import P_side

    sigma = np.array([7.0, np.radians(5)])             # millimetres to the side, turn in radians
    for i, (name, _, _, outline, middle) in enumerate(tools.THINGS):
        # the 60 best guesses by angle and arm
        grasps = sorted(tools.candidates(outline, middle, 400, i), key=lambda g: g.angle + g.arm)[:60]
        print(name, end=': ')
        g, mark = robust_choice(grasps, lambda g, e: P_side(g, outline, *e), sigma)
        print(f'new test {mark:.2f}', end=', ')
        if mark < 0.9:
            print('no good grasp: look from another side')
        else:
            print(f'{g.angle:.0f} degrees crooked, arm {g.arm:.0f} mm, room {g.room:.0f} mm')
