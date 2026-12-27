# B4: Through the door

Introduction to Robotics, exercise for lecture B4. Not collected, not graded.

A robot of 40 kg opens a door and drives through it. Wheels, upper body and arm have to work together, and the robot can fall over.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 2, so write your guess down now.

In the first second the robot takes the yellow bar of the door. Then wheels and arm move together. The closer pushes the door shut with
30 N at the handle. The hand has to go round, because the handle moves on a circle.

1. **What do the wheels do?** Do they follow the same circle, do they drive straight ahead, or do they drive to and fro?
2. **Does the robot get through the door?**

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/through_the_door.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. At the end the console prints one line with the result.
   All times are counted from the moment when the hand holds the bar.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Values marked "live" change at once.
- **This run:** the robot, its hand and the edge of the door seen from above, and the reserve (see below).
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/door/door.py`. The ten values at the top are the same as in the panel. You can also change them there:
save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.

If you change the values in the file, put them back before the next experiment. As delivered:

```python
MOVE, DOOR, CLOSER, LEAN, FIRST = "both", "push", 30, 0.0, "door"
FRICTION, COMFORT, FOLLOW, SPEED, TRY = 0.8, 0.60, 4.0, 0.25, 0
```

## What you see on the floor

Beside the robot lies a green ruler, as long as the distance between its wheels (40 cm).

- **Black and white disc:** the centre of mass, seen from above.
- **Orange disc:** the centre of pressure. Here the floor pushes against the robot, all wheels taken together. The disc is calculated, not measured.
- **Reserve:** the way from the orange disc to the end of the ruler. At 0 cm the first wheels lift, if the push is slow.

The reserve is an **estimate**. The program calculates it from the centre of mass and from the push that it orders. It does not know the acceleration
of the robot, and it does not know what touches the base. So the reserve can be wrong in both directions:

- `SPEED = 0.8`, `TRY = 1`: the reserve goes down to -3 cm for a moment, and the robot still gets through.
- `COMFORT = 0.40`: the reserve is never below 11 cm. But the door touches the corner of the base and turns the robot away.

## How a run ends

| End | Exactly |
| --- | --- |
| through | The middle of the robot is 1.5 m behind the door frame. The hand may still hold the bar |
| open | Pull door only: open by 70°. The robot does not drive around the door |
| stuck | For 3 s the door turned by less than 0.6°, and the robot moved by less than 1 cm and turned by less than 0.6° |
| turned away | The robot has turned by more than 60° from its way |
| fell over | The robot is tilted by more than 10°, in any direction |
| lost the handle | The hand pulled or pushed along the door with more than 100 N |
| too slow | None of these after 40 s |
| no handle | The hand did not find the bar within 5 s |

## What the robot knows, and what it can do

- It knows where the handle is, and it knows the circle on which the handle moves. A real robot has to find this out (lecture, Go deeper B4.G9).
- It holds the bar with a hook that can turn around the bar. It loses the bar when the hand pulls or pushes **along the door** with more than 100 N.
- It has four drives: wheels (all turn equally), upper body (forwards and backwards by 15 cm), shoulder, elbow. The hand is 1.0 m above the floor.
- The hand is led by a virtual spring (1,200 N/m). The program never orders more than 150 N.
- The program wants to keep the hand within 86 cm of the shoulder. The door can pull the arm a little longer.
- The wheels speed up with 0.6 m/s² and never drive faster than 0.5 m/s. The rule in `wheels()` gives a **wanted** speed.
- The robot calculates the speed of its hand from its own sensors: wheels, turning of the base, joints. If the wheels slide, this speed is wrong,
  as at a real robot.

## Seven experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | `MOVE = "arm"`, then `"wheels"` | One moves, the other one stays stiff. How far does the door open? |
| 2 | Nothing | The hand follows a circle. What do the wheels do? |
| 3 | `DOOR = "pull"` | The rule for the wheels stays the same. What will happen? |
| 4 | `CLOSER = 60`, then `90` | Is the robot heavy enough? |
| 5 | `CLOSER = 90`, `LEAN = 0.15` | Is it enough to lean? Then the same with `TRY = 9` |
| 6 | `CLOSER = 60`, `FRICTION = 0.15` | The floor is wet. What happens now? |
| 7 | `CLOSER = 90`, `FIRST = "balance"`, first without and then with `LEAN = 0.15` | The robot may not push harder than its balance allows. Does the door open? |

**The task in experiment 7, after both runs:** compare the largest pushes. Which push should the function `allowed_push` allow for the upright and
for the leaning robot? Calculate it on paper. Then find the mistake, repair the function and do **both** runs again. (Solution at the end.)

The buttons use `TRY = 0`: start, door and floor as planned. Two equal runs are then equal. For another try, choose the number and press
**Run with these values**.

## What we measured

Webots R2027a. Each line: 10 tries with `TRY` = 1 to 10. In each try the start, the closer and the grip are a little different
(standard deviations: 2 cm forwards, 1 cm sideways, 1°, 5% and 5%). The largest push and the smallest reserve of each try were noted. The table shows
their averages over the 10 tries, in brackets the smallest and the largest value. "Push" is the force that the program orders.

| Experiment | Result of 10 tries | Largest push | Smallest reserve |
| --- | --- | --- | --- |
| 1. Only the arm | 10 stuck, door open by 16° (15 to 20) | 80 N (74 to 88) | 11.4 cm |
| 1. Only the wheels | 10 lost the handle at 15° (14 to 17) | 103 N (103 to 104) | 8.8 cm |
| 2. Both | **10 through**, after 8.5 s | 39 N (35 to 42) | 11.6 cm (11.0 to 12.8) |
| 3. Pull door | **10 open** (70°), after 4.1 s | 40 N (37 to 43) | 8.5 cm (7.8 to 9.3) |
| 4. Closer 60 N | **10 through**, after 8.6 s | 76 N (66 to 81) | 2.1 cm (0.9 to 4.7) |
| 4. Closer 90 N | 10 fell over, after 0.7 s | 99 N (94 to 102) | below 0 |
| 5. Closer 90 N, leans 15 cm | **9 through**, 1 fell over (`TRY = 9`) | 109 N (100 to 113) | 1.1 cm (0.0 to 3.4) |
| 6. Closer 60 N, wet floor | 10 turned away after 1.3 s (door open by 9 to 25°). The wheels slid by 32 cm | 73 N (63 to 77) | 3.2 cm (2.0 to 5.4) |
| 7. Balance first, upright | 10 stuck at 1° | 71 N | 3.3 cm |
| 7. Balance first, leans | 10 stuck at 1° | 71 N | 10.8 cm |
| 7. Repaired, upright | 10 stuck at 1° | 75 N | 2.1 cm |
| 7. Repaired, leans | **10 through**, after 10.0 s | 102 N (100 to 104) | 2.9 cm (2.9 to 3.4) |

10 of 10 does not mean "always". The 95% interval goes from 69% to 100%: a robot that fails at one door in four gets 10 of 10 in 6 of 100 such series.

**What to take away**

- The arm alone is too short, the wheels alone cannot go round a corner. Together they need one short rule: keep the hand 60 cm in front of the shoulder.
- The same rule opens a pull door. The hand comes closer, so the rule gives a negative speed and the robot drives backwards.
- The push at the hand and the weight of the robot turn it in opposite directions. For a slow push the robot tips at push x height = weight x distance to the back wheels.
- Leaning moves the weight. On a wet floor it does not help (10 of 10 leaning robots turned away, too): there the wheels slide before the robot tips.
- First calculate the limit, then choose the push. And calculate the limit for the robot as it stands **now**.

## Physics or artefact?

We tested the simulated robot against pencil and paper before we used its numbers (`source/B4/B4_webots_checks.py`).

| Test | Simulation | Pencil and paper |
| --- | --- | --- |
| Slowly growing force in the middle, front wheels lift, upright | 83.0 N | 82.8 N |
| ... body leans by 15 cm | 112.4 N | 112.2 N |
| Hand pushes against a blocked door, upright | 82.3 N | 83.6 N |
| ... body leans by 15 cm | 110.2 N | 111.0 N |
| Hand pulls, upright | 74.4 N | 73.4 N |
| Robot slides by 1 cm, grip 0.10, force in the middle | 43 N | 39 N |
| ... the hand pushes, 29 cm beside the middle: the robot also turns | 35 N | at most 39 N |
| Closer, from 90° to 12°, from rest | 5.1 s | 5.1 s |

Two things looked like physics and were not. Both are repaired in this world.

- **A robot that could not fall.** Our first hand was joined to the bar by a hinge. The hinge also held the robot upright, like a person who hangs on a railing.
  Measured with this hinge: a closer of 120 N, a push of 139 N, and not even 0.1° of tilt. Now the hand can turn in all directions on the bar.
  A real hand that closes firmly around a bar does carry some torque. The truth lies between the two.
- **A robot that fell in slow motion.** Webots stops the calculation of things that hardly move, to save time. A robot that stands on its back wheels and
  begins to fall hardly moves at first. Pushed with 95 N, it had tilted by only 1.3° after 5 s. Correct is 10° after 0.5 s. `physicsDisableLinearThreshold` and
  `physicsDisableAngularThreshold` are now 0.

**What the simulation leaves out:** fingers and their grip, a latch and a door handle that must be turned, a sill on the floor, measuring errors, delay,
motors that get hot, a tyre that bends, and people on the other side of the door.
So "10 of 10 through" does not say that such a robot is safe. At a real door somebody first has to look at people, fingers, trapping, collisions and
a door that suddenly comes free.
Base, wheels and door can touch each other and the wall. The upper body and the arm have no collision shape and touch nothing.
The wall on the side of the handle is drawn only 30 cm high, so that you can see the robot. The elbow swings through the place where a real wall would be. The closer pushes with the same force at every angle above 1°, and with less just before the door is shut; most real ones push differently at each angle.
So the numbers are true for this robot and this door. The two limits, tipping and sliding, exist for every robot that pushes.

## Going further

- How heavy may the door be? Find the largest `CLOSER` that the leaning robot opens, and test it with ten different values of `TRY`.
- `SPEED = 0.8` with a closer of 30 N: why is the push so large, although the door is light? (Ours: 105 N, and 7 of 10 robots fell.)
- Let the robot lean only when it needs to: calculate `LEAN` from `CLOSER`.
- `COMFORT = 0.40` or `0.80`: both go wrong, in different ways. Why? (With 0.40, watch the front corner of the base and the door.)

**Solution of the task in experiment 7:** delete the line `centre = 0.20` in `allowed_push`. The function already receives the right distance from the
main loop, `robot.centre`. The line replaces it by 20 cm, as if the centre of mass were always exactly in the middle. The upright robot has 21 cm, because
its arm is in front: 75 N allowed, and still too little for this door. The leaning robot has 28 cm: about 100 N allowed, and the door opens.

---
World and program written for this course. You may change and reuse them freely.
