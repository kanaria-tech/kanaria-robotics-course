"""charts.py: read a PowerPoint chart and draw it as a vector PDF in the style of the book.
Own drawing:   import Book_redraw_charts as charts; d = json.load(open('fig/A2_1/s12_chart1.json')); d['size'] = (4.6, 2.6); charts.draw(d, 'fig/A2_1/s12_chart1.pdf')
Useful keys: size (inches, text block is 5.35 wide), legend ('best', 'upper left', 'below', None), labels (True/False values on bars), xlim, ylim, title, xt, yt, ylog, colors.
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import re, matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from lxml import etree

for s in ('Regular', 'Medium', 'Bold', 'Italic'):
    import glob

    for g in glob.glob(f'/usr/share/fonts/**/FiraSans-{s}.ttf', recursive=True):
        fm.fontManager.addfont(g)
INK, GREY, LIGHT = '#17212B', '#5F6E7B', '#D9DFE4'
THEME = dict(
    tx1='#17212B',
    dk1='#17212B',
    bg1='#FFFFFF',
    lt1='#FFFFFF',
    tx2='#22303C',
    dk2='#22303C',
    bg2='#F1F4F6',
    lt2='#F1F4F6',
    accent1='#0B8A8F',
    accent2='#5B51B8',
    accent3='#E4572E',
    accent4='#F2A93B',
    accent5='#5F6E7B',
    accent6='#2E9E5B',
)
plt.rcParams.update(
    {
        'font.family': 'Fira Sans',
        'font.size': 8,
        'axes.edgecolor': GREY,
        'axes.linewidth': 0.6,
        'xtick.color': GREY,
        'ytick.color': GREY,
        'axes.labelcolor': INK,
        'text.color': INK,
        'xtick.major.width': 0.6,
        'ytick.major.width': 0.6,
        'pdf.fonttype': 42,
        'mathtext.fontset': 'stixsans',
        'axes.unicode_minus': True,
    }
)
N = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main', 'c': 'http://schemas.openxmlformats.org/drawingml/2006/chart'}


def _col(e):
    if e is None:
        return None
    h = e.find('.//a:srgbClr', N)
    if h is not None:
        return '#' + h.get('val')
    h = e.find('.//a:schemeClr', N)
    return THEME.get(h.get('val')) if h is not None else None


def _txt(e):
    return ''.join(t.text or '' for t in e.iter('{%s}t' % N['a'])) if e is not None else ''


def _vals(e, num=True):
    if e is None:
        return []
    pts = {int(q.get('idx')): q.find('c:v', N).text for q in e.iter('{%s}pt' % N['c']) if q.find('c:v', N) is not None}
    cnt = e.find('.//c:ptCount', N)
    n = int(cnt.get('val')) if cnt is not None else len(pts)
    o = [pts.get(i) for i in range(n)]
    return [None if v in (None, '') else float(v) for v in o] if num else [v or '' for v in o]


def read(chart):
    r = chart._chartSpace
    d = dict(
        title='',
        xt='',
        yt='',
        cats=[],
        series=[],
        ylog=False,
        xlog=False,
        xlim=[None, None],
        ylim=[None, None],
        labels=False,
        legend=r.find('.//c:legend', N) is not None,
    )
    pa = r.find('.//c:plotArea', N)
    t = r.find('c:chart/c:title', N)
    d['title'] = _txt(t)
    types = [e for e in pa if etree.QName(e).localname.endswith('Chart')]
    d['kind'] = '+'.join(etree.QName(e).localname[:-5] for e in types)
    bd = pa.find('.//c:barDir', N)
    gr = pa.find('.//c:barChart/c:grouping', N)
    d['horizontal'] = bd is not None and bd.get('val') == 'bar'
    d['stacked'] = gr is not None and 'tacked' in gr.get('val')
    for e in types:
        lab = e.find('.//c:dLbls/c:showVal', N)
        kind = etree.QName(e).localname[:-5]
        if lab is not None and lab.get('val') == '1':
            d['labels'] = True
        for s in e.findall('c:ser', N):
            nm = s.find('c:tx', N)
            name = ' '.join(_vals(nm, False)) if nm is not None else ''
            sp = s.find('c:spPr', N)
            ln = sp.find('a:ln', N) if sp is not None else None
            col = _col(ln) if kind in ('scatter', 'line') else _col(sp)
            dash = ln.find('a:prstDash', N) if ln is not None else None
            w = ln.get('w') if ln is not None else None
            mk = s.find('c:marker/c:symbol', N)
            pt = {int(q.find('c:idx', N).get('val')): _col(q.find('c:spPr', N)) for q in s.findall('c:dPt', N)}
            q = dict(
                name=name,
                kind=kind,
                color=col,
                dash=dash.get('val') if dash is not None else 'solid',
                lw=int(w) / 12700 if w else 2,
                marker=mk is not None and mk.get('val') != 'none',
                pt=pt,
                noline=ln is not None and ln.find('a:noFill', N) is not None,
            )
            if kind == 'scatter':
                q['x'] = _vals(s.find('c:xVal', N))
                q['y'] = _vals(s.find('c:yVal', N))
            else:
                q['y'] = _vals(s.find('c:val', N))
                c = _vals(s.find('c:cat', N), False)
                if c and not d['cats']:
                    d['cats'] = c
            d['series'].append(q)
    ax = [e for e in pa if etree.QName(e).localname in ('catAx', 'valAx', 'dateAx')]
    for j, e in enumerate(ax[:2]):
        k = 'x' if j == 0 else 'y'
        d[k + 't'] = _txt(e.find('c:title', N))
        sc = e.find('c:scaling', N)
        mi, ma, lo = sc.find('c:min', N), sc.find('c:max', N), sc.find('c:logBase', N)
        d[k + 'lim'] = [float(mi.get('val')) if mi is not None else None, float(ma.get('val')) if ma is not None else None]
        d[k + 'log'] = lo is not None
        if j == 0:
            d['reverse'] = sc.find('c:orientation', N) is not None and sc.find('c:orientation', N).get('val') == 'maxMin'
        if k == 'y':
            d['yhide'] = e.find('c:delete', N) is not None and e.find('c:delete', N).get('val') == '1'
    return d


def fmt(v):
    if v is None:
        return ''
    if abs(v) >= 1000:
        return f'{v:,.0f}'
    return f'{v:.3g}'.replace('-', '\u2212')


def draw(d, path):
    sz = d.get('size') or (4.7, min(3.1, max(1.7, 4.7 * d.get('h', 0.5) / max(d.get('w', 1), 0.05))))
    S = d['series']
    pal = d.get('colors') or ['#0B8A8F', '#5B51B8', '#E4572E', '#F2A93B', '#5F6E7B', '#2E9E5B', '#17212B']
    fig, ax = plt.subplots(figsize=sz)
    dash = {'dash': (4, 2), 'sysDash': (3, 1.5), 'sysDot': (1, 1.5), 'lgDash': (7, 3), 'dot': (1, 2), 'dashDot': (4, 2, 1, 2)}
    bars = [q for q in S if q['kind'] == 'bar']
    n = len(d['cats']) or (max(len(q['y']) for q in S) if S else 0)
    if 'doughnut' in d['kind'] or 'pie' in d['kind']:
        q = S[0]
        ax.pie(
            q['y'],
            labels=d['cats'],
            colors=[q['pt'].get(i) or pal[i % 7] for i in range(len(q['y']))],
            wedgeprops=dict(width=0.42, edgecolor='w'),
            autopct=lambda v: f'{v:.0f}%',
            pctdistance=0.79,
            textprops=dict(fontsize=7.5),
        )
        ax.axis('equal')
        fig.savefig(path, bbox_inches='tight', pad_inches=0.03)
        plt.close(fig)
        return
    H = d.get('horizontal') and bars
    w = 0.72 / (1 if d['stacked'] else max(1, len(bars)))
    base = [0] * n
    b = 0
    for j, q in enumerate(S):
        col = q['color'] or pal[j % 7]
        if q['kind'] == 'bar':
            y = [v or 0 for v in q['y']]
            cs = [q['pt'].get(i, q['pt'].get(str(i))) or col for i in range(len(y))]
            pos = [i + (0 if d['stacked'] else (b - (len(bars) - 1) / 2) * w) for i in range(len(y))]
            r = (ax.barh if H else ax.bar)(
                pos,
                y,
                w * 0.94 if len(bars) > 1 and not d['stacked'] else w,
                **({'left': base} if H else {'bottom': base}) if d['stacked'] else {},
                color=cs,
                label=q['name'],
                zorder=3,
            )
            if d['labels']:
                ax.bar_label(
                    r,
                    [fmt(v) for v in q['y']],
                    label_type='center' if d['stacked'] else 'edge',
                    padding=0 if d['stacked'] else 2,
                    fontsize=7,
                    color='w' if d['stacked'] else INK,
                )
            if d['stacked']:
                base = [a + c for a, c in zip(base, y)]
            b += 1
        else:
            x = q['x'] if q['kind'] == 'scatter' else list(range(len(q['y'])))
            ax.plot(
                x,
                [float('nan') if v is None else v for v in q['y']],
                color=col,
                lw=0 if q['noline'] else min(1.6, max(0.7, q['lw'] * 0.6)),
                dashes=dash.get(q['dash'], (None, None)) if q['dash'] != 'solid' else (None, None),
                marker='o' if q['marker'] else None,
                ms=3,
                label=q['name'],
                zorder=4,
            )
    if n and any(q['kind'] != 'scatter' for q in S):
        c = [re.sub(r'\s+', ' ', q) for q in d['cats']] or [str(i + 1) for i in range(n)]
        if H:
            ax.set_yticks(range(n), c, color=INK)
        else:
            st = max(1, n // 14)
            ax.set_xticks(range(0, n, st), c[::st], color=INK)
    if H and d.get('reverse'):
        ax.invert_yaxis()
    vs, hs = ('x', 'y') if H else ('y', 'x')
    if d['ylog']:
        getattr(ax, f'set_{vs}scale')('log')
    if d['xlog'] and not bars:
        ax.set_xscale('log')
    lo, hi = d['ylim']
    if lo is not None or hi is not None:
        getattr(ax, f'set_{vs}lim')(lo, hi)
    if not bars and S and S[0]['kind'] == 'scatter':
        ax.set_xlim(*d['xlim'])
    elif d['labels'] and not d['stacked'] and hi is None:
        ax.margins(**{vs: 0.12})
    ax.grid(axis=vs, color=LIGHT, lw=0.5, zorder=0)
    ax.set_axisbelow(True)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    if bars and d.get('labels') and not d['stacked']:
        getattr(ax, f'{vs}axis').set_visible(False)
        ax.spines['bottom' if H else 'left'].set_visible(False)
    (ax.set_ylabel if H else ax.set_xlabel)(d['xt'], fontsize=7.5)
    (ax.set_xlabel if H else ax.set_ylabel)(d['yt'], fontsize=7.5)
    if d['title']:
        ax.set_title(d['title'], fontsize=8.5, fontweight='medium', loc='left', pad=6)
    nm = [q for q in S if q['name']]
    lg = d.get('legend')
    if lg and (len(nm) > 1):
        if lg in (True, 'below'):
            fig.legend(
                *ax.get_legend_handles_labels(),
                loc='upper center',
                bbox_to_anchor=(0.53, 0.02),
                ncol=min(4, len(nm)) if max(len(q['name']) for q in nm) < 26 else 2,
                frameon=False,
                fontsize=7.5,
                handlelength=1.6,
                columnspacing=1.4,
            )
        else:
            ax.legend(loc=lg, frameon=False, fontsize=7.5, handlelength=1.6)
    fig.tight_layout(pad=0.4)
    fig.savefig(path, bbox_inches='tight', pad_inches=0.03)
    plt.close(fig)
