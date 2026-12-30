"""The Disney and Pixar film series chart. The films are in disney_films.txt.
A line that starts with # is a series: #studio|series|summary. The films under it are: title|year|where it came out (empty means cinemas)|description.
Posters are in disney_posters.json. After changing films, run: python3 build.py disney (there is no layout to solve)"""
import json, random, re
_p = json.load(open('disney_posters.json', encoding='utf-8'))
PALETTE = ['#FF7F32', '#5CD0F5', '#FFE45C', '#E052E8', '#7FDB4A', '#FF9CC6', '#5C8CFF', '#F0453E', '#3FD0A0', '#C9A0FF', '#FFB03A', '#8FB4C8', '#C6DC3E', '#FF8A8A']
_motif = dict(zip(('Pixar', 'Disney Animation', 'Live action'), (['planets', 'bubbles', 'lights', 'road', 'arena'], ['forest', 'dawn', 'aurora', 'sunhill', 'branches', 'ripples', 'eclipse'], ['stage', 'city', 'comic', 'skyline', 'retro', 'kaleido'])))
SERIES, TITLES, STORIES = [], {}, {}
for line in open('disney_films.txt', encoding='utf-8'):
    line = line.rstrip('\n')
    if line[0] == '#':
        studio, name, story = line[1:].split('|'); k = f'S{len(SERIES):02d}'
        color = PALETTE[len(SERIES)*5 % len(PALETTE)]; SERIES.append((k, studio, name, color, [])); STORIES[k] = story; continue
    title, year, where, about = line.split('|'); k, studio, name, color, ids = SERIES[-1]
    n = re.sub('[^a-z0-9]+', '-', title.lower()).strip('-') + '-' + year; ids.append(n); ms = _motif[studio]
    TITLES[n] = dict(title=title, year=int(year), note={'': 'Cinemas', 'Video': 'Straight to video'}.get(where, where), poster=_p.get(f'{title} {year}'), about=about, show=name, color=color, art=(ms[len(SERIES) % len(ms)], color, 1))
TITLES['frozen-iii-2027']['tag'] = 'Nov 2027'

# IMDb user ratings and Metacritic critic scores, from disney_scores.txt.
_s = {tuple(line.split('|')[:2]): line.rstrip('\n').split('|')[2:] for line in open('disney_scores.txt', encoding='utf-8') if line[0] != '#'}
METACRITIC = {}
for n, t in TITLES.items():
    r, c = _s.get((t['title'], str(t['year'])), ('', '')); t['rating'] = float(r) if r else None; METACRITIC[n] = int(c) if c else None

# Rows: each studio gets a few, and every series stays in one. A quick search looks for the tidiest way to share them.
SHARE = (('Disney Animation', 6), ('Pixar', 2), ('Live action', 4))
def _rows(studio, count, seed=3):
    R = random.Random(seed); s = [(i, [TITLES[n]['year'] for n in ids]) for i, (_, st, _, _, ids) in enumerate(SERIES) if st == studio]
    def cost(row):
        c = 0
        for a in range(len(s)):
            for b in range(a+1, len(s)):
                if row[a] != row[b]: continue
                x, y = s[a][1], s[b][1]; c += 60*len(set(x) & set(y)) + sum(y[0] < v < y[-1] for v in x) + sum(x[0] < v < x[-1] for v in y)
        return c
    row = [R.randrange(count) for _ in s]; cur = best = cost(row); keep = row[:]
    for it in range(9000):
        a = R.randrange(len(s)); was = row[a]; row[a] = R.randrange(count); new = cost(row)
        if new <= cur or R.random() < 2.718 ** (-(new-cur)/(12*.9993**it+.05)): cur = new
        else: row[a] = was
        if cur < best: best, keep = cur, row[:]
    return [[n for (i, _), r in zip(s, keep) if r == q for n in SERIES[i][4]] for q in range(count)]
