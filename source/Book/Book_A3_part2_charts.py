import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts, matplotlib.pyplot as plt

F = ROOT + '/Book/fig/A3_2/'
fig, ax = plt.subplots(1, 4, figsize=(5.55, 1.55), sharey=True)
for k, (t, s) in enumerate(
    (('Noise', 'averaging helps'), ('Offset', 'averaging does not help'), ('Drift', 'calibrate again and again'), ('Outliers', 'use the median'))
):
    d = json.load(open(F + f's08_chart{k+1}.json'))
    a = ax[k]
    for q in d['series']:
        a.plot(q['x'], q['y'], color=q['color'], lw=1.1 if q['name'] == 'true' else 0.8)
    print(k, min(d['series'][0]['y']), max(d['series'][0]['y']), d['ylim'])
    a.set_ylim(35, 66)
    a.set_xlim(0, 1.2)
    a.grid(axis='y', color='#D9DFE4', lw=0.5)
    a.set_axisbelow(True)
    a.set_title(t, fontsize=8.5, fontweight='medium', loc='left', pad=12)
    a.text(0, 1.035, s, transform=a.transAxes, fontsize=6.6, color='#5F6E7B')
    a.set_xticks([])
    a.set_yticks([40, 50, 60])
    a.tick_params(labelsize=7, length=0)
    for z in ('top', 'right', 'bottom'):
        a.spines[z].set_visible(False)
fig.tight_layout(pad=0.3, w_pad=1)
fig.savefig(F + 'errors.pdf', bbox_inches='tight', pad_inches=0.02)
for n, t in (('s09_chart1', 'Still at 20 cm (distance in cm)'), ('s10_chart1', 'Moving (distance in cm)')):
    d = json.load(open(F + n + '.json'))
    d['size'] = (2.72, 2.0)
    d['title'] = t
    charts.draw(d, F + n + '_h.pdf')
