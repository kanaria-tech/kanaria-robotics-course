# A5, part 2: Home in time

Introduction to Robotics, exercise for lecture A5, part 2. Not collected, not graded.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. First answer the questions under "Before you open the world" with a pencil. Then in Webots: File > Open World, and choose
   `worlds/home_in_time.wbt`. Nothing is downloaded. The first run starts by itself. If the simulation is paused, press play.
3. A courier robot leaves its garage and drives down the street. When your program says so, it turns round. The board shows the
   charge of the battery over the distance: teal on the way out, red on the way home.
   This is a model world: 1 metre in the picture is 100 metres in reality, and 1 second is 1 minute.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

**The goal:** get as far as possible, and always come home. As delivered, the robot turns round when half of the energy is gone.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the gauge over the way (to the right: away from home, down: less energy), and the voltage of one battery cell.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/courier/courier.py`. The values at the top are the same as in the panel. You can also change them there: save
the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

| In the program | Start value | What it is |
| --- | --- | --- |
| `RULE` | `"turn_back"` | who decides about turning round: `"turn_back"`, the function in the program, or `"plan"`, the finished better rule |
| `RESERVE` | 3.0 | Wh, for the rule `"plan"`. The delivered `turn_back` does not use it |
| `SPEED` | 1.0 | m/s |
| `LOAD` | 0 | kg of parcels |
| `COLD` | `False` | `True`: a winter day, −10 °C |
| `BATTERY` | 36.0 | Wh, when it is full |

## Data sheet of the courier

| | |
| --- | --- |
| Mass | 40 kg |
| Battery | 36 Wh, new, at 20 °C, six cells in a row |
| Always on (computer, sensors, radio, lamps) | 40 W |
| The electronics switch the battery off | when a cell has only 3.0 V |
| Street | the first 400 m go downhill with 8%, then it is flat, end at 1,200 m |

Power from the battery in watts, without parcels:

| Speed | Flat | Uphill 8% | Downhill 8% |
| --- | --- | --- | --- |
| 0.5 m/s | 51 | 77 | 40 |
| 1.0 m/s | 66 | 119 | 40 |
| 1.5 m/s | 92 | 170 | 40 |
| 2.0 m/s | 133 | 237 | 40 |

One helpful line: energy in Wh = power in W × distance in m / speed in m/s / 3600. For every other speed, and with parcels, the function
`power(speed, load, slope)` in `tools.py` gives the watts; the slope is 0.08 uphill and 0 on the flat street.

## Before you open the world

- How many Wh does the robot need for the last 400 m, uphill, at 1 m/s? And how many for the 400 m downhill at the beginning?
- As delivered, it turns round when half of the energy is gone. Does it come home? Write your answer down now: the first run starts by itself.

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | Half of the energy for each way: is that fair? Where will it stop? |
| 2 | `RULE = "plan"`: the energy for the way home, piece by piece, and a reserve of 3 Wh. Or write this rule yourself | How far does it get now? |
| 3 | `RULE = "plan"` with `SPEED = 0.5`, `1.5`, `2.0` (number 2 was at 1.0) | Which speed gets farthest and still comes home? |
| 4 | `RULE = "plan"` with `LOAD = 20` | The rule does not know about the parcels. Where does the robot stop? |
| 5 | `RULE = "plan"` with `COLD = True` | Does it come home? |
| 6 | The same with `RESERVE = 10.0`, then `14.0` | Which reserve is enough? How much shorter is the trip then? |

All other values are the start values of the table above. The buttons of the panel do this for you.

**Your own rule** (instead of `"plan"` in number 2). Write it in the function `turn_back(charge, distance)`. It gets the gauge in Wh and the
distance from home in metres, and it returns `True` when it is time to go home. How many metres of the way home are on the hill? How many are
flat? Each piece has its own power in the table above. Save the file, press **Back to the values in the program**, choose
**turn_back()** and press **Run with these values**. Compare the result with the one of `"plan"`: is your rule as good? From then on, experiment 1
uses your rule, too. The delivered line was `return charge < BATTERY / 2`.

## What we measured

Webots R2027a. The program uses no random numbers: the same values give the same result.

| Setting | Farthest point | Result |
| --- | --- | --- |
| 1. As delivered, 1.0 m/s | 1,136 m | **battery off, 309 m from home**, gauge at 1.4 Wh |
| 2. Plan with 3 Wh reserve, 1.0 m/s | 818 m | home after 27 minutes, 3.0 Wh left |
| 3. The same at 0.5 m/s | 526 m | home after 35 minutes, 3.0 Wh left |
| 3. The same at 1.5 m/s | **913 m** | home after 20 minutes, 3.0 Wh left |
| 3. The same at 2.0 m/s | 878 m | battery off, 47 m from home, gauge at 4.5 Wh |
| 3. 2.0 m/s with 5 Wh reserve | 826 m | home after 14 minutes, 4.9 Wh left |
| 4. 1.0 m/s, 20 kg of parcels, 3 Wh reserve | 790 m | battery off, 103 m from home, gauge at 2.3 Wh |
| 5. 1.0 m/s, cold, 3 Wh reserve | 818 m | battery off, 317 m from home, gauge at 13.4 Wh |
| 6. 1.0 m/s, cold, 10 Wh reserve | 628 m | battery off, 114 m from home, gauge at 13.8 Wh |
| 6. 1.0 m/s, cold, 14 Wh reserve | 520 m | home after 17 minutes, 14.0 Wh left |

The 14 Wh are only just enough: with 13.5 Wh the robot stops 13 m from home, and with 14 Wh and 1.1 m/s it stops 29 m from home.

**Why is there a little less left than the reserve?** In number 2 it is 2.97 Wh and not 3.00. The robot asks its rule every 1.2 s, and between
two questions it drives on, away from home. This metre has to be paid twice. The faster the robot, the more is missing: up to 0.06 Wh at
1 m/s, up to 0.10 Wh at 2 m/s and up to 0.19 Wh at 3 m/s. A real robot has the same effect.

Sometimes it is close. With `SPEED = 2.9`, `BATTERY = 25` and `RESERVE = 16.5` the battery switches off 0.2 m from home. That is not home.

**What to take away**

- "Half of the energy for each way" is only right if both ways cost the same.
- Driving slowly does not save energy when the computer is always on. Driving very fast does not either. The speed that needs the least
  energy lies between. It is not always the safest one.
- At high power the voltage of the battery falls, and the electronics switch off although the gauge is not at zero.
- The gauge counts what was taken out. It does not know that the battery is cold, old or tired.

<details><summary>One possible rule for number 2</summary>

Import `power` at the top of the program:

```python
from tools import HILL, Street, plan, power
```

```python
def turn_back(charge, distance):
    flat, up = power(SPEED, 0, 0), power(SPEED, 0, 0.08)       # W, or the two numbers of the table: 66 and 119 at 1 m/s
    seconds_flat = max(0, distance - HILL) / SPEED
    seconds_up = min(distance, HILL) / SPEED
    need = (flat * seconds_flat + up * seconds_up) / 3600      # Wh
    return charge < need + RESERVE