ROWS = [(st if count == 1 else st, r) for st, count in SHARE for r in _rows(st, count)]
COLUMNS = []
for y in sorted({t['year'] for t in TITLES.values()}):
    per = [[n for n in r if TITLES[n]['year'] == y] for _, r in ROWS]
    for k in range(max(map(len, per))): COLUMNS.append((str(y), [p[k] for p in per if len(p) > k]))
LINES = {k: (name, color, ids) for k, _, name, color, ids in SERIES}
LINE_SET = {k: studio for k, studio, *_ in SERIES}      # the headings in the Series list
KEYS = {}; SHORT = {}; MAIN = []; GROUP_LABEL = {}
SIZES = {'the-chronicles-of-narnia-the-lion-the-witch-and-the-wardrobe-2005': 13.4, 'tinker-bell-and-the-legend-of-the-neverbeast-2014': 14.4}
BREAKS = {n: t['title'].replace(' and the ', '<br>and the ', 1) for n, t in TITLES.items() if t['title'].startswith(('Tinker Bell and', 'Aladdin and'))}
_era = [('Walt Disney’s years', '1937 to 1967', '#5B3FA0', 1900, 1967), ('The 70s and 80s', '', '#8E2F33', 1968, 1988), ('The big comeback', '1989 to 1999', '#2F5F9E', 1989, 1999), ('Sequels and Disney Channel', '2000 to 2009', '#A9560F', 2000, 2009),
    ('Remakes and Disney+', '2010 on', '#0F6B66', 2010, 2100)]
GROUPS = [(n, note, c, [i for i, t in TITLES.items() if a <= t['year'] <= b]) for n, note, c, a, b in _era]
# A line runs straight along its row when nothing is in the way. Otherwise it takes a lane above the posters, short trips lowest.
_at = {n: q for q, (_, c) in enumerate(COLUMNS) for n in c}; LANE = 30; TIERS, PASS, _y = [], {}, 352
for name, ids in ROWS:
    cards = {_at[n]: n for n in ids}; trips = []; lanes = []
    for l, (_, _, films) in LINES.items():
        if films[0] in ids: trips += [(b-a, a, b, l) for a, b in zip([_at[n] for n in films], [_at[n] for n in films][1:])]
    for _, a, b, l in sorted(trips):
        if not any(a < c < b for c in cards): lane = None
        else:
            lane = next((q for q, used in enumerate(lanes) if all(b <= x or y <= a for x, y in used)), len(lanes))
            if lane == len(lanes): lanes.append([])
            lanes[lane].append((a, b))
        for c in range(a+1, b): PASS[l, c] = lane
    y = _y + len(lanes)*LANE + 30 + 158; TIERS.append((name, ids, y)); _y = y + 276
    for (l, c), lane in list(PASS.items()):
        if LINES[l][2][0] in ids: PASS[l, c] = y if lane is None else y - 158 - 14 - lane*LANE
_b = _y + 20
PAGE = dict(file='disney.html', short='Disney', title='Disney and Pixar film series', h1='Disney and Pixar film series', sub_x=1480,
    sub=['Every series here has at least two films, by the year they came out. The three categories are Disney Animation with its remakes, then Pixar, then live action.', 'Each color is one series. Click a color to follow it, or click a poster for more.'],
    lead=None, step=16, gap=31, key='wide', key_rows=7, key_cols=430, plain='film', lanes=True, fit=2430, series='', count='Film', order='release', about='Disney', width=150 + 58 + 182 + (len(COLUMNS)-1)*262, bottom=_b, height=_b + 450, keyh=356,
    credit='Poster images from <a href="https://www.themoviedb.org">TMDB</a> and <a href="https://en.wikipedia.org">Wikipedia</a>. This product uses the TMDB API but is not endorsed or certified by TMDB.',
    note=['Marvel and Star Wars have their own charts.', 'Unofficial fan-made chart.'])
