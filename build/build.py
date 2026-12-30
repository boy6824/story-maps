"""Build a chart page: python3 build.py mcu, multiverse, starwars, clone_wars, bad_batch, rebels, nintendo, zelda or disney
Needs numpy and scipy. The layout comes from sol_<name>.json (made by solve.py)."""
import base64, html, importlib, json, math, os, random, re, sys
from datetime import datetime
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
name = sys.argv[1]; m = importlib.import_module(name); P = m.PAGE
WID, HEI = P.get('width', 6912), P.get('height', 2304); WIDE = P.get('key') == 'wide'
BG, INK, SUB = '#11161E', '#F3F5F7', '#B4BECA'
W, H, CAPH, LP, PASS = 182, 273, 98, P.get('step', 16), P.get('gap', 33)      # poster size, caption height, line spacing
ARCMAP = hasattr(m, 'EPISODES')      # one show's own chart: cards are story arcs, with episodes instead of ratings
PLAIN = P.get('plain')               # games or film series: a name, a year and the scores under each picture
if PLAIN: (W, H), CAPH = P.get('card', (W, H)), 130
if ARCMAP: W = 420                   # arcs are wide pictures, other films and series keep their posters
dims = lambda n: (W, H) if not ARCMAP else (182, 273) if m.TITLES[n]['show'] == 'ext' else (420, 236)
LBS, LBW, LBY = (30, 13.2, 37) if ARCMAP else (24, 10.8, 30) if PLAIN else (19, 8.6, 24)      # line label size, width per letter, height above the line
TOP, BOT, KEYC, KEYTOP = (352, P.get('bottom', HEI-330), 0, 0) if WIDE else (352, 2262, 5, 1480)
esc = html.escape
T = m.TITLES; COL = [c for _, c in m.COLUMNS]; HEAD = [h for h, _ in m.COLUMNS]
LINES = m.LINES; L = list(LINES); nodes = {l: LINES[l][2] for l in L}; MAIN = set(m.MAIN); lead = P['lead']
col = {n: i for i, c in enumerate(COL) for n in c}
lid = {l: f'l{i+1}' for i, l in enumerate(L)}
TIERS = getattr(m, 'TIERS', None); TY = {n: y for _, t, y in TIERS or () for n in t}
X0, X1 = (150, 58) if TIERS else (58, 58); SPACE = [max([P.get('wide', {}).get(n, 0) for k in (i-1, i) for n in COL[k]]) if i else 0 for i in range(len(COL))]      # extra room before and after some titles
pitch = (WID - X0 - X1 - W - sum(SPACE)) / (len(COL) - 1); XL = [round(X0 + i*pitch + sum(SPACE[:i+1])) for i in range(len(COL))]
band = lambda v: ('#137A3A', '#ffffff') if v >= 7.5 else ('#9BE38B', '#0E1A10') if v >= 6.9 else ('#FFD84A', '#1D1600') if v >= 6.2 else ('#C92A2A', '#ffffff')

# Metacritic's own ranges for films and TV: 61 and up is green, 40 to 60 is yellow, 39 and under is red.
mc_band = lambda v: ('#00CE7A', '#06170F') if v >= 61 else ('#FFBD3F', '#1D1600') if v >= 40 else ('#FF6874', '#1E0406')
def mc_color(v):
    if v is None: return None
    if isinstance(v, int): return mc_band(v)
    c = [mc_band(int(x)) for x in re.findall(r': (\d+)', v)]; k = 100/len(c)
    if len(set(c)) == 1: return c[0]
    return 'linear-gradient(90deg,' + ','.join(f'{x[0]} {i*k:.0f}% {(i+1)*k:.0f}%' for i, x in enumerate(c)) + ')', '#111111'

def episodes(n):      # [(2, 5), (2, 6), (4, 1)] -> 'S2 E5-6 · S4 E1'
    out = []
    for s, e in T[n]['eps']:
        if out and out[-1][0] == s: out[-1][1].append(e)
        else: out.append([s, [e]])
    def runs(v):
        r = []
        for e in v:
            if r and r[-1][1] == e-1: r[-1][1] = e
            else: r.append([e, e])
        return ', '.join(f'{a}' if a == b else f'{a}-{b}' for a, b in r)
    return ' · '.join(f'S{s} E{runs(v)}' for s, v in out)
AIRED = {'tcw': (0, 200810, 200910, 201009, 201109, 201209, 201403, 202002), 'bb': (0, 202105, 202301, 202402), 'reb': (0, 201410, 201506, 201609, 201710)}
def arc_released(n):
    t = T[n]
    if t['show'] == 'ext': d = re.search(r'(\w{3}) \d+, (\d{4})|(\d{4})', m.starwars.TITLES[t['main']]['released']); return ((int(d[2])*100 + datetime.strptime(d[1], '%b').month) if d[1] else int(d[3])*100+10, 0)
    s, e = min(t['eps']); return (AIRED[t['show']][s], e)

def released(n):
    if PLAIN: return T[n]['year']
    if ARCMAP: return arc_released(n)
    d = T[n]['released']
    if d == '2025 and 2026': return datetime(2025, 3, 4)
    y = re.match(r'(\d{4}) to', d)
    return datetime(int(y[1]), 10, 1) if y else datetime.strptime(d, '%b %d, %Y')

