from math import sin

g, L = 9.81, 1.0           # gravity, length
angle, speed = 0.87, 0.0   # 50 degrees, at rest
h = 0.002                  # time step in seconds

for k in range(round(10 / h)):     # 10 seconds
    accel = -g / L * sin(angle)    # 1. acceleration
    speed += h * accel             # 2. speed
    angle += h * speed             # 3. position
print(round(angle, 3))
