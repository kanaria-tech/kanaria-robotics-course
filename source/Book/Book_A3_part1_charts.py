import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts

F = ROOT + '/Book/fig/A3_1/'


def mk(n, out, **k):
    d = json.load(open(F + n + '_chart1.json'))
    nm = k.pop('names', None)
    d.update(k)
    if nm:
        for q, a in zip(d['series'], nm):
            q['name'] = a
    charts.draw(d, F + out + '.pdf')


S = (2.72, 2.2)
mk('s12', 's12_book', size=S, legend='below', title='Tilt of a rocking robot (degrees)')
mk('s13', 's13_book', size=S, legend='below', title='Tilt while the robot is pushed (degrees)', names=['Accelerometer', 'Mixture', 'True tilt'], xlim=[0, 20])
mk('s23', 's23_book', size=(3.0, 2.0), legend='below', title='Error of the distance (cm)', names=['Stereo, lenses 12 cm apart', 'Laser scanner'])
