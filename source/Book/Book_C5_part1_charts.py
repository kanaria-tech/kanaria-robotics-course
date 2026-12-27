import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts

F = ROOT + '/Book/fig/C5_1/'
for n, t, o, s in (
    ('s16_chart1', 'Work, Dijkstra = 100', 's16_l', (2.7, 1.75)),
    ('s16_chart2', 'Way too long, in percent', 's16_r', (2.7, 1.75)),
    ('s26_chart1', 'Length of the way (m)', 's26_small', (2.7, 1.52)),
):
    d = json.load(open(F + n + '.json'))
    d['size'] = s
    d['title'] = t
    charts.draw(d, F + o + '.pdf')