```

It gives the same results as `"plan"`: 818 m and 3.0 Wh with the start values. This function uses `RESERVE`, too.
</details>

## What the simulation leaves out

- The robot does not really roll; it is moved along the street. What is calculated is the energy: rolling, hill, air, what is always on,
  and a simple battery with six cells and an inner resistance, which also makes heat.
- "Cold" means here: 25% less capacity and an inner resistance that is 2.4 times as high. Real batteries differ. The data sheet of the
  cell tells you. A real battery also warms itself while it works, and the robot rolls worse in the cold.
- Going downhill, the robot brakes and wins nothing back. Many real robots do, a little.
- The program calculates in steps of 0.1 s. When a cell reaches 3.0 V within a step, it finds the moment, and the robot stops there.
- The robot turns round at once and always drives with the same speed. So take a reserve from a test on the road, and not from a
  simulation.

## Going further

- Change `turn_back` so that it works with parcels, too: `power(SPEED, LOAD, 0.08)` gives the watts uphill. Not all of the power grows with
  the mass. How far does the robot get now with 20 kg?
- Let the robot learn: compare the energy that was used on the way out with the plan, and correct the plan for the way home. Which errors
  can the robot find in this way? Try it with `LOAD = 20` and with `COLD = True`. A hint: how many watts does it need downhill?
- `BATTERY = 28.0` is an older battery. It holds only 28 Wh, its inner resistance is higher, and its gauge has been set to the new value. Does
  the rule still work? And on a winter day?

---
World and program written for this course. You may change and reuse them freely.
