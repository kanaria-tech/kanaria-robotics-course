import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts

F = ROOT + '/Book/fig/A4_1/'


def h(n, **k):
    d = json.load(open(F + n + '.json'))
    d.update(k)
    charts.draw(d, F + n + '_h.pdf')


h('s08_chart1', size=(2.72, 1.75), title='Torque (Nm) at 24 volts')
h('s08_chart2', size=(2.72, 1.75))
h('s40_chart1', size=(2.72, 1.75))
h('s40_chart2', size=(2.72, 1.75))
h('s09_chart1', size=(4.3, 2.5))
h('s24_chart1', size=(4.3, 2.5))