# ---------- layout ----------
def parse(r):
    it = iter(r.split()); next(it); next(it); cols = []
    for c in COL:
        bl = []
        for _ in range(int(next(it))):
            v = [int(next(it)) for _ in range(int(next(it)))]
            if v[0] == 99:
                ls = [L[q] for q in v[1:]]; nm = [n for n in c if {l for l in L if n in nodes[l]} == set(ls)]
                assert len(nm) == 1, (nm, ls); bl.append(('N', nm[0], ls))
            else: bl.append(('P', L[v[0]], None))
        cols.append(bl)
    return cols
def lay(cols):
    idx = {}
    for i, c in enumerate(cols):
        for j in range(len(c)): idx[i, j] = len(idx)
    ly = [{} for _ in cols]
    for i, c in enumerate(cols):
        for j, (t, n, ls) in enumerate(c):
            if t == 'P': ly[i][n] = (idx[i, j], 0)
            else:
                for q, l in enumerate(ls): ly[i][l] = (idx[i, j], (q - (len(ls)-1)/2)*LP)
    links = [(ly[i][l], ly[i+1][l]) for i in range(len(cols)-1) for l in ly[i] if l in ly[i+1]]
    if P.get('lanes'): straight = 0      # one clean turn looks better than several small steps
    else: straight = 1.2
    n0, k = len(idx), len(links); nv = n0 + 2*k
    c = np.zeros(nv); c[n0:n0+k] = 1; c[n0+k:] = straight; rows, rhs = [], []
    for q, ((a, oa), (b, ob)) in enumerate(links):
        rows += [{a: 1, b: -1, n0+q: -1}, {a: -1, b: 1, n0+q: -1}, {n0+q: 1, n0+k+q: -1}]; rhs += [ob-oa, oa-ob, 160]
    ext = lambda b: (PASS/2, PASS/2) if b[0] == 'P' else (dims(b[1])[1]/2+22, dims(b[1])[1]/2+CAPH+10)
    bnd = [(0, None)]*nv
    for i, cc in enumerate(cols):
        for j, b in enumerate(cc):
            up, dn = ext(b)
            if TIERS and b[0] == 'N': bnd[idx[i, j]] = (TY[b[1]], TY[b[1]])
            elif hasattr(m, 'PASS'): bnd[idx[i, j]] = (m.PASS[b[1], i],)*2
            elif hasattr(m, 'OWN_ROW'): bnd[idx[i, j]] = (m.OWN_ROW[b[1]],)*2
            else: bnd[idx[i, j]] = (TOP+up-8, (KEYTOP if i < KEYC else BOT)-dn+8)
            if j and not hasattr(m, 'PASS'): rows.append({idx[i, j-1]: 1, idx[i, j]: -1}); rhs.append(-(ext(cc[j-1])[1]+up))
    A = lil_matrix((len(rows), nv))
    for r, d in enumerate(rows):
        for a, v in d.items(): A[r, a] = v
    s = linprog(c, A_ub=A.tocsr(), b_ub=rhs, bounds=bnd, method='highs')
    if s.status: return 1e9, None, None
    y = s.x
    return s.fun, {k: y[v] for k, v in idx.items()}, [{l: y[a]+o for l, (a, o) in d.items()} for d in ly]
def own_rows():      # every line stays in its own row, so the layout needs no search
    y, out = getattr(m, 'OWN_ROW', None) or {l: 0 for l in L}, ['0 0']
    for i, c in enumerate(COL):
        bl = [(TY[n], [99] + sorted((L.index(l) for l in L if n in nodes[l]), key=lambda k: y[L[k]])) for n in c]
        bl += [(m.PASS[l, i] if hasattr(m, 'PASS') else y[l], [L.index(l)]) for l in L if not any(n in nodes[l] for n in c) and col[nodes[l][0]] < i < col[nodes[l][-1]]]
        out += [str(len(bl))] + [f'{len(b)} ' + ' '.join(map(str, b)) for _, b in sorted(bl)]
    return ['\n'.join(out)]
RS = own_rows() if hasattr(m, 'OWN_ROW') or hasattr(m, 'PASS') else json.load(open(f'sol_{name}.json')); sols = [parse(r) for r in RS]
cost, best = min((lay(c)[0] + 150*int(RS[i].split()[1]), i) for i, c in enumerate(sols))
assert cost < 1e8, 'no layout fits'
cols = sols[best]; _, by, LY = lay(cols)
pos = {n: by[i, j] for i, c in enumerate(cols) for j, (t, n, _) in enumerate(c) if t == 'N'}
EXTRA = getattr(m, 'EXTRA', {})
for n, (k, y, *_) in EXTRA.items(): col[n], pos[n] = col[k], y
print(name, 'layout', round(cost), 'crossings', RS[best].split()[1])

# ---------- drawing ----------
out = []; add = out.append
def box(x, y, w, h, style, inner='', attrs='aria-hidden="true"'): add(f'<div {attrs} style="left:{round(x)}px;top:{round(y)}px;width:{round(w)}px;height:{round(h)}px;{style}">{inner}</div>')
def txt(x, y, s, size, weight=600, color=INK, attrs='', tag='div'): add(f'<{tag} {attrs} style="left:{round(x)}px;top:{round(y)}px;font-size:{size}px;font-weight:{weight};color:{color}">{esc(s)}</{tag}>')
g = (pitch - W)/2
edge = lambda i: 24 if i == 0 else WID-24 if i == len(COL) else round((XL[i-1] + W + XL[i])/2)
AY = 254; spans = []
for i, h in enumerate(HEAD):
    if spans and spans[-1][0] == h: spans[-1][2] = i
    else: spans.append([h, i, i])
