"""Writes the seven sheets to fill in.   .venv/bin/python E8/E8_make_sheets.py

-> webots_exercises/E8_build_before_you_buy/sheets/*.html
Each sheet is one file that opens in every browser. It can be filled in, saved as a copy and printed. It needs no network,
and it sends nothing anywhere. The grey examples belong to Bookworm, the robot of the lecture (calculated and simulated, not built)."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'webots_exercises/E8_build_before_you_buy/sheets'
C = json.loads((ROOT / 'lib/course.json').read_text(encoding='utf-8'))
e = lambda t: html.escape(str(t), quote=True)

STYLE = '''
:root { --ink:#17212b; --grey:#5b6875; --line:#c9d1d8; --teal:#0b8a8f; --soft:#f1f4f6; }
* { box-sizing:border-box; }
body { font:16px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif; color:var(--ink); background:#fff; max-width:1000px; margin:0 auto; padding:24px; }
h1 { font-size:30px; margin:0 0 4px; } h2 { font-size:20px; margin:26px 0 8px; color:var(--teal); } p { margin:6px 0 10px; }
.bar { display:flex; gap:10px; flex-wrap:wrap; margin:14px 0 18px; } button { font:inherit; padding:8px 16px; border:1px solid var(--teal); border-radius:8px; background:#fff; color:var(--teal); cursor:pointer; }
button:hover, button:focus-visible { background:var(--teal); color:#fff; }
table { border-collapse:collapse; width:100%; margin:6px 0 12px; } th, td { border:1px solid var(--line); padding:7px 9px; text-align:left; vertical-align:top; } th { background:var(--soft); }
input[type=text], input[type=number], textarea { font:inherit; width:100%; border:0; border-bottom:1px dotted var(--grey); background:#fbfcfd; padding:4px; color:var(--ink); }
textarea { min-height:54px; resize:vertical; } input[type=checkbox] { width:20px; height:20px; accent-color:var(--teal); }
.ex { color:var(--grey); font-size:15px; } .hide .ex, .hide .exh { display:none; } .care { border-left:5px solid #b9770e; background:#fdf6ea; padding:8px 12px; margin:10px 0; }
.sum { font-weight:700; } footer { margin-top:30px; color:var(--grey); font-size:13px; border-top:1px solid var(--line); padding-top:8px; }
@media print { .bar { display:none; } body { padding:0; max-width:none; font-size:12.5px; } h1 { font-size:22px; } input, textarea { background:#fff; } tr, .care { break-inside:avoid; } h2 { break-after:avoid; margin:14px 0 5px; } footer { margin-top:10px; font-size:10px; padding-top:4px; } th, td { padding:5px 7px; } textarea { min-height:44px; } @page { size:A4; margin:12mm; } }
'''
SCRIPT = '''
function keep(){document.querySelectorAll('input,textarea').forEach(f=>{if(f.type==='checkbox'){f.checked?f.setAttribute('checked',''):f.removeAttribute('checked')}else if(f.tagName==='TEXTAREA'){f.textContent=f.value}else{f.setAttribute('value',f.value)}})}
function save(){keep();const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['<!DOCTYPE html>\\n'+document.documentElement.outerHTML],{type:'text/html'}));a.download=document.body.dataset.file+'_filled_in.html';document.body.appendChild(a);a.click();a.remove()}
function example(){document.body.classList.toggle('hide')}
function more(id){const b=document.querySelector('#'+id+' tbody');const r=b.rows[b.rows.length-1].cloneNode(true);r.querySelectorAll('input,textarea').forEach(f=>{if(f.type==='checkbox')f.checked=false;else f.value=''});r.querySelectorAll('.ex').forEach(x=>x.textContent='');b.appendChild(r);count()}
function count(){if(window.sums)sums()}
document.addEventListener('input',count);document.addEventListener('DOMContentLoaded',count);
'''
FIELD = '<input type="text" aria-label="{0}" value="">'
AREA = '<textarea aria-label="{0}"></textarea>'
TICK = '<input type="checkbox" aria-label="{0}">'


def table(heads, rows, name='', widths=None):
    example = [h.startswith('Bookworm') for h in heads]             # these columns and lines disappear with the example
    cols = ''.join(f'<col{" class=exh" if x else ""} style="width:{w}%">' for w, x in zip(widths, example)) if widths else ''
    th = ''.join(f'<th{" class=exh" if h.startswith("Bookworm") else ""}>{e(h)}</th>' for h in heads)
    return (f'<table{f" id={name}" if name else ""}><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead><tbody>'
            + ''.join(f'<tr{" class=exh" if all("class=\"ex\"" in c for c in r) else ""}>' + ''.join(f'<td{" class=exh" if x else ""}>{c}</td>' for c, x in zip(r, example)) + '</tr>' for r in rows) + '</tbody></table>')


ex = lambda t: f'<span class="ex">{e(t)}</span>'


def page(file, title, why, body, script=''):
    text = f'''<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title><style>{STYLE}</style><script>{SCRIPT}{script}</script></head>
<body data-file="{file}">
<h1>{e(title)}</h1>
<p>{why}</p>
<div class="bar"><button onclick="save()">Save a copy</button><button onclick="print()">Print</button><button onclick="example()">Show or hide the example</button></div>
<table><tbody><tr><th style="width:14%">Robot</th><td>{FIELD.format('Name of the robot')}</td><th style="width:14%">Group</th><td>{FIELD.format('Group')}</td><th style="width:10%">Date</th><td>{FIELD.format('Date')}</td></tr></tbody></table>
{body}
<footer>{e(C['course'])}, lecture E8. The grey examples belong to Bookworm, the robot of the lecture. They are calculated or simulated: nobody has built it.<br>
{e(C['author'])}, {e(C['school'])}. You may change and reuse this sheet freely. It works without a network and sends nothing.</footer>
</body>
</html>
'''
    (OUT / (file + '.html')).write_text(text, encoding='utf-8')
    print(file)


# ------------------------------------------------------------------------------------------------------------------ 1
page('1_wish_and_test', '1  Wish and test', 'Turn your wish into one sentence that somebody else can test. Fill it in before you buy anything.',
     '<h2>From the wish to one sentence</h2>' + table(['Question', 'Your robot', 'Bookworm'], [
         ['The wish, in the words of the person who has it', AREA.format('The wish'), ex('“I want a robot that brings me things.”')],
         ['What does the robot carry, move or say?', FIELD.format('What'), ex('Two books, 1 kg together')],
         ['Where? From where to where, on which floor?', FIELD.format('Where'), ex('From the lending desk to the reading table, 6 m, one ramp of 5°')],
         ['How well? Time, distance, number of good runs', FIELD.format('How well'), ex('At most 30 s, within 10 cm of the line, 9 of 10 runs')],
         ['Who tests it, and with what?', FIELD.format('Who tests'), ex('Another group, with a stopwatch and a ruler')],
         ['<b>The sentence</b>', AREA.format('The sentence'), ex('Bookworm carries two books (1 kg) from the lending desk to the reading table, 6 m with one ramp, in at most 30 s, and stops within 10 cm of the line, in 9 of 10 runs.')]], widths=[27, 40, 33])
     + '<h2>What it does not do</h2>' + table(['It does not ...', 'Bookworm'], [[FIELD.format('Not 1'), ex('drive on stairs or outside')], [FIELD.format('Not 2'), ex('open doors')], [FIELD.format('Not 3'), ex('drive when nobody is in the room')]], widths=[60, 40])
     + '<h2>Three versions. Each one works alone</h2>' + table(['Version', 'What it can do', 'How we test it', 'Ready in week', 'Bookworm'], [
         ['1, the smallest useful robot', AREA.format('Version 1'), AREA.format('Test 1'), FIELD.format('Week 1'), ex('Carries the books 2 m on the flat floor and stops, 12 s, 9 of 10 runs, week 8')],
         ['2, the whole sentence', AREA.format('Version 2'), AREA.format('Test 2'), FIELD.format('Week 2'), ex('6 m with the ramp, 30 s, week 11')],
         ['3, if there is time', AREA.format('Version 3'), AREA.format('Test 3'), FIELD.format('Week 3'), ex('Comes back alone, waits for a person in its way')]], widths=[16, 27, 24, 10, 23]))

# ------------------------------------------------------------------------------------------------------------------ 2
PARTS = [('Motor, metal gears, 12 V, 126 rpm, with wheel counter', 2, 18, 100), ('Wheels 80 mm, pair, with hubs for the shaft of the motor', 1, 8, 80), ('Battery pack 11.1 V, 2.6 Ah, protection board, with charger', 1, 35, 160),
         ('Microcontroller board with radio', 1, 8, 20), ('Light sensor strip for the tape', 1, 8, 10), ('Motor driver for one motor, 1.3 A for a long time, 3.5 A for a moment, signals of 3.3 V', 2, 8, 5), ('Ultrasonic sensor', 1, 5, 10), ('Voltage converter 5 V', 1, 4, 10),
         ('Two plates, printed or cut, with holders', 1, 10, 330), ('Ball caster', 1, 3, 30), ('Fuse with holder, main switch, plugs', 1, 7, 60), ('Cables, screws, spacers, tape', 1, 7, 150)]
assert sum(n * p for _, n, p, _ in PARTS) == 147, 'the list of the lecture costs 147 euros'
page('2_parts_list', '2  Parts list', 'One line for each part, also for cables, screws, plugs and the charger. The sums are calculated for you. Put the date next to every price.',
     '<p><b>Money that we have:</b> <input type="number" id="money" style="width:120px" aria-label="Money" value=""> &nbsp; <b>Largest mass in kg:</b> <input type="number" id="most" style="width:120px" aria-label="Largest mass" value=""></p>'
     + table(['Part, with the exact number', 'Pieces', 'Price each', 'Mass each (g)', 'Shop, second shop', 'Weeks', 'Here', 'Bookworm (example prices)'],
             [[FIELD.format('Part'), '<input type="number" class="n" aria-label="Pieces" value="">', '<input type="number" class="p" aria-label="Price" step="any" value="">', '<input type="number" class="m" aria-label="Mass" value="">', FIELD.format('Shop'), FIELD.format('Weeks'), TICK.format('Here'), ex(f'{n} x {t}, {p} euros, {m} g')] for t, n, p, m in PARTS],
             'parts', [25, 7, 8, 8, 16, 6, 5, 25])
     + '<button onclick="more(\'parts\')" class="bar">One more line</button><p class="sum" id="total"></p>'
     '<h2>Seven checks before you order</h2>' + table(['Done', 'Check'], [[TICK.format(t), t] for t in (
         'The voltage of the battery fits the motors, the driver and the converter.', 'The plugs and the signal voltage fit (3.3 V or 5 V).', 'The shaft of the motor fits the wheel. The screws fit the holes.',
         'The driver allows the current of ONE motor when its wheel is held, for a long time, with a full battery. The battery allows the current of BOTH.',
         'A person who has learned it has chosen the fuse and the wires. This person needs three numbers: held current of one motor, of both motors, and the limit of the battery.', 'Charger, fuse, switch, cables and screws are on the list.', 'The slowest part is ordered first, and a second shop has it too.')], widths=[8, 92]),
     '''function sums(){let p=0,m=0;document.querySelectorAll('#parts tbody tr').forEach(r=>{const g=c=>parseFloat(r.querySelector(c).value)||0;p+=g('.n')*g('.p');m+=g('.n')*g('.m')});
const money=parseFloat(document.getElementById('money').value),most=parseFloat(document.getElementById('most').value);
document.getElementById('total').textContent='Together: '+p.toFixed(2)+(money?' of '+money+' ('+Math.round(100*p/money)+'%)':'')+'.  Mass: '+(m/1000).toFixed(2)+' kg'+(most?' of '+most+' kg ('+Math.round(100*m/1000/most)+'%)':'')+'.'}''')

# ------------------------------------------------------------------------------------------------------------------ 3
page('3_order_of_building', '3  Order of building', 'One step after the other. The next step begins when the test of this step was good. So a fault can only be in the last part that you added.',
     '<div class="care"><b>Up to 24 V only.</b> A finished battery pack with a protection board, its own finished charger, a fuse near the battery. Never open or repair a battery. No work on the mains. <b>The battery is out of the robot before anybody changes a wire.</b> '
     'A person who has learned it checks the wiring before the battery goes in. If you are under 18: solder, cut, use the hot glue gun or the hot printer, and connect or charge the battery only together with an adult.</div>'
     + table(['Step', 'What you add', 'Test: go on when ...', 'Your result', 'Date, name', 'Good'], [
         [str(k + 1), e(a), e(t), AREA.format(f'Result {k + 1}'), FIELD.format(f'Date {k + 1}'), TICK.format(f'Good {k + 1}')] for k, (a, t) in enumerate((
             ('Lower plate, two motors, wheels, ball caster', 'It rolls straight when you push it. No wheel wobbles or rubs.'),
             ('Fuse, main switch, cables. No battery yet', 'The five checks at the top of sheet 4. Each cable goes from the right place to the right place.'),
             ('Battery and voltage converter, nothing behind it', 'The converter gives 5.0 V (4.75 to 5.25 V). Nothing gets warm in 5 minutes.'),
             ('Computer', 'It starts and prints its version. Program 1 shows the voltage of the battery: as on the meter.'),
             ('Motor driver, and one motor WITH its wheel counter. Wheels in the air', 'Program 1 (nothing moves): turn the wheel ten times by hand, it says about 251 cm (wheel of 80 mm). Then program 2: slowly up to half power, then stop. The main switch stops it, too.'),
             ('Second motor with its driver and wheel counter', 'The same two tests for the other side. Then motor driver off, push the robot 1 m: program 1 says 100 cm on both sides.'),
             ('Distance sensor and tape sensor', 'A box at 50 cm: 100 readings, median within 2 cm. Wiggle the cable: nothing changes.'),
             ('Upper plate. First without books, then with them', 'Program 3: first 2 seconds, then 2 m. One person walks beside the robot and can reach the switch. Three good runs without books, then 9 of 10 with books: this is version 1.')))], widths=[5, 23, 30, 22, 13, 7]))

# ------------------------------------------------------------------------------------------------------------------ 4
page('4_first_start', '4  First start', 'Measure, and compare with the value that you expected. Write the expected value down before you measure. Stop when a value is very different.',
     '<div class="care"><b>One person has a hand at the main switch</b> and does nothing else. A program can fail, also the part of it that stops the motors. <b>Keep your hands away from wheels that have power</b>, and never hold one. To stop them, use the switch. Battery out before anybody changes a wire. <b>Switch off at once</b> when something smells, smokes, hisses, gets hot or swells. A swollen, wet, dropped or hot battery is not used and not charged any more. If it smokes, burns or hisses: everybody out, close the door, call 112 and say “lithium battery”.</div>'
     '<h2>Before the battery goes in</h2>' + table(['Good', 'Check'], [[TICK.format(t), t] for t in (
         'Somebody who did not wire it follows every cable with a finger on the drawing.', 'No tool, screw or piece of wire lies on the robot.', 'Every plug holds when somebody pulls the cable gently.',
         'Fuse in, main switch ON, battery and USB cable out: the meter does not show a connection between plus and minus (not close to 0 ohms).', 'Main switch OFF again. The battery plug fits only the right way round.', 'The robot stands on a block. Its wheels turn in the air.', 'Everybody knows who switches off, and when.')], widths=[8, 92])
     + '<p><b>Checked by</b> (a person who has learned it): ' + FIELD.format('Checked by') + ' <b>Date:</b> ' + FIELD.format('Date of the check') + '</p>'
     '<h2>With the battery, in this order</h2>' + table(['Measurement', 'Expected (write first)', 'Measured', 'Good', 'Bookworm, calculated'], [
         [e(a), FIELD.format('Expected ' + a), FIELD.format('Measured ' + a), TICK.format('Good ' + a), ex(b)] for a, b in (
             ('Battery alone, voltage', '9.6 V empty, 12.6 V full'), ('Converter, voltage without the computer', '5.0 V, not outside of 4.75 to 5.25 V'), ('Power meter in the battery wire, only the computer works: volts and amperes', '11.1 V, 0.05 A (0.5 W)'),
             ('One motor at half power, in the air: turns', '55 rpm'), ('The same moment: how much more does the power meter show?', '25 mA more. (In the motor it is twice as much, 50 mA, because the power is on for half of the time.)'), ('The other motor: the same two values', 'the same, within 15%'),
             ('Later, while it drives: lowest battery voltage (program 3 prints it at the end)', 'at most 0.6 V below the voltage at rest'), ('Later, on the ramp: volts and amperes on the power meter', '11.0 V, 0.3 A'), ('Temperature after 5 minutes: motors, driver, plugs', 'all of them can be touched'))], widths=[30, 18, 15, 7, 30]))

# ------------------------------------------------------------------------------------------------------------------ 5
page('5_fault_diary', '5  Fault diary', 'One line for each fault, also for the small ones. First what you see, then what you measure, then what you change. Change one thing at a time.',
     table(['Date', 'What do we see? Since when?', 'What did we measure? Expected?', 'What was it?', 'What did we change? (one thing)', 'Good again? How many runs?'],
           [[ex('Bookworm, simulated'), ex('It turns left and stops in front of the shelf after 2.8 m. Since we changed the wheels.'), ex('Pushed 1 m: left counts 102.1 cm, right 100.0 cm. Expected: both equal.'), ex('Left wheel 2% smaller'), ex('Correction 0.98 for the left wheel in the program'), ex('Yes: 1 cm beside the line (one run in the simulator)')]]
           + [[FIELD.format('Date')] + [AREA.format(t) for t in ('See', 'Measured', 'Cause', 'Change', 'Good')] for _ in range(6)], 'diary', [11, 21, 22, 15, 17, 14])
     + '<button onclick="more(\'diary\')" class="bar">One more line</button><h2>What to measure first</h2>' + table(['Order', 'Measurement', 'Minutes', 'Finds'], [
         ['1', 'Battery: voltage at rest, and the lowest voltage while it drives (program 3 looks in each round and prints it at the end)', '2', 'empty battery, bad plug, thin cable'], ['2', 'Wheels in the air, half power: turns and current of both sides', '5', 'tight gears, wrong direction, one motor weaker'],
         ['3', 'Push it 1 m along a ruler: what do both wheels count?', '5', 'loose wheel, bad counter, different wheels'], ['4', 'A box at 50 cm, 100 readings, wiggle the cable', '5', 'bad plug, wrong pin, sensor sees the floor']], widths=[8, 47, 10, 35]))

# ------------------------------------------------------------------------------------------------------------------ 6
page('6_test_runs', '6  Test runs', 'Write the limits first, then drive. Every run counts from the word “start”, also the bad ones. The sheet calculates what your runs show.',
     '<p><b>The sentence that we test:</b> ' + FIELD.format('Sentence') + '</p>'
     '<p class="ex">Good, for Bookworm: from the word “start” until it has stood still for half a second it takes at most 30 s (version 1: 12 s). Then the middle between its wheels is at most 10 cm before or behind the line, and at most 30 cm to the side.</p>'
     + table(['Run', 'Battery (V)', 'Something different? (light, floor, place)', 'Time (s)', 'Past the line (cm)', 'To the side (cm)', 'Good', 'What happened?'],
             [[str(k)] + [FIELD.format(t) for t in ('Volts', 'Different', 'Time', 'Past', 'Side')] + ['<input type="checkbox" class="good" aria-label="Good">', FIELD.format('What')] for k in range(1, 21)], 'runs', [5, 9, 22, 9, 10, 10, 6, 29])
     + '<p><b>Runs that we counted:</b> <input type="number" id="n" min="0" max="20" style="width:90px" aria-label="Number of runs" value=""></p><p class="sum" id="shows"></p>'
     '<p class="ex">Calculated with the method of Clopper and Pearson (1934), one-sided, 95%. It is only true for the conditions of your runs (same robot, same program, same floor), and only if nothing changes between the runs. The sheet counts the first lines of the table: 10 runs are lines 1 to 10.</p>',
     '''function atleast(n,k){if(!n||!k)return 0;const lg=[0];for(let i=1;i<=n;i++)lg[i]=lg[i-1]+Math.log(i);const P=p=>{let s=0;for(let i=k;i<=n;i++)s+=Math.exp(lg[n]-lg[i]-lg[n-i]+i*Math.log(p)+(i<n?(n-i)*Math.log(1-p):0));return s};
let a=1e-9,b=1-1e-9;for(let i=0;i<60;i++){const m=(a+b)/2;if(P(m)<0.05)a=m;else b=m}return a}
function sums(){const f=document.getElementById('n'),n=f.valueAsNumber,say=t=>{document.getElementById('shows').textContent=t};
if(f.value===''&&!f.validity.badInput)return say('');
if(!Number.isInteger(n)||n<0||n>20)return say('Please write a whole number from 0 to 20.');
if(n===0)return say('No run yet. This shows nothing.');
const k=[...document.querySelectorAll('#runs .good')].slice(0,n).filter(c=>c.checked).length;
say(k+' of '+n+' runs were good. This shows: the robot succeeds in at least '+Math.floor(100*atleast(n,k))+'% of such runs (confidence 95%).')}''')

# ------------------------------------------------------------------------------------------------------------------ 7
page('7_day_of_the_demonstration', '7  Day of the demonstration', 'Fill it in two weeks before, when you freeze the version. After that, nothing new goes into the robot.',
     table(['Question', 'Your answer', 'Bookworm'], [
         ['Which version do we show? (name, date, calibration file)', FIELD.format('Version'), ex('v2.3 of the program, calibration of robot 1, frozen 2 weeks before')],
         ['Which runs show that it works?', FIELD.format('Runs'), ex('Test sheet 6: 19 of 20')], ['Who switches off?', FIELD.format('Switch'), ex('The person who walks beside the robot')],
         ['Where do the visitors stand?', FIELD.format('Visitors'), ex('Behind the tape, 1 m beside the way')]], widths=[33, 34, 33])
     + '<h2>The day before</h2>' + table(['Done', 'Packed or checked'], [[TICK.format(t), t] for t in (
         'Battery charged under supervision, second battery charged, charger packed', 'Second memory card or second computer board with the same version', 'Spare parts: one motor, one wheel, fuses, plugs, screws, tape for the floor',
         'Tools: meter, screwdrivers, side cutter, ruler, stopwatch, extension lead', 'Recording of a good run, on a computer that needs no network', 'Three runs at the place of the demonstration, with its floor and its light')], widths=[8, 92])
     + '<h2>The day</h2>' + table(['Time', 'What', 'Who', 'Bookworm'], [[FIELD.format('Time'), FIELD.format('What'), FIELD.format('Who'), ex(t)] for t in (
         '90 minutes before: unpack, look, pull at each plug, measure the battery', '60 minutes before: three runs, write them down', '30 minutes before: the last run. After this nobody touches the robot', 'The first words: the sentence, and that 9 of 10 is the goal',
         'The run: one speaks, one starts, one walks beside it and can switch it off', 'Afterwards: battery out, notes into the diary')], widths=[14, 34, 14, 38])
     + '<h2>If something goes wrong</h2>' + table(['Plan', 'When', 'What we show', 'Bookworm'], [
         ['A', 'Everything works', FIELD.format('Plan A'), ex('6 m with the ramp')], ['B', 'One part of the task fails', FIELD.format('Plan B'), ex('Version 1: 2 m on the flat floor')],
         ['C', 'The robot does not start', FIELD.format('Plan C'), ex('One look at the battery and the plugs (2 minutes), then the recording, with its date')], ['D', 'Nothing works', FIELD.format('Plan D'), ex('The robot in the simulator, the open robot to touch, and the fault diary')]], widths=[8, 24, 34, 34]))
