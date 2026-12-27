"""Force closure in the plane: can the fingers answer every push? The program of D1.G11.   python3 D1/D1_part2_code_force_closure.py"""
import numpy as np
from scipy.optimize import linprog


def wrenches(points, normals, mu, size):
    """one column for each edge of each friction cone: force x, force y, torque divided by the size of the thing"""
    W = []
    for p, n in zip(np.array(points, float), np.array(normals, float)):
        n = n / np.linalg.norm(n)                      # points into the thing
        t = np.array([-n[1], n[0]])                    # along the surface
        for f in (n + mu * t, n - mu * t):
            W.append([f[0], f[1], (p[0] * f[1] - p[1] * f[0]) / size])
    return np.array(W).T


def closure(W):
    """the largest t with W k = 0, all k >= t and sum(k) = 1. Closure if t > 0 and the columns span all three directions"""
    m = W.shape[1]
    r = linprog(np.r_[np.zeros(m), -1],
                A_eq=np.block([[W, np.zeros((3, 1))], [np.ones((1, m)), np.zeros((1, 1))]]), b_eq=[0, 0, 0, 1],
                A_ub=np.hstack([-np.eye(m), np.ones((m, 1))]), b_ub=np.zeros(m), bounds=(None, None))
    return r.success and -r.fun > 1e-9 and np.linalg.matrix_rank(W, tol=1e-9) == 3


if __name__ == '__main__':
    # a box, 100 mm x 60 mm, origin in its middle
    print('two fingers, opposite    ', closure(wrenches([(0, 30), (0, -30)], [(0, -1), (0, 1)], 0.5, 50)))
    print('two fingers, one corner  ', closure(wrenches([(50, 0), (0, -30)], [(-1, 0), (0, 1)], 0.5, 50)))