for q, (h, a, b) in enumerate(spans):
    if q % 2 == 0: box(edge(a), AY+58, edge(b+1)-edge(a), HEI-AY-(82 if not WIDE else 374), 'background:#171E28')
for q, (h, a, b) in enumerate(spans):
    box(edge(a), AY, edge(b+1)-edge(a), 58, f'background:{"#2C3847" if q%2==0 else "#232D3A"};font-size:{42 if len(h)<=6 or b>a else 34}px;line-height:58px;font-weight:700;text-align:center', esc(h), '')
# rows. Neighbors with the same name become one tall category.
lanes = []; BANDS = []
if P.get('lanes'):
    for t, _, y in TIERS:
        a, b = y-H/2-40, y+H/2+CAPH+16
        if BANDS and BANDS[-1][0] == t: BANDS[-1][2] = b
        else: BANDS.append([t, a, b])
for q, (t, a, b) in enumerate(BANDS):
    box(24, a, WID-48, b-a, f'background:rgba(255,255,255,{.045 if q%2==0 else .012})')
    lanes.append(f'<span class="lane" style="--y:{round(a)};--h:{round(b-a)}"><b>{esc(t)}</b></span>')
for q, (t, ids, y) in enumerate(TIERS or ()):
    if not t: continue
    if BANDS: continue
    if not ARCMAP: box(24, y-H/2-34, WID-48, H+CAPH+44, 'background:rgba(255,255,255,.028);border-top:2px solid #2E3A48;border-bottom:2px solid #2E3A48')
    if ARCMAP: box(24, y-H/2-46, WID-48, 440, f'background:rgba(255,255,255,{.045 if q%2==0 else .012})')
    if ARCMAP:      # the row's name stays in view while the chart scrolls
        lanes.append(f'<span class="lane" style="--y:{round(y-H/2-46)}"><b>{esc(t)}</b></span>')
        continue
    box(24, y-H/2-34, 74, H+CAPH+44, 'background:#26323F;writing-mode:vertical-rl;transform:rotate(180deg);font-size:38px;line-height:74px!important;font-weight:700;text-align:center', esc(t), '')
if hasattr(m, 'JOIN'):      # a panel that ties two rows together at one title
    jn, jt = m.JOIN; ys = [y for *_, y in TIERS]; k = ys.index(TY[jn]); jy = ys[k-1]-H/2-34; jh = ys[k+1]+H/2+CAPH+10-jy
    box(XL[col[jn]]-24, jy, W+48, jh, 'background:#24303E;border:2px solid #5A6878;border-radius:14px')
    box(XL[col[jn]]-10, jy+44, W+20, 80, 'font-size:34px;line-height:38px!important;font-weight:700;text-align:center', esc(jt).replace(' meet', '<br>meet'), '')
# eras or phases
gc = [(min(col[n] for n in t if n in col), max(col[n] for n in t if n in col)) for *_, t in m.GROUPS]
def gedge(q):
    if q == 0: return 24
    if q == len(gc): return WID-24
    a, b = gc[q-1][1], gc[q][0]
    return round((XL[a] + XL[b] + W)/2)
for q, (nm, note, c, t) in enumerate(m.GROUPS):
    w = gedge(q+1)-gedge(q)-4; full = nm + (' · '+note if note else '')
    fs = 36 if len(full)*17 < w or len(nm)*17 >= w else 36
    label = f'{esc(nm)}' + (f' <span class="note">· {esc(note)}</span>' if note and len(full)*16 < w else '')
    size = min(36, int(w/len(nm)*2.05)) if len(nm)*17 > w else fs
    box(gedge(q), 192, w, 56, f'background:{c};font-size:{size}px', label, f'class="ph" data-l="p{q+1}" tabindex="0" role="button"')
    if (TIERS or ARCMAP) and q: box(gedge(q)-3, 312, 3, HEI-(628 if not ARCMAP else 640), 'background:#5A6878')
# lines
OFF = {}
for i in range(len(COL)-1):
    mv = [(l, LY[i][l], LY[i+1][l]) for l in LY[i] if l in LY[i+1] and abs(LY[i][l]-LY[i+1][l]) > 70]
    for sg in (1, -1):
        grp = sorted([v for v in mv if (v[2]-v[1])*sg > 0], key=lambda v: -v[1]*sg); n = len(grp)
        st = min(15, max(50, XL[i+1]-XL[i]-W-50)/(n-1)) if TIERS and n > 1 else min(12, 40/(n-1)) if n > 1 else 0
        for q, v in enumerate(grp): OFF[i, v[0]] = (q-(n-1)/2)*st if not hasattr(m, 'PASS') else sg*9
