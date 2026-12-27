// E8.3 "How do I put it together safely?"
module.exports = async (H, L) => {
  const { D, X, A, G, md, W, opener } = H;
  let s;
  D.section('How do I put it together safely?', 'E8.3');
  s = opener('E8.3', 'How do I put it together safely?', ['Who may do what. The electric part on one page. Eight steps, and after each step a test. Then the first start, with the wheels in the air.'], 'About 42 minutes', `E8.3 (42 min)
Groups with learners under 18 read this topic together with an adult.
All rules here are for small robots up to 24 V, with a finished battery pack and its own charger. They do not replace the rules of your school, workshop or country.`);
  await D.fit(s, A + 'E8_topic3_opener.png', 7.3, 1.0, 5.4, 5.6, 'Bookworm taken apart in the air: books, upper plate, posts, battery, computer, driver, lower plate, motors, wheels, sensors');

  s = D.slide(
    'Text left',
    'While the parts travel: the simulator',
    [
      'The parts need two or three weeks. In this time the program can already drive.',
      '**Learn here:** start softly, stop in front of the table, follow the tape, see what a weak battery does.',
      '**Only simplified:** friction, errors of the sensors, a few bad plugs. **Not at all:** wrong wiring, electrical noise, heat, wear.',
      'Use the **same names** in both programs, for example //drive(speed, turn)//. Then the part that decides can stay the same.',
    ],
    `PROGRAMMING WITHOUT A ROBOT (3 min)
C2.1 explains what is inside a simulator, C2.3 how far to trust it. The simulator knows only what we told it.
What ours does when the battery is weak: below 4.5 V the computer starts again. It has no program that stops earlier. On the real robot program 3 does this, at 9.9 V.
The trick with the names: the program that decides calls drive(speed, turn) and distance(). In the simulator these two functions move the simulated robot. On the real robot they are new: they count the wheels, set the motors and read the real sensors. The part that decides stays the same.
A program that fails in the simulator will probably fail on the floor, too. A program that works in the simulator may work on the floor. Both can be wrong when the model is wrong.
Group 2 of the story did this in weeks 2 to 5.`,
  );
  await H.fig(s, A + 'E8_topic3_simulator.jpg', 'Bookworm in the simulator on the ramp', {
    cap: 'Our simulated library, the world of the exercise',
    key: 'When the parts arrive, the program is ready and **one** new thing comes at a time.',
  });

  s = D.slide('Title only', 'Alone, with an adult, or not at all', null, `WHO DOES WHAT (4 min)
This slide is for everybody, and it is most important for learners under 18.
The middle column means: an adult who knows the tool stands beside you, not in the next room.
The right column is outside of this course for everybody, also for adults. A finished pack with a protection board and its own charger costs little more than single cells, and the most dangerous work is already done.
24 V is the limit of this course. A robot of 24 V with a large battery can still make a fire, so the rules for the fuse and the battery stay.
Your school may have stricter rules. Then these are the ones that count.`);
  await L.three(
    s,
    [
      ['Alone', ['Programs and the simulator', 'Drawings, lists, cardboard model', 'Screws and plugs while the battery is **out** of the robot', 'Test runs with a checked robot'], md.MdPerson, X.S],
      ['Under 18: with an adult', ['Soldering, hot glue, knife, saw, drill', '3D printer', 'Connecting and charging the battery', 'The first start'], md.MdSupervisorAccount, X.P],
      ['Not in this course', ['Anything with the voltage of the wall socket', 'Opening a battery pack, or building one from cells', 'Soldering on a battery', 'More than 24 V'], md.MdDoNotDisturbOn, X.A],
    ],
    1.35,
    4.05,
    18,
  );
  L.key(s, 'One qualified person looks at the **electric part** before the battery goes in for the first time. The same holds after each change of the wiring.', 5.6, 0.95);

  s = D.slide('Title only', 'Hot, sharp, charged: four short rules', null, `FOUR RULES (3 min)
Calm and short. Read one card, then ask who has used this tool.
Soldering: the fume of some solder can start asthma. So use solder without rosin (colophony), open the window, keep the head out of the fume, and wash your hands afterwards.
3D printer: very small particles come out while it prints. A guide for schools advises a room with fresh air, and nobody beside a running printer. PLA at low temperature was usually lowest.
Battery: A5.3 has the full rules for charging. The most important ones: only while you are awake and in the room, never below 0 °C, and a cold or a hot pack first gets to room temperature. A pack that fell down hard is not used and not charged any more, also when it looks good. After the project store it cool and about half full.
If a pack smokes, burns or hisses, or gets hotter quickly: everybody out, close the door, stay out, call the emergency number and say "lithium battery". In Türkiye and in the European Union it is 112. Do not try to save the robot.
These rules do not replace the instructions of the maker.`);
  L.four(
    s,
    [
      ['1', 'Soldering iron', 'Hotter than 300 °C. Always back into its stand. Glasses, open window, solder without rosin.', X.A],
      ['2', 'Knife, saw, drill', 'Fix the part, never hold it in the hand. Cut away from yourself. Glasses.', X.G],
      ['3', '3D printer', 'The nozzle is about 200 °C hot. Fresh air in the room, and do not sit beside a running printer.', X.T],
      ['4', 'Battery pack', 'Only its own charger, on a surface that cannot burn, and somebody is in the room. Damaged or swollen: never use it again.', X.P],
    ],
    1.4,
    1.95,
    2.1,
    16.5,
  );
  L.key(s, '**Battery out** of the robot, before anybody changes a wire. A switch that is off is not enough.', 5.75, 0.7);
  H.src(s, 'Soldering fume: ' + H.cites('hse_indg249') + '. Printers: ' + H.cites('ul_3dprint2020') + '. Batteries: ' + H.cites('govuk_ebike') + ', and A5.3');

  s = D.slide('Title only', 'The electric part on one page', null, `THE WIRING PAGE (4 min)
Follow the red line from the battery with a finger: fuse, switch, then it divides. One branch goes to the two motor drivers, one to the converter that makes 5 V. The computer gets its power from the converter.
Then the black line: the minus side of all parts comes together. Without this common side the signals have no meaning.
Then the thin lines: violet for commands, teal for measured values, orange for the motors. The colours are the colours of the course.
The red line under the picture is important: this is a plan to understand the parts, not a finished drawing. It leaves out the supply of the sensors (3.3 V or 5 V), the two resistors in the echo wire (1 and 2 kΩ, on the side of the board), the two for the battery voltage (39 and 10 kΩ), and the single pins of the drivers. On your own page these wires must be there, too.
THE DRIVERS: our example (chip DRV8876, one for each motor) has four pins for signals. EN: the power (PWM). PH: the direction. SLEEP: 0 means off. The SLEEP pins of both drivers go to pin 15 of the board, so the motors are off until a program switches them on. PMODE: it goes to minus BEFORE the battery goes in, otherwise EN and PH mean something else. Other drivers have other names (STBY, IN1, IN2) and some need 3.3 V for their own logic. Read the sheet.
The fuse sits close to the battery, because it protects the wire behind it. Its size depends on the wire and on the currents. Choose it with a person who knows this. We give no table here.
EXERCISE: draw this page for your own robot by hand. If you cannot draw a wire, you do not understand it yet.
E8.G5 explains why the wires of motor and sensor stay apart.`);
  await L.wide(s, A + 'E8_topic3_wiring.png', 'Wiring page. Battery, fuse, switch, then two motor drivers and the converter. The converter supplies the computer with 5 V. The computer sends commands to the drivers and gets values from wheel counters, distance sensor and tape sensor. All minus sides come together', 1.2, 11.2);
  D.deeper(s, 'E8.G5', 'Noise and earth');

  s = D.slide('Title only', 'Eight steps, in this order', null, `THE ORDER OF BUILDING (3 min)
In each picture the new parts have their colours, and the parts from before are pale.
The order has a reason: each step can be tested alone, and if a test fails, the fault is in the last step.
The fuse and the switch come before the battery. The converter is tested before the computer is connected to it. One motor comes before two, and each motor comes with its wheel counter: program 2 cannot say how fast a wheel is without it.
The load comes last. First drive without books, then with one, then with two.
QUESTION: "Which step would you like to jump over?" Most people: the test of the converter. A wrong setting there destroys the computer.
Sheet 3 has these steps with room for your own values.`);
  await L.wide(s, A + 'E8_topic3_steps.png', 'Eight pictures: 1 plate, motors, wheels; 2 fuse and switch; 3 battery and converter; 4 computer; 5 driver, first motor and its counter; 6 second motor, its driver and its counter; 7 two sensors; 8 upper plate and books', 1.25, 11.6);

  s = D.slide('Title only', 'After each step a test', null, `NO STEP WITHOUT A TEST (4 min)
The values of the last column come from our calculation and from the simulator. Your robot will have others. Write them on sheet 3 and sheet 4: these are the values of the healthy robot, and in E8.4 we need them.
5.0 V: a converter for a computer may be a little off. The board in our example accepts 1.8 to 5.5 V at its input, others are stricter. Look into the sheet of your board.
E4.2 counts why this pays: twelve parts that are switched on together can fail in 66 pairs. One after the other there are at most 11 new plugs to look at.
The three programs come after the next slides. Each one needs only the parts that are on the robot at this step.
Step 5: first the counter without power. Program 1 runs, the driver is off, and you turn the wheel ten times by hand: 10 × 25.1 cm = 251 cm. If it says about 63 cm, the number from your data sheet is four times too large for this program: divide it by 4 (see program 1).
The current: program 2 cannot measure it. A power meter in the battery wire shows about 25 mA more for each motor at half power in the air. In the motor itself it is 50 mA, because the power is on for half of the time.
The push test: motor driver off. Program 1 counts both wheels.
All tests of motors: wheels in the air.`);
  L.table(
    s,
    [
      ['After step', 'The test', 'Good when (Bookworm, calculated)'],
      ['1  Wheels', 'Turn them by hand', 'both turn freely, both feel equal'],
      ['2, 3  Power', 'The five checks of the next slide. Then the converter alone', '5.0 V'],
      ['4  Computer', 'Program 1 reads the battery voltage', 'the same as on the multimeter'],
      ['5  One motor and its counter', 'Program 1: turn the wheel ten times by hand. Then program 2, wheel in the air', '251 cm, then 55 rpm at half power'],
      ['6  Both motors', 'The same for the other side. Then push it 1 m', 'equal turns. Program 1 says 100 cm twice'],
      ['7  Sensors', 'Program 1, with a box at 50 cm', 'about 50 cm, few useless answers'],
      ['8  Load', 'Program 3: without books, then with them', 'it stops, and nothing touches a wheel'],
    ],
    [2.2, 5.4, 4.53],
    { fs: 17, rowH: 0.6 },
  );

  s = D.slide(
    'Text left',
    'Before the battery goes in',
    [
      '**1.** Look: is each wire where the wiring page says? A second person reads the page aloud.',
      '**2.** Pull gently at each plug.',
      '**3.** Battery **and** USB cable out, fuse in, switch **on**. Measure the resistance between plus and minus **of the robot**. Close to 0 Ω: a short circuit. Do not go on.',
      '**4.** Switch **off** again.',
      '**5.** Is the battery plug the right way round?',
    ],
    `FIVE CHECKS (4 min)
E4.2 has such checks for the courier robot. They take ten minutes.
Why is the switch ON in check 3? With the switch off, or without the fuse, the meter sees only the first centimetres of the wire. A short circuit behind the switch stays hidden, and the meter says "all right".
The multimeter: turn it to Ω. Hold the two tips together first, it must show almost 0. Then hold them at the plug of the robot, plus and minus. The value climbs for a moment, because small stores (capacitors) in the robot are filled by the meter. That is normal.
What value is good? It depends on the parts. 1.8 kΩ in the picture is an example. Close to zero is bad for every robot.
Never measure the resistance of a battery, and never measure Ω while the battery is connected.
The qualified person signs sheet 4. Then the battery goes in.`,
  );
  await H.fig(s, A + 'E8_topic3_check.png', 'A multimeter in the position for ohms. Its two tips touch the open battery plug of the robot, minus and plus. The display shows 1.8 kΩ', {
    key: 'Ten minutes of looking are cheaper than a new motor driver, and safer.',
  });

  s = D.slide(
    'Text left',
    'The first start: wheels in the air',
    [
      'Put the robot on a block. **No wheel touches the table.**',
      'One person has a hand on the main switch and does nothing else. The other one starts the program.',
      '**Switch off** at once when something smells, gets hot, or turns the wrong way.',
      'Then program 2: one motor, slowly up to half power. Then the other motor.',
    ],
    `THE FIRST START (4 min)
The animation is from the simulator: half power, both wheels 55 rpm.
Why in the air? In the first minute the program may do anything. A robot that drives off the table is broken, and it may hurt a foot.
Hair, sleeves and cables stay away from the wheels.
A program is never the only protection: it can hang, a driver can break, a wire can come off. The switch works in all these cases, when a hand can reach it.
After five minutes: switch off. Then touch motors, driver and plugs carefully, first with the back of the hand near them. Warm is normal, too hot to touch is not.
If a wheel turns the wrong way: battery out, then change the two wires of this motor, or the sign in the program. Not both.
Write the values on sheet 4. Learners under 18: with an adult.`,
  );
  await H.fig(s, G + 'E8_topic3_wheels_up.gif', 'The robot stands on a block, its wheels turn in the air', {
    cap: 'Simulated: half power, both wheels turn with 55 rpm',
    key: 'A program is **never the only protection**. The person at the switch does not look at a screen.',
  });

  const code = async (title, body, src, notes, keyline, h = 4.2, fs = 14) => {
    const q = D.slide('Title only', title, null, notes);
    D.txt(q, body, { x: 0.6, y: 1.3, w: 4.1, h: 4.2, fontSize: 18, paraSpaceAfter: 9 });
    D.code(q, src, 4.95, 1.35, 7.78, h, fs);
    L.key(q, keyline, Math.max(5.65, 1.45 + h), h > 4.2 ? 0.7 : 0.85);
    return q;
  };
  s = await code(
    'The first program only looks',
    ['It reads the battery, the wheel counters and the distance sensor, twice a second.', 'The motor drivers are **off**, so nothing moves.', 'Turn a wheel ten times by hand. Does it say 251 cm?', '**no echo** usually means: nothing is near. **no answer** means: look at the plug and the pin.'],
    `while True:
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
    sleep(0.5)`,
    `PROGRAM 1 (3 min)
The language is MicroPython, a small Python for microcontrollers. The complete file is in the exercise folder: first_programs/1_look.py.
t is the time in millionths of a second until the echo comes back. Sound needs 29 µs for 1 cm, and it goes there and back: 343 m/s gives 0.0171 cm for each µs.
The echo wire goes to 1 when the sensor begins to listen, and back to 0 when the echo comes. time_pulse_us measures how long it is 1, and it has two special answers.
−2: the wire did not go to 1 in time. The sensor does not begin to answer: a wrong pin or a bad plug.
−1: the wire went to 1 but did not come back to 0 in time (here 25 ms, about 4 m). Usually nothing is near. But a turned wall or a curtain also sends no echo (A3.1), and a wire that is ALWAYS 1 also gives −1. For this fault the program looks at the wire before it asks (stuck): it must be 0 then.
At step 4 only the battery voltage makes sense. The wheel counters come at steps 5 and 6 and the distance sensor at step 7. Use the program again each time.
COUNTS stands at the top of the file: how often does ONE counter wire go from 0 to 1 in one turn of the WHEEL? Many data sheets count four times as much, both changes of both wires. So test it by hand.
4.9: two resistors of 39 kΩ and 10 kΩ make the battery voltage small enough for the input: 12.6 V / 4.9 = 2.6 V.
We tested the three programs on a computer with a stand-in for the board (E8_test_first_programs.py). Nobody has tried them on a real board for this course. Compare each pin with your own wiring page.`,
    'Begin with a program that only **reads**. Many wiring faults show up here, while nothing moves.',
  );
  H.src(s, 'MicroPython, shortened. Complete program: exercise folder, first_programs. Tested without a real board.');

  s = await code(
    'The second program turns one wheel',
    ['The power grows slowly, up to half. Then the wheel stops again.', 'It prints the turns per minute. No counts at 30%? Then it stops.', '**finally** is the important word: this part also runs after an error, or when you press Ctrl-C.', 'The **driver** goes off first, then the power. If one line fails, the other one is still tried.'],
    `try:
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
            print("While stopping:", error)  # stop the rest`,
    `PROGRAM 2 (3 min)
Wheels in the air! The complete file is first_programs/2_one_wheel.py. The lines above this part prepare the pins and count the signals of the wheel counter.
duty_u16 takes a number from 0 to 65535. 655 is one per cent. COUNTS is the number of counts for one turn of the wheel, from the data sheet.
Program 1 must count this wheel before you start. Without a counter the program sees 0 rpm and stops at 30%.
QUESTION: "What happens without finally, when the third line inside has a spelling mistake?" The program ends, and the motor keeps its last power.
Why the loop in finally? Two separate switches: the driver (pin 15) and the power (PWM). If the first line has an error, the second one would never be reached. With try and except each one gets its own chance. We tested this with a stand-in: each of the two outputs failed once, also while it stopped, and the other one still went off.
finally is no guarantee. It does not run when the computer hangs, and it cannot help when a driver is broken or a wire comes off. For this there is the main switch, and later a watchdog: a small clock that switches off when the program is silent for too long (C1.1).`,
    'A program is **never the only protection**: it can hang. Wheels in the air, and a hand at the main switch.',
    4.5,
  );
  H.src(s, 'MicroPython, shortened. Complete program: exercise folder, first_programs. Tested without a real board.');

  s = await code(
    'The third program drives',
    ['**Soft start:** in each round a little more speed. After one second it asks for 0.35 m/s.', '**It stops by itself** for four reasons.', 'It does **not** stop when no echo comes back. A turned wall sends none. So walk beside it, with a hand at the switch.'],
    `def reason_to_stop():
    if ticks_diff(ticks_ms(), begin) > 1000 * SECONDS:
        return "time is over"
    if distance() is None:
        return "the distance sensor does not answer"
    if lowest < 3.3 * CELLS:            # volts
        return "battery low"
    if distance() <= STOP:
        return "something is in front of me"

        why = reason_to_stop()
        if why:
            set_wheels(0.0)             # driver on, power 0:
            sleep_ms(300)               # the motors brake
            break
        speed = min(SPEED, speed + SPEED / START * 0.020)
        set_wheels(speed)               # soft start`,
    `PROGRAM 3 (4 min)
The slide shows two parts. The complete file is first_programs/3_drive.py: the lower part stands in a loop with 50 rounds in a second, and the loop stands in try and finally, as in program 2.
STOP is 47 cm: the table shall be 40 cm in front of the sensor. The data sheet of this sensor wants more than 60 ms between two questions. So the program looks at the clock, and in practice it asks in every fourth round, every 80 ms. It believes the middle one of three answers, so it reacts late. In our stand-in this cost 5 cm (4.8). The rest is for braking. Measure your own number.
The most important line for safety: if two of the last three answers are missing, or if the wire is already 1 before the question, the program stops. A silent sensor does not mean that the way is free.
What the program cannot see: a turned wall or a curtain sends no echo back (−1), and the program drives on, as if nothing were near (A3.1). This is the reason for the person beside the robot.
Battery low: 3.3 V for each cell, so 9.9 V for our pack with three cells. The protection board switches off later. We stop earlier, so that the pack lives longer. At the end the program prints the lowest voltage that it has seen. It looks once in 20 ms, and a shorter dip can be missed.
The normal stop: power 0 for 0.3 s while the driver is still on. This brakes the motors. After an error the driver goes off first, and the robot rolls a little further.
The end of the loop makes appointments: the next round begins 20 ms after this one began, not 20 ms after it ended. If one round was too long, the program does not hurry afterwards, and it prints how often this happened. E8.G4 shows what goes wrong without this.
The numbers at the top belong to our list: three cells, 126 rpm at 12 V, wheels of 80 mm. For other parts change CELLS, TURNS and WHEEL. The program looks at them before it switches anything on.
First test: wheels in the air. Then SECONDS = 2.0 on the floor, this is about 50 cm. Then 8.0. In a free corridor, and one person walks beside the robot with a hand at the switch.
This is a program for the first metres. It does not count its wheels and it sees no tape: both come at step 5 of the next slide.`,
    'The reasons to stop are in the program from the **first** day. And they never replace the person at the switch.',
  );
  D.deeper(s, 'E8.G4', 'Timing of the program');

  s = D.slide('Title only', 'One new thing at a time', null, `SMALL STEPS (2 min)
The right column is a gate: the group goes on only when it is true.
Step 5 is the largest one for the program: it now counts the wheels and holds their speed (B1.2, D4.4) and it reads the tape (A3.2). In the exercise the file tools.py shows one way to do it.
If something fails after step 5, the fault is most likely in step 5, because step 4 worked. This is the whole reason for small steps.
Store the program after each step with a number: v0.1, v0.2. Then you can always go back to a version that worked. E4.6 explains versions.
QUESTION: "At which step is your group?"`);
  L.table(
    s,
    [
      ['Step', 'New is only', 'We go on when'],
      ['1', 'both wheels in the air, equal speed', 'both count the same within 2%'],
      ['2', '50 cm on the floor', 'three times, and somebody could stop it'],
      ['3', '2 m without books, stops in front of a box', 'three good runs'],
      ['4', 'one book, then two', '9 good runs of 10: this is **version 1**'],
      ['5', 'counting the wheels, and the tape', 'it comes back when you put it down crooked'],
      ['6', 'the ramp', 'the lowest voltage is far above the limit'],
    ],
    [1.2, 5.6, 5.33],
    { fs: 18, rowH: 0.62 },
  );
  L.key(s, 'Store the program after each step, with a number. If step 5 fails, you can go back to step 4 in a minute.', 5.9, 0.72);
};
