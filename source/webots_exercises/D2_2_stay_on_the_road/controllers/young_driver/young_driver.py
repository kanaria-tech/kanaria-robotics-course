"""D2 part 2 - Stay on the road.  A young driver learns by watching.
The teacher drives first. The learner remembers what the camera saw and how the teacher steered."""
import random

from car import Car, three_pushes
from panel_setup import panel

LAPS = 1                   # laps that the teacher drives, 22.4 seconds each
WOBBLE = 0.0               # 0.5: somebody disturbs the teacher, who must steer back
CORRECTIONS = 0            # rounds in which the learner drives and the teacher says what is right
NEIGHBOURS = 3             # ask this many of the most similar memories
KICK = 35                  # degrees: how far somebody turns the car in an exam, three times
PRACTICE_KICK = 35         # degrees: the same in the rounds of corrections
TRIALS = 10                # exams of 10 seconds, on different parts of the road
SEED = 1                   # another number: other pushes
panel.use(globals())       # the control panel in the browser may replace the numbers above

car = Car(panel)
memory = []                                          # pairs (16 pixels, steering)
lessons = random.Random(SEED)                        # random numbers for the disturbed teacher and the corrections
exams = random.Random(34 + SEED)                     # the exams have their own: same SEED and KICK, same exams


def learner(pixels):
    """Look for the most similar pictures in the memory and do what the teacher did there."""
    def difference(pair):
        return sum((a - b) ** 2 for a, b in zip(pixels, pair[0]))
    nearest = sorted(memory, key=difference)[:NEIGHBOURS]
    car.show(pixels, nearest[0][0])
    return sum(steering for _, steering in nearest) / len(nearest)


# 1. Watch: the teacher drives.
for step in car.drive("the teacher drives", seconds=LAPS * 22.4, start=0.0):
    pixels, right = car.look(), car.teacher()
    memory.append((pixels, right))
    car.show(pixels)
    car.steer(right + car.wobble(WOBBLE, lessons))
print(f"The learner has {len(memory)} pictures" + (". The teacher has left the road, so the lesson ended early!" if car.left_the_road else f" of {LAPS} lap(s)"))

# 2. Try and be corrected: the learner steers, the teacher only comments.
for n in range(CORRECTIONS):
    for part in range(2):
        notes = []
        for step in car.drive(f"corrections, round {n + 1}", seconds=10, start=(n * 2 + part) / 16, pushes=three_pushes(PRACTICE_KICK, lessons)):
            pixels = car.look()
            notes.append((pixels, car.teacher()))
            car.steer(learner(pixels))
        memory += notes
    print(f"Correction {n + 1}: {len(memory)} pictures")

# 3. Exams: nobody helps.
passed = []                                          # True or False for each exam
for n in range(TRIALS):
    start = n * 0.618 % 1                            # all round the road, and the first ten exams of 100 are the same as with TRIALS = 10
    for step in car.drive(f"exam {n + 1} of {TRIALS}", seconds=10, start=start, pushes=three_pushes(KICK, exams)):
        car.steer(learner(car.look()))
    passed.append(not car.left_the_road)
    panel.show(good=sum(passed))
car.stop()
panel.result(**car.report(passed, len(memory)))
