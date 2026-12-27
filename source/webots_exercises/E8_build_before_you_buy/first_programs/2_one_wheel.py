"""Program 2 for a real Bookworm: it turns one wheel, slowly up to half power, and says how fast it is.   (MicroPython, Raspberry Pi Pico 2)
Wheels in the air, and one person has a hand at the main switch: a program is never the only protection.
Program 1 must count this wheel before you start. Use SIDE = "left", then SIDE = "right", and compare.
Pins of the left wheel: 10 power, 11 and 12 direction, 6 counter. Right wheel: 13, 16, 17 and 7. Pin 15 switches the motor drivers on.
A driver with only ONE pin for the direction gets 11 (left) or 16 (right). Then 12 and 17 stay free."""
from machine import PWM, Pin
from time import sleep

SIDE = "left"
COUNTS = 1500                          # as in program 1, tested by hand
if SIDE not in ("left", "right") or not COUNTS > 0:      # look at the numbers BEFORE anything is switched on
    raise ValueError("SIDE is left or right, COUNTS is larger than 0")
a, b, c, d = (10, 11, 12, 6) if SIDE == "left" else (13, 16, 17, 7)
driver = Pin(15, Pin.OUT, value=0)     # 0: the motor drivers sleep
power = PWM(Pin(a), freq=20000, duty_u16=0)
forwards, backwards = Pin(b, Pin.OUT, value=1), Pin(c, Pin.OUT, value=0)
count = 0


def tick(pin):
    global count
    count += 1


Pin(d, Pin.IN, Pin.PULL_UP).irq(tick, Pin.IRQ_RISING)
try:
    driver.on()
    for percent in range(0, 51, 10):   # 0, 10 ... 50
        power.duty_u16(percent * 655)
        sleep(0.5)
        before = count
        sleep(1.0)
        turns = (count - before) * 60 / COUNTS
        print(SIDE, percent, "%  ", round(turns), "rpm")
        if percent >= 30 and turns == 0:
            print("Wheel stuck, or counter silent: stop")
            break
finally:                               # after an error, too
    for switch in (driver.value, power.duty_u16):
        try:
            switch(0)                  # 0 = off, driver first
        except Exception as error:     # one error does not
            print("While stopping:", error)  # stop the rest
