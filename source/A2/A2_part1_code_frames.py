import numpy as np

def pose(R, t):
    T = np.eye(4)
    T[:3, :3], T[:3, 3] = R, t
    return T

# camera above the table, looking straight down
R = np.array([[0, -1, 0], [-1, 0, 0], [0, 0, -1]])
base_T_cam = pose(R, [0.50, 0.10, 0.80])

cup_cam = np.array([0.05, -0.12, 0.74, 1])
print(base_T_cam @ cup_cam)

cam_T_base = np.linalg.inv(base_T_cam)
print(cam_T_base @ base_T_cam @ cup_cam)

assert np.allclose(R.T @ R, np.eye(3))
assert np.isclose(np.linalg.det(R), 1)
