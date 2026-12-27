import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts, json, matplotlib.pyplot as plt

F = ROOT + '/Book/fig/A3_1/'
q = json.load(open(F + 's36_chart1.json'))['series'][0]
fig, ax = plt.subplots(figsize=(4.7, 1.75))
ax.plot(q['x'], q['y'], color='#D9481F', lw=1.6, zorder=4)
for x, y, t, ha in (
    (0.42, 7.0, 'contact', 'center'),
    (1.45, 6.6, 'search', 'center'),
    (2.5, 3.6, 'found', 'left'),
    (3.75, 2.9, 'sliding in', 'center'),
    (4.95, 12.4, 'bottom', 'right'),
):
    ax.text(x, y, t, fontsize=8, fontweight='medium', ha=ha, color='#17212B')
ax.set_xlim(0, 5.6)
ax.set_ylim(0, 14)
ax.set_yticks([0, 4, 8, 12])
ax.grid(axis='y', color='#D9DFE4', lw=0.5, zorder=0)
ax.set_axisbelow(True)
for s in ('top', 'right'):
    ax.spines[s].set_visible(False)
ax.set_xlabel('Time (s)', fontsize=7.5)
ax.set_title('Force downwards (N), sketch', fontsize=8.5, fontweight='medium', loc='left', pad=6)
fig.tight_layout(pad=0.4)
fig.savefig(F + 's36_book.pdf', bbox_inches='tight', pad_inches=0.03)