MAYBE = col[P['maybe']] if P.get('maybe') else None      # only lines that end at Secret Wars are dashed
def path(l):
    MB = MAYBE if nodes[l][-1] == 'sw' else None
    ns = nodes[l]; a, b = col[ns[0]], col[ns[-1]]; at = {col[n] for n in ns}; pad = {col[n]: (W-dims(n)[0])//2 for n in ns}; heads = []; d = f'M {XL[a]+W-pad[a]} {LY[a][l]:.1f}'; sure = None
    for i in range(a, b):
        y1, y2, x1, x2 = LY[i][l], LY[i+1][l], XL[i]+W, XL[i+1]; stops = i+1 in at; stop = x2-(24 if stops else 0); far = stop+pad.get(i+1, 0)
        if MB is not None and sure is None and i == (MB if MB in at else MB-1): sure, d = ('' if i == a else d), f'M {x1} {y1:.1f}'      # dashed from here
        if i in at and pad[i]: d += f' L {x1} {y1:.1f}'
        if TIERS and abs(y1-y2) > 70:      # long moves between rows: straight up or down with round corners
            v = (x1+stop)/2+OFF.get((i, l), 0); r = min(18, v-x1-1, stop-v); s = 1 if y2 > y1 else -1
            d += f' L {v-r:.1f} {y1:.1f} Q {v:.1f} {y1:.1f} {v:.1f} {y1+s*r:.1f} L {v:.1f} {y2-s*r:.1f} Q {v:.1f} {y2:.1f} {v+r:.1f} {y2:.1f}'
        elif abs(y1-y2) > 1:
            r = min(26+abs(y1-y2)*.05, 34); mid = (x1+x2)/2-(6 if stops else 0)+OFF.get((i, l), 0); p, q = max(x1+1, mid-r), min(stop, mid+r)
            d += f' L {p:.1f} {y1:.1f} C {(p+q)/2+2:.1f} {y1:.1f} {(p+q)/2-2:.1f} {y2:.1f} {q:.1f} {y2:.1f}'
        d += f' L {far:.1f} {y2:.1f}'
        if stops:
            heads.append((x2+pad[i+1]-10, y2))
            if i+1 < b: d += f' M {x2+W-pad[i+1]} {y2:.1f}'
        else: d += f' L {x2+W} {y2:.1f}'
    return *((d, '') if sure is None else (sure, d)), ' '.join(f'M {x-15:.0f} {y-9:.1f} L {x:.0f} {y:.1f} L {x-15:.0f} {y+9:.1f} Z' for x, y in heads)
add(f'<svg class="lines" width="{WID}" height="{HEI}" viewBox="0 0 {WID} {HEI}">')
for l in L:
    d, may, heads = path(l); nm, c, ids = LINES[l]
    core = f'<path d="{d} {may}" stroke="{BG}" stroke-width="3"/>' if l == lead and not ARCMAP else ''
    dash = f'<path d="{may}" stroke="{c}" stroke-width="{10 if l==lead else 7}" stroke-dasharray="16 11"/>' if may else ''
    add(f'<g class="ln" data-l="{lid[l]}" role="img" aria-label="{esc(nm)}: {esc(" to ".join(T[n]["title"] for n in ids))}"><path d="{d}" stroke="{c}" stroke-width="{(14 if ARCMAP else 10) if l==lead else 7}"/>{dash}{core}<path d="{heads}" style="fill:{c}"/><path class="hit" d="{d} {may}"/></g>')
add('</svg>')
# line labels
for l in L:
    a, b = col[nodes[l][0]], col[nodes[l][-1]]; at = {col[n] for n in nodes[l]}; last = -9; nm = m.SHORT.get(l, LINES[l][0])
    for i in range(a+1, b):
        if i in at or i-last < 4: continue
        y = LY[i][l]; run = 1
        while i+run < b and i+run not in at and abs(LY[i+run][l]-y) < 1: run += 1
        ok = len(nm)*LBW <= W+6
        if not ok and run > 1: ok = all(not (min(LY[i][k], LY[i+1][k])-8 < y-4 and max(LY[i][k], LY[i+1][k])+8 > y-24 and abs(LY[i][k]-LY[i+1][k]) > 1) for k in LY[i] if k != l and k in LY[i+1])
        if ok: txt(XL[i]+2, y-LBY, nm, LBS, 700, LINES[l][1], f'class="lb" data-l="{lid[l]}"'); last = i
# posters
exec(open('art.py').read())
group = {n: [f'p{q+1}' for q, gr in enumerate(m.GROUPS) if n in gr[3]] for n in T}
if name == 'mcu': group['dd1'].append('p6')
STAR = '<svg class="star" viewBox="0 0 24 24" role="img" aria-label="IMDb rating"><path d="M12 1.6 L15.2 8.6 L22.8 9.4 L17.1 14.5 L18.7 22 L12 18.2 L5.3 22 L6.9 14.5 L1.2 9.4 L8.8 8.6 Z"/></svg>'
NOWRAP = ('Spider-Man:', 'Ant-Man', 'She-Hulk:', 'Season 1', 'Season 2', 'Vol. 2', 'Vol. 3')
def strip(n, r):      # the two scores under a poster, each in its own color. Seasons with their own critic scores are listed.
    v = m.METACRITIC[n]; c = mc_color(v); a, b = band(r)
    if v is None: t = 'No critic score'
    elif isinstance(v, int): t = f'Metacritic <b>{v}</b>'
    else:
        parts = re.findall(r'([^:,]+): (\d+)', v); one = [f'S{k.split()[-1]} <b>{x}</b>' if 'Season' in k else f'<b>{x}</b>' for k, x in parts]
        t = ('Metacritic ' if len(one) == 1 else '' if 'Season' in v else 'Critics ') + ' · '.join(one)
    return f'<span class="rt"><span class="im" style="background:{a};color:{b}">{STAR} {r:.1f}</span><span class="cr"' + (f' style="background:{c[0]};color:{c[1]}"' if c else '') + f'>{t}</span></span>'
cards = {}
def arc_card(n, t):
    ext = t['show'] == 'ext'; tv = ext and m.starwars.TITLES[t['main']]['kind'] == 'series'; w, h = dims(n); bz = 10 if tv else 0; mot, pal, fig = t['art']
    keys = [lid[l] for l in L if n in nodes[l]] + group[n] + (['main'] if n in MAIN else []); fs = m.SIZES.get(n, 20 if ext else round(min(34, 402/(.45*len(t['title']))), 1))
    return f'''<button type="button" class="card arc {'ext' if ext else 'still'}{' tv' if tv else ''}{' main' if n in MAIN else ''}" id="c-{n}" data-id="{n}" data-n="{' '.join(keys)}" style="left:{XL[col[n]]+(W-w)//2}px;top:{round(pos[n]-h/2)}px"><span class="frame"><svg class="art" aria-hidden="true" width="{w-2*bz}" height="{h-2*bz}" viewBox="0 0 {w-2*bz} {h-2*bz}">{poster(n, mot, pal, w-2*bz, h-2*bz, fig if ext else 0)}</svg></span><span class="cap" style="background:{m.SHOWS[t['show']][1]};font-size:{fs}px"><span>{m.BREAKS.get(n, esc(t['title']).replace('Season ', 'Season&nbsp;').replace('Seasons 1 and 2', 'Seasons&nbsp;1&nbsp;and&nbsp;2'))}</span></span><span class="mc">{('Series' if tv else 'Film') if ext else episodes(n)}</span></button>'''
if ARCMAP:
    MY = P['bottom']+34; MW, MH = 312, 70; per = (WID-120)//MW
    txt(60, MY, 'Other episodes: stories that stand alone', 32, 700, SUB, tag='h2')
    for k, (n, t) in enumerate(m.MINOR.items()):
        mot, pal, fig = t['art']
        add(f'''<button type="button" class="card mini" id="c-{n}" data-id="{n}" data-n="" style="left:{60+k%per*MW}px;top:{MY+48+k//per*MH}px"><span class="frame"><svg class="art" aria-hidden="true" width="162" height="91" viewBox="0 0 162 91">{poster(n, mot, pal, 162, 91, 0)}</svg></span><span class="cap"><span>{esc(t['title'])}</span></span><span class="mc">{episodes(n)}</span></button>''')
    print('stand-alone rows end at', MY+48+(len(m.MINOR)-1)//per*MH+60, 'key starts at', HEI-300)
    cards = {n: arc_card(n, t) for n, t in m.MAJOR.items()}
elif not PLAIN: assert set(m.METACRITIC) == set(T)
def scores(n, t):      # the last strip under a game or film
    if t.get('tag'): return ''
    v = m.METACRITIC[n]; c = mc_color(v); st = f' style="background:{c[0]};color:{c[1]}"' if c else ''
    if PLAIN == 'game': return f'<span class="rt"><span class="cr"{st}>' + ('No Metacritic score' if v is None else 'Metacritic <b>' + ' · '.join(re.findall(r'\d+(?=,|$)', str(v))) + '</b>') + '</span></span>'
    return strip(n, t['rating'])
def plain_card(n, t):
    s = m.BREAKS.get(n) or esc(t['title']); lum = sum(int(t['color'][k:k+2], 16)*w for k, w in ((1, .3), (3, .59), (5, .11))); keys = [lid[l] for l in L if EXTRA.get(n, (n,))[0] in nodes[l]] + group[n]
    if '<br>' not in s and ': ' in s and len(s) > (24 if W > 200 else 17): s = s.replace(': ', ':<br>', 1)
    longest = max(len(re.sub('<[^>]*>|&[a-z#0-9]+;', '', q)) for q in s.split('<br>')); room = (W-10)/.45
    fs = m.SIZES.get(n) or max(min(21 if '<br>' in s or longest > 22 else 28, room/longest), 17 if longest*17*.45 > W-10 else 0)
    soon = f'<b class="maybe">{t["tag"]}</b>' if t.get('tag') else ''; mot, pal, fig = t['art']; short = {'Straight to video': 'Video'}.get(t['note'], t['note'])
    return f'''<button type="button" class="card" id="c-{n}" data-id="{n}" data-n="{' '.join(keys)}" style="left:{XL[col[n]]}px;top:{round(pos[n]-H/2)}px"><span class="frame"><svg class="art" aria-hidden="true" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{poster(n, mot, pal, W, H, fig)}</svg>{soon}</span><span class="cap" style="background:{t['color']};color:{'#0E131A' if lum > 115 else '#fff'};font-size:{fs:.1f}px"><span>{s}</span></span><span class="mc">{t['year']} · {esc(short)}</span>{scores(n, t)}</button>'''
if PLAIN: cards = {n: plain_card(n, t) for n, t in T.items()}
for n, t in () if ARCMAP or PLAIN else T.items():
    x, y = XL[col[n]], round(pos[n]-H/2); tv = t['kind'] == 'series'; bz = 10 if tv else 0; aw, ah = W-2*bz, H-2*bz; mot, pal, fig = t['art']
    s = m.BREAKS.get(n)
    if not s:
        s = esc(t['title'])
        for z in ('Far From Home', 'No Way Home', 'Brand New Day', 'Attorney at Law'): s = s.replace(' '+z, f'<br>{z}')
        if ': ' in s and '<br>' not in s: s = s.replace(': ', ':<br>', 1)
        for z in NOWRAP: s = s.replace(z, f'<span class="nw">{z}</span>')
    longest = max(len(re.sub('<[^>]*>|&amp;', '', q)) for q in s.split('<br>'))
    fs = 20.5 if longest <= 21 else max(15.5, 20.5*21.4/longest)
    keys = [lid[l] for l in L if n in nodes[l]] + group[n] + (['main'] if n in MAIN else [])
    soon = '' if t['rating'] else '<b class="maybe">' + t.get('tag', 'Maybe?') + '</b>'
    cards[n] = f'''<button type="button" class="card{' tv' if tv else ''}{' main' if n in MAIN else ''}" id="c-{n}" data-id="{n}" data-n="{' '.join(keys)}" style="left:{x}px;top:{y}px"><span class="frame"><svg class="art" aria-hidden="true" width="{aw}" height="{ah}" viewBox="0 0 {aw} {ah}">{poster(n, mot, pal, aw, ah, fig)}</svg>{soon}</span><span class="cap" style="background:#33445A;font-size:{fs:.1f}px"><span>{s}</span></span>{strip(n, t["rating"]) if t["rating"] else f'<span class="mc">{t["released"]}</span>'}</button>'''
for c in COL:
    for n in c: add(cards[n])
for n, (k, y, l, note) in EXTRA.items():      # a card under another one, joined by a dashed line
    x, a, b = XL[col[n]], round(pos[k]+H/2+CAPH), round(y-H/2)
    add(f'<div class="tie" style="left:{x+22}px;top:{a+8}px;height:{b-a-20}px;border-color:{LINES[l][1]}"></div>')
    for q, s in enumerate(note): txt(x+46, (a+b)/2-54+q*34, s, 29, 600, SUB)
    add(cards[n])
if name == 'starwars':      # a hint on the three posters that open their own timeline
    for n in ('tcw', 'bb', 'reb'): cards[n]; out[:] = [x.replace('</svg></span>', '</svg><b class="door">Open timeline &rarr;</b></span>', 1) if x == cards[n] else x for x in out]
# heading and key
txt(60, 42, P['h1'], 112, 800, tag='h1')
txt(P['sub_x'], 60, P['sub'][0], 42); txt(P['sub_x'], 112, P['sub'][1], 42, 500, SUB)
kx = 52; R = P.get('key_rows', 4)
if WIDE: kh = P.get('keyh', 236); ky, kw = HEI-64-kh, WID-104; kcol, ktop, rh = P.get('key_cols', 640), 62, 42
else: ky = KEYTOP+18; kw, kh = XL[KEYC]-46-kx, HEI-46-ky; kcol, ktop, rh = (kw-50)/2, 76, (kh-384)/R
box(kx, ky, kw, kh, 'background:#0B0F15;border:2px solid #4A5867;border-radius:6px')
txt(kx+32, ky+(10 if WIDE else 16), 'Storyline key', 46, 800, tag='h2')
for i, l in enumerate(L):
    cx, cy = kx+32+(i//R)*kcol, ky+ktop+(i%R)*rh+rh/2; c = LINES[l][1]
    core = f'<path d="M0 10H64" stroke="#0B0F15" stroke-width="3"/>' if l == lead and not ARCMAP else ''
    add(f'<div class="ky" data-l="{lid[l]}" tabindex="0" role="button" style="left:{round(cx)}px;top:{round(cy-16)}px"><svg aria-hidden="true" width="80" height="20" viewBox="0 0 80 20"><path d="M0 10H66" stroke="{c}" stroke-width="{(14 if ARCMAP else 10) if l==lead else 7}"/>{core}<path d="M62 1 L79 10 L62 19Z" fill="{c}"/></svg>{esc(LINES[l][0])}</div>')
if WIDE: lx, yy, q, ry = kx+32+math.ceil(len(L)/R)*kcol+130, ky+16, 480, ky+126; rx = lx
else: lx, yy, q, ry = kx+38, ky+kh-274, (kw-64)/3, ky+kh-104; rx = kx+38; box(kx+32, yy-14, kw-64, 2, 'background:#4A5867')
LEGEND = () if PLAIN else (('Story arc', 'Click for its episodes', ' arc'), ('Other film or series', 'White bezel for series', ' tv'), ('Main story', 'White line and yellow outlines', ' main')) if ARCMAP else (('Film', 'No border. Dates are in the pop-ups', ''), *([(P['series'], 'White bezel', ' tv')] if any(t.get('kind') == 'series' for t in T.values()) else []), ('Main story', 'Yellow outline: needed to follow the central plot', ' main'))
for i, (a, b, cls) in enumerate(LEGEND):
    attrs = f'class="lg" data-l="{lid["MS"] if ARCMAP else "main"}" tabindex="0" role="button"' if cls == ' main' else 'class="lg"'
    add(f'<div {attrs} style="left:{round(lx+i*q)}px;top:{round(yy+10)}px;width:{round(q-22)}px"><i class="sw{cls}"></i><span><b>{a}</b><br>{b}</span></div>')
if WIDE: rx, ry, rg = lx+len(LEGEND)*q+40, ky+22, 50
else: ry, rg = ky+kh-138, 50
for r, (head, fn, items) in enumerate(() if ARCMAP else (('IMDb', band, ((8, '★ 7.5 and up'), (7, '★ 6.9 to 7.4'), (6.5, '★ 6.2 to 6.8'), (5, '★ 6.1 and under'))), ('Metacritic', mc_band, ((70, '61 and up'), (50, '40 to 60'), (30, '39 and under'))))[PLAIN == 'game':]):
    txt(rx, ry+r*rg+5, head, 27, 700)
    for i, (v, lab) in enumerate(items):
        box(rx+152+i*250, ry+r*rg, 232, 40, f'border-radius:5px;background:{fn(v)[0]};color:{fn(v)[1]};font-size:24px;line-height:40px;font-weight:700;text-align:center', lab, f'class="{head.lower()}"')
if WIDE: [txt(rx, ky+(30 if ARCMAP else 92 if PLAIN == 'game' else 134)+31*k, t, 23, 500, SUB) for k, t in enumerate(P['note'])]
else: txt(kx+32, ky+kh-33, P['note'], 21, 500, SUB)
if MAYBE is not None: add(f'<div class="dashkey" style="left:{kx+kw+24 if not WIDE else WID-900}px;top:{HEI-(100 if not WIDE else 52)}px"><svg aria-hidden="true" width="92" height="20" viewBox="0 0 92 20"><path d="M0 10H92" stroke="#F3F5F7" stroke-width="7" stroke-dasharray="16 11"/></svg>Dashed: may continue in Secret Wars, not confirmed</div>')
add(f'<p class="credit" style="left:{kx if WIDE else kx+kw+24}px;top:{HEI-(46 if WIDE else 58)}px">{P['credit'] if PLAIN else ''}{'Episode images from <a href="https://www.tvmaze.com">TVmaze</a>. ' if ARCMAP else ''}{'' if PLAIN else 'Poster images from <a href="https://www.themoviedb.org">TMDB</a>. This product uses the TMDB API but is not endorsed or certified by TMDB.'}</p>')

# ---------- highlight rules ----------
def rules(state):      # state(k) is the selector for "k is lit"
    dim = ',\n'.join(f'{state(k)} :is(.card:not([data-n~="{k}"]),.ln:not([data-l="{k}"]),.lb:not([data-l="{k}"]),.ky:not([data-l="{k}"])' + (f',.ph:not([data-l="{k}"])' if k[0] == 'p' else '') + ')'
        for k in [lid[l] for l in L] + [f'p{q+1}' for q in range(len(m.GROUPS))])
    if PLAIN: return f'{dim}{{opacity:.1}}\n'
    return f'{dim}{{opacity:.1}}\n{state("main")} .card:not(.main){{opacity:.1}}\n{state("main")} :is(.ln,.lb,.ky):not([data-l="{lid[lead]}"]){{opacity:.3}}\n'
hl = rules(lambda k: f'.map[data-pin="{k}"]') + '@media (hover:hover){\n' + rules(lambda k: f'.map:not([data-pin]):has([data-l="{k}"]:hover)') + '}\n'
fonts = ''.join("@font-face{font-family:'Barlow Condensed';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}\n" % (w, base64.b64encode(open(f'fonts/barlow-condensed-latin-{w}-normal.woff2', 'rb').read()).decode()) for w in (500, 600, 700, 800))

# ---------- page ----------
chart = list(T) if ARCMAP else [n for c in COL for n in c] + list(EXTRA); rel = sorted(chart, key=lambda n: (released(n), chart.index(n)))
if name == 'mcu': assert rel == chart, [a for a, b in zip(rel, chart) if a != b]
ALSO = {'mcu': ('marvel-multiverse.html', 'See the X-Men and Spider-Man multiverse'), 'multiverse': ('index.html', 'See it on the MCU chart')}
if name in ALSO: SHARED = importlib.import_module('multiverse').MCU
SHOWPAGE = {'tcw': 'star-wars-clone-wars.html', 'bb': 'star-wars-bad-batch.html', 'reb': 'star-wars-rebels.html'}
def info(n, t):
    if PLAIN:
        a = m.ALSO.get(n) if hasattr(m, 'ALSO') else None
        return dict(t=t['title'], about=t['about'], poster=t['poster'], kind='Film', show=t['show'], color=t['color'] if t['color'] != '#FFFFFF' else '#465566', date=f"{t['year']}, {t['note']}") | ({} if t.get('tag') else dict(critics=m.METACRITIC[n], mc=mc_color(m.METACRITIC[n]))) | (dict(rate=f"{t['rating']:.1f}", band=band(t['rating'])) if t.get('rating') else {}) | (dict(link=dict(href=a[0], text=a[1])) if a else {})
    if ARCMAP:
        nm, c = m.SHOWS[t['show']]; x = t['show'] == 'ext'; k = m.starwars.TITLES[t['main']] if x else None
        d = dict(t=t['title'], about=t['about'], poster=t['poster'], kind={'film': 'Film', 'series': 'Series'}[k['kind']] if x else 'Arc', date=k['released'] if x else episodes(n))
        return d | (dict(link=dict(href='star-wars.html#'+t['main'], text='See it on the Star Wars timeline'), **({'open': SHOWPAGE[t['main']]} if t['main'] in SHOWPAGE else {})) if x else dict(still=True, show=nm, color=c, place=('Stands alone' if n in m.MINOR else 'Carries on' if n in MAIN or sum(n in nodes[l] for l in L) else ''), eps=[[s, e, m.EPISODES[t['show']][s, e].replace('Part ', 'Part\u00a0')] for s, e in t['eps']]))
    also = dict(link=dict(href=f'{ALSO[name][0]}#{n}', text=ALSO[name][1])) if name in ALSO and n in SHARED else {}
    if t['rating'] is None: return dict(t=t['title'], kind='Film', date=t['released'], place='Not out yet', about=t['about'], poster=t['poster']) | also
    d = dict(t=t['title'], kind='Film' if t['kind'] == 'film' else 'Series', date=t['released'], group=m.GROUP_LABEL[n], rate=f"{t['rating']:.1f}", band=band(t['rating']), critics=m.METACRITIC[n], mc=mc_color(m.METACRITIC[n]), about=t['about'], poster=t['poster'])
    return d | also | (dict(link=dict(href=SHOWPAGE[n], text='Open its own timeline'), open=SHOWPAGE[n]) if name == 'starwars' and n in SHOWPAGE else {})
from stories import STORIES
def story(l):
    s = getattr(m, 'STORIES', {}).get(l) or STORIES.get(name, {}).get(l) or (STORIES['shows'].get(l) if ARCMAP else None); assert s, f'stories.py has no summary for {name} {l}'; return s
data = dict(page={k: P[k] for k in ('short', 'count', 'order')} | dict(main=None if ARCMAP or PLAIN else story('main'), fit=P.get('fit') or (P['bottom'] if ARCMAP else HEI), tall=ARCMAP or 'fit' in P, plain=PLAIN, pick='Series' if name in ('nintendo', 'disney') else 'Storyline'), story=chart if name == 'multiverse' else rel if name == 'nintendo' else [x for n in T if n not in EXTRA for x in [n] + [e for e in EXTRA if EXTRA[e][0] == n]], release=rel,
    titles={n: info(n, t) for n, t in T.items()},
    lines=[dict(id=lid[l], name=LINES[l][0], color=LINES[l][1], double=l == lead and not ARCMAP, **({'set': m.LINE_SET[l]} if hasattr(m, 'LINE_SET') else {}), story=story(l), keys=(m.KEYS if hasattr(m, 'KEYS') else dict(SK=['main'], AH=['ahsoka'], MA=['maul'], ML=['mandalore']) if name == 'starwars' else {}).get(l, []), titles=nodes[l] + [n for n, e in EXTRA.items() if e[2] == l]) for l in L])
CHARTS = (('Marvel', '#E5484D', (('index.html', 'MCU', 'Films and series'), ('marvel-multiverse.html', 'X-Men and Spider-Man', 'The other universes'))),
    ('Star Wars', '#FFE45C', (('star-wars.html', 'Films and series', 'In story order'), ('star-wars-clone-wars.html', 'The Clone Wars', 'Every story arc'), ('star-wars-bad-batch.html', 'The Bad Batch', 'Every story arc'), ('star-wars-rebels.html', 'Rebels', 'Every story arc'))),
    ('Nintendo', '#3FD08A', (('nintendo.html', 'All series', '16 series, by year'), ('zelda-timeline.html', 'Zelda', 'In story order'))),
    ('Disney and Pixar', '#5CD0F5', (('disney.html', 'Film series', 'By year'),)))
CATEGORY = next(c for c, _, pages in CHARTS for f, *_ in pages if f == P['file'])
nav = ''.join(f'<section style="--c:{c}"><h3>{n}</h3>' + ''.join(f'<a href="{f}"{" aria-current=page" if f == P["file"] else ""}><b>{t}</b><small>{d}</small></a>' for f, t, d in pages) + '</section>' for n, c, pages in CHARTS)
page = open('page.html').read()
if ARCMAP: page = page.replace('<body>', '<body class="arcs">')
if ARCMAP: page = re.sub(r'<button[^>]*id="c-(imdb|mc)".*?</button>\n', '', page).replace('<div class="tools">', '<div class="tools">\n<a class="back" id="back" href="star-wars.html" title="Or press Escape"><span aria-hidden="true">&larr;</span> Star Wars timeline</a>')
if PLAIN:
    if PLAIN == 'game': page = re.sub(r'<button[^>]*id="c-imdb".*?</button>\n', '', page)
    page = page.replace('id="main"', 'id="main" hidden').replace('<body>', f'<body class="{PLAIN}">')
    if 'back' in P: page = page.replace('<div class="tools">', f'<div class="tools">\n<a class="back" id="back" href="{P["back"][0]}" title="Or press Escape"><span aria-hidden="true">&larr;</span> {P["back"][1]}</a>')
heads = ''.join(f'<span style="--x:{edge(a)};--w:{edge(b+1)-edge(a)};background:{"#2C3847" if q%2==0 else "#232D3A"}">{esc(h)}</span>' for q, (h, a, b) in enumerate(spans)) if P.get('lanes') else ''
CARDCSS = f'.card{{width:{W}px;height:{H}px}}.frame>*{{width:{W}px;height:{H}px}}.cap{{top:{H+12}px;width:{W}px}}.mc{{top:{H+61}px;width:{W}px}}.rt{{top:{H+90}px;width:{W}px}}' if PLAIN else ''
for k, v in dict(LANES=(f'<div class="heads">{heads}</div>' if heads else '') + (f'<div class="lanes">{"".join(lanes)}</div>' if lanes else ''), TITLE=P['title'], ABOUT=esc(P['sub'][0]), FONTS=fonts, CSS=open('page.css').read().replace('2304px', f'{HEI}px').replace('6912px', f'{WID}px').replace('72in 24in', f'{WID/96:g}in {HEI/96:g}in'), HIGHLIGHT=CARDCSS + hl, MAP='\n'.join(out), NAV=nav, CATEGORY=CATEGORY, DATA=json.dumps(data, ensure_ascii=False).replace('</', '<\\/'), JS=open('page.js').read().replace('W = 6912, H = 2304', f'W = {WID}, H = {HEI}')).items(): page = page.replace('{{'+k+'}}', v)
open(f'../{P["file"]}', 'w').write(page); print(P['file'], len(page)//1024, 'KB')
