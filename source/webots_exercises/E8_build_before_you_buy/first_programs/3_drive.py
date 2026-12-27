"""Program 3 for a real Bookworm: it drives slowly and stops by itself.   (MicroPython, Raspberry Pi Pico 2)
It is a program for the first metres. It does not count its wheels and it sees no tape: both come later, for version 2.
A program is never the only protection. Test it first with the wheels in the air. Then on the free floor: one person walks beside the
robot with a hand at the main switch. "No echo" lets it drive on, and a turned wall or a curtain sends no echo either.
The numbers belong to a pack of three cells, motors of 126 rpm at 12 V and wheels of 80 mm. Other parts: change CELLS, TURNS and WHEEL.
Pins: as in programs 1 and 2."""
from machine import ADC, PWM, Pin, time_pulse_us
from time import sleep_ms, sleep_us, ticks_add, ticks_diff, ticks_ms

SECONDS = 2.0                           # never longer than this. 2 s are about 50 cm. For the 2 m of version 1: 8.0
SPEED = 0.35                            # m/s
START = 1.0                             # s until it has this speed
STOP = 47                               # cm in front of the sensor: here it stops. The line is at 40 cm. Measure, and change it
CELLS = 3                               # in your battery pack: 11.1 V has three, 7.4 V has two
TURNS = 126 * 3.7 * CELLS / 12          # rpm at full power. Data sheet: 126 rpm at 12 V
WHEEL = 0.080                           # m
LEFT, RIGHT = 1.000, 1.000              # your calibration
full = TURNS / 60 * 3.1416 * WHEEL      # m/s at full power
if not (0 < SPEED <= full < 2 and START > 0 and 0 < SECONDS <= 10 and STOP >= 20 and CELLS in (2, 3) and 0.9 < LEFT < 1.1 and 0.9 < RIGHT < 1.1):
    raise ValueError("Look at the numbers at the top of the program")            # BEFORE anything is switched on

driver = Pin(15, Pin.OUT, value=0)      # 0: the motor drivers sleep
left, right = PWM(Pin(10), freq=20000, duty_u16=0), PWM(Pin(13), freq=20000, duty_u16=0)
for number, value in ((11, 1), (12, 0), (16, 1), (17, 0)):
    Pin(number, Pin.OUT, value=value)   # both wheels forwards
trigger, echo, battery = Pin(2, Pin.OUT, value=0), Pin(3, Pin.IN), ADC(26)
last = []                               # the last three answers of the distance sensor


def look():
    """Asks the distance sensor. None: no answer, or the wire is already 1 before we ask. 999: no echo within 1 m."""
    stuck = echo.value()
    trigger.on()
    sleep_us(10)
    trigger.off()
    t = time_pulse_us(echo, 1, 6000)    # after 6 ms (1 m) we do not wait any longer
    last.append(None if stuck or t == -2 else 999.0 if t == -1 else t * 0.0171)
    del last[:-3]


def distance():
    """cm, the middle one of the last three answers. None: two of three are missing."""
    known = sorted(x for x in last if x is not None)
    return known[(len(known) - 1) // 2] if len(known) > 1 else None


def volts():
    return battery.read_u16() / 65535 * 3.3 * 4.9


def set_wheels(speed):
    left.duty_u16(int(65535 * min(1.0, speed / full / LEFT)))
    right.duty_u16(int(65535 * min(1.0, speed / full / RIGHT)))


def reason_to_stop():
    if ticks_diff(ticks_ms(), begin) > 1000 * SECONDS:
        return "time is over"
    if distance() is None:
        return "the distance sensor does not answer"
    if lowest < 3.3 * CELLS:            # volts
        return "battery low"
    if distance() <= STOP:
        return "something is in front of me"


for _ in range(3):                      # look first, then drive
    sleep_ms(61)
    asked = ticks_ms()
    look()
speed, late, lowest = 0.0, 0, volts()
begin = appointment = ticks_ms()
try:
    driver.on()
    while True:
        if ticks_diff(ticks_ms(), asked) > 60:
            asked = ticks_ms()          # more than 60 ms apart
            look()
        lowest = min(lowest, volts())
        why = reason_to_stop()
        if why:
            set_wheels(0.0)             # driver on, power 0:
            sleep_ms(300)               # the motors brake
            break
        speed = min(SPEED, speed + SPEED / START * 0.020)
        set_wheels(speed)               # soft start
        appointment = ticks_add(appointment, 20)
        rest = ticks_diff(appointment, ticks_ms())
        if rest > 0:
            sleep_ms(rest)              # one round: 20 ms
        else:
            late += 1                   # this round was too long
            appointment = ticks_ms()    # no hurry to catch up
finally:                                # after an error, too
    for switch in (driver.value, left.duty_u16, right.duty_u16):
        try:
            switch(0)                   # 0 = off, driver first
        except Exception as error:      # one error does not
            print("While stopping:", error)  # stop the rest
print("Stopped:", why)
print("Lowest battery voltage:", round(lowest, 1), "V.  Rounds that were too long:", late)
