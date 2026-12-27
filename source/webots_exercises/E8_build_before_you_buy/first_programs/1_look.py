"""Program 1 for a real Bookworm: it only looks.   (MicroPython, Raspberry Pi Pico 2)
After step 4: does the battery voltage agree with the multimeter?
After steps 5 and 6: the motor drivers sleep. Turn each wheel ten times by hand: 251 cm? Then push the robot 1 m: 100 cm on both sides?
After step 7: hold your hand in front of the distance sensor.
Pins: 15 switches the motor drivers on, 2 and 3 are the distance sensor, 6 and 7 the wheel counters, 26 the battery behind 39 kOhm and 10 kOhm."""
from machine import ADC, Pin, time_pulse_us
from time import sleep, sleep_us

COUNTS = 1500                          # how often does ONE counter wire go from 0 to 1 in one turn of the WHEEL?
#                                        Many data sheets count four times as much: both changes of both wires. Then divide by 4
AROUND = 25.13                         # cm around the wheel: 3.1416 x 8.0
driver = Pin(15, Pin.OUT, value=0)     # 0: the motor drivers sleep
trigger, echo = Pin(2, Pin.OUT, value=0), Pin(3, Pin.IN)
battery = ADC(26)
count = [0, 0]


def left(pin):
    count[0] += 1


def right(pin):
    count[1] += 1


Pin(6, Pin.IN, Pin.PULL_UP).irq(left, Pin.IRQ_RISING)
Pin(7, Pin.IN, Pin.PULL_UP).irq(right, Pin.IRQ_RISING)
while True:
    stuck = echo.value()               # must be 0 at first
    trigger.on()                       # a short click of 10 us
    sleep_us(10)
    trigger.off()
    t = time_pulse_us(echo, 1, 25000)  # echo length in us
    if stuck or t == -2:
        far = "no answer"              # wrong pin or bad plug
    elif t == -1:
        far = "no echo"                # nothing near, or lost
    else:
        far = str(round(t * 0.0171)) + " cm"
    volts = battery.read_u16() / 65535 * 3.3 * 4.9
    ways = [round(c / COUNTS * AROUND, 1) for c in count]
    print(far, "", round(volts, 1), "V  wheels", ways, "cm")
    sleep(0.5)
