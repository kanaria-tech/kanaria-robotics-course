import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts

F = ROOT + '/Book/fig/A2_2/'


def mk(n, out, **k):
    d = json.load(open(F + n + '_chart1.json'))
    if n in ('s09',):
        pass
    d.update(k)
    charts.draw(d, F + out + '.pdf')


S = (2.72, 2.25)
mk('s15', 's15_book', size=S, legend='below', title='Speed (m/s), 1 m in 2.5 s')
mk('s18', 's18_book', size=S, legend='below', title='Joint angle (rad), four points')
mk('s23', 's23_book', size=S, legend='below', title='Angle (degrees), Kp = 20', ylim=[-95, 60])
mk('s24', 's24_book', size=S, legend='below', title='Angle (degrees), Kp = 20, Kd = 3', ylim=[-95, 60])
mk('s25', 's25_book', size=S, legend='below', title='Angle (degrees), Ki = 120', ylim=[-95, 60])
mk('s29', 's29_book', size=S, legend='below', title='Angle (degrees), three loop times', ylim=[-95, 60])
mk('s36', 's36_book', size=(4.4, 1.9), legend='below')

d = json.load(open(F + 's25_chart1.json'))
d['series'][1]['name'] = 'Stops at the motor limit'  # S25
d.update(size=S, legend='below', title='Angle (degrees), Ki = 120', ylim=[-95, 60])
charts.draw(d, F + 's25_book.pdf')
