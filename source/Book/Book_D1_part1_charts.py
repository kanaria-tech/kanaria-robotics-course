import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts

B = ROOT + '/Book/fig/D1_1/'


def g(n, size, **k):
    d = json.load(open(B + n + '.json'))
    d['size'] = size
    d.update(k)
    charts.draw(d, B + n + '.pdf')
    return d


g('s09_chart1', (4.3, 1.9))
g('s19_chart1', (4.1, 1.75))
g('s29_chart1', (4.1, 1.6), xt='turn of the model in degrees, 0 = truth')
g('s34_chart1', (4.3, 1.8))
g('s22_chart1', (4.0, 1.7))
g('s27_chart1', (4.0, 1.4))
