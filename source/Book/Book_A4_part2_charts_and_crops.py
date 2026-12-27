import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

sys.path.insert(0, (ROOT + '/Book'))
import Book_redraw_charts as charts, matplotlib.pyplot as plt
from PIL import Image, ImageDraw

F = ROOT + '/Book/fig/A4_2/'


def h(n, out='_h', names=None, **k):
    d = json.load(open(F + n + '.json'))
    d.update(k)
    if names:
        for q, m in zip(d['series'], names):
            q['name'] = m
    charts.draw(d, F + n + out + '.pdf')


h('s07_chart1', size=(4.3, 2.45))
h('s09_chart1', size=(2.72, 1.95))
h('s15_chart1', size=(2.9, 2.15), title='Force of the muscle (N)', xt='Shortening (%)')
# windows
C = [('Paper cup', 2.95, 5), ('Egg', 0.886, 25), ('Wooden block', 9.448, 300), ('Glass bottle', 8.436, 60), ('Steel block', 59.05, 2000)]
fig, ax = plt.subplots(figsize=(4.6, 1.9))
for i, (n, a, b) in enumerate(C):
    ax.barh(i, b - a, left=a, height=0.52, color='#2E9E5B', zorder=3)
    ax.barh(i, a - 0.3, left=0.3, height=0.52, color='#D9DFE4', zorder=2)
    ax.barh(i, 9000 - b, left=b, height=0.52, color='#F3B5A3', zorder=2)
    ax.text(a * 0.93, i + 0.02, f'{a:.0f}' if a >= 50 or n == 'Paper cup' else f'{a:.1f}', ha='right', va='center', fontsize=7, zorder=5)
    ax.text(b * 1.07, i + 0.02, f'{b:,}', ha='left', va='center', fontsize=7, zorder=5)
ax.set_xscale('log')
ax.set_xlim(0.3, 9000)
ax.set_yticks(range(5))
ax.set_yticklabels([c[0] for c in C], fontsize=8, color='#17212B')
ax.invert_yaxis()
ax.set_xticks([1, 10, 100, 1000])
ax.set_xticklabels(['1', '10', '100', '1,000'])
ax.minorticks_off()
ax.set_xlabel('Force of each finger in newtons, logarithmic scale')
ax.tick_params(length=0)
ax.grid(axis='x', color='w', lw=0.7, zorder=4)
for s in ax.spines.values():
    s.set_visible(False)
from matplotlib.patches import Patch

fig.legend(
    [Patch(color=c) for c in ('#D9DFE4', '#2E9E5B', '#F3B5A3')],
    ['falls', 'holds', 'breaks'],
    loc='lower center',
    ncol=3,
    frameon=False,
    fontsize=7.5,
    bbox_to_anchor=(0.55, -0.24),
)
fig.savefig(F + 'windows.pdf', bbox_inches='tight', pad_inches=0.03)


def fr(n, k):
    g = Image.open(F + n + '.gif')
    g.seek(k)
    return g.convert('RGB').copy()


c = lambda im, x0, y0, x1, y1: im.crop((int(x0 * im.size[0]), int(y0 * im.size[1]), int(x1 * im.size[0]), int(y1 * im.size[1])))
c(fr('s08_a', 0), 0, 0.36, 0.635, 1).save(F + 'sea.png')
c(fr('s15_a', 0), 0, 0.155, 0.485, 1).save(F + 'muscle.png')
c(fr('s31_a', 0), 0, 0.14, 0.495, 1).save(F + 'fourbar.png')
c(fr('s32_a', 35), 0, 0, 0.675, 1).save(F + 'leg.png')
c(fr('s22_a', 0), 0, 0, 0.495, 1).save(F + 'suction.png')
im = Image.open(F + 's20_a.png').convert('RGB')
d = ImageDraw.Draw(im)
w, hh = im.size
d.rectangle((int(0.398 * w), int(0.80 * hh), int(0.96 * w), int(0.96 * hh)), fill=im.getpixel((int(0.2 * w), int(0.85 * hh))))
im = c(im, 0.075, 0.06, 0.68, 0.96)
im.save(F + 'block.png')
ims = [c(fr('s16_a', k), 0.04, 0.145, 0.60, 0.93) for k in (52, 72, 0)]
W, H = ims[0].size
s = Image.new('RGB', (3 * W + 40, H), 'white')
for j, i in enumerate(ims):
    s.paste(i, (j * (W + 20), 0))
s.save(F + 'soft.png')
for n in ('sea', 'muscle', 'fourbar', 'leg', 'suction', 'block', 'soft'):
    print(n, Image.open(F + n + '.png').size)
