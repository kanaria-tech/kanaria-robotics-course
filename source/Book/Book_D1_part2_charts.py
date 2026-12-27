import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts

B = ROOT + '/Book/fig/D1_2/'


def g(n, size, **k):
    d = json.load(open(B + n + '.json'))
    d['size'] = size
    d.update(k)
    charts.draw(d, B + n + '.pdf')


g('s10_chart1', (4.1, 1.8))
g('s19_chart1', (4.1, 1.8))
g('s23_chart1', (2.9, 1.9), title='Within reach from above, in percent')
