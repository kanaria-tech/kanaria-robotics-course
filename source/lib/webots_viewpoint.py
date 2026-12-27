import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys, math, numpy as np, subprocess, re
from scipy.spatial.transform import Rotation as R


def vp(pos, look, fov=0.6):
    f = np.array(look, float) - pos
    f /= np.linalg.norm(f)
    l = np.cross([0, 0, 1], f)
    l /= np.linalg.norm(l)
    u = np.cross(f, l)
    v = R.from_matrix(np.column_stack([f, l, u])).as_rotvec()
    a = np.linalg.norm(v)
    v = v / a
    return f"fieldOfView {fov};orientation {v[0]:.6f} {v[1]:.6f} {v[2]:.6f} {a:.6f};position {pos[0]} {pos[1]} {pos[2]}"
