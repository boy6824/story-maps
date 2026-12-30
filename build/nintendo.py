"""The Nintendo chart. The games are in nintendo_games.txt: id|title|year|console|box art on Wikipedia|description.
After changing games or series, run: python3 build.py nintendo (every line keeps to its own row, so there is no layout to solve)"""
import re
ART = 'https://upload.wikimedia.org/wikipedia/en/'
GAMES = {}
for line in open('nintendo_games.txt', encoding='utf-8'):
    i, title, year, console, art, about = line.rstrip('\n').split('|')
    GAMES[i] = dict(title=title, year=int(year), note=console, poster=ART + art if art else None, about=about)

# Metacritic critic scores, from nintendo_scores.txt. Two versions with different scores are written as "X: 87, Y: 88".
SCORES = dict(line.rstrip('\n').split('|') for line in open('nintendo_scores.txt', encoding='utf-8') if line[0] != '#')
METACRITIC = {i: (int(v) if v.isdigit() else v) if (v := SCORES.get(i)) else None for i in GAMES}

# Rows, top to bottom: (name, color, motif for the simple artwork, games). Series that never join Smash Bros. by themselves sit on the outside.
ROWS = [
('Mario Kart', '#FFB03A', 'road', 'smk mk64 mksc mkdd mkds mkw mk7 mk8 mkwd'),
('3D Mario', '#FF8A8A', 'planets', 'sm64 sun gal gal2 m3dl m3dw ody'),
('Super Mario', '#F0453E', 'dawn', 'mb smb smb2 sml smb3 smw sml2 nsmb nsmbw nsmb2 nsmbu smm smm2 smbw'),
('Donkey Kong', '#C98A4B', 'forest', 'dk dkjr dkc dkc2 dkc3 dk64 djb dkcr dktf dkb'),
('Yoshi', '#7FDB4A', 'grass', 'yi ys yids yni yww ycw ymb'),
('Wario', '#E8E03A', 'comic', 'wl wl2 wl3 wl4 wwi wwt wsm wls wwg wwgt wwmi'),
('Zelda', '#3FD08A', 'sunhill', 'zel zel2 alttp la oot mm oos ww fsa mc tp ph st ss albw tfh botw totk eow ootr'),
('Super Smash Bros.', '#FFFFFF', 'fracture', 's64 ssbm ssbb ssb4 ssbu'),
('Pokémon', '#FFE45C', 'storm', 'rb gs rs dp hgss bw bw2 xy psm lgp swsh pla psv plza pww'),
('Kirby', '#FF9CC6', 'bubbles', 'kdl ka kdl2 kss kdl3 k64 kar kam ksq key krdl ktd kpr ksa kfl kars'),
('Star Fox', '#8FB4C8', 'aurora', 'sf sf64 sfa sfas sfc sfz sf26'),
('Metroid', '#FF7F32', 'hex', 'met met2 sm fus zm mom msr mdr mrav'),
('Metroid Prime', '#C98BFF', 'eclipse', 'mp mp2 mp3 mp4'),
('Fire Emblem', '#5C8CFF', 'columns', 'fe1 fe3 fe4 fe6 fe7 fe8 fe9 fe10 fea fef fee feth feeg fefw'),
('Animal Crossing', '#7CE0C3', 'branches', 'ac acww accf acnl acnh'),
('Splatoon', '#E052E8', 'arena', 'spl spl2 spl3 splr'),
]
ROWS = [(n, c, a, g.split()) for n, c, a, g in ROWS]
SMASH = ROWS[7][3]; HEAD_START = {}
TITLES = {i: GAMES[i] | dict(show=n, color=c, art=(a, c, 0)) for n, c, a, g in ROWS for i in g}
TITLES['pww'] = dict(TITLES['pww'], tag='2027'); TITLES['mrav'] = dict(TITLES['mrav'], tag='Jan 28, 2027')

# Columns: every year gets as many as its busiest row needs, and each Smash Bros. game has its own.
COLUMNS = []
for y in sorted({t['year'] for t in TITLES.values()}):
    per = [[i for i in g if TITLES[i]['year'] == y] for n, *_, g in ROWS if g is not SMASH]
    for k in range(max(map(len, per))): COLUMNS.append((str(y), [p[k] for p in per if len(p) > k]))
    COLUMNS += [(str(y), [i]) for i in SMASH if TITLES[i]['year'] == y]
_at = {i: q for q, (_, c) in enumerate(COLUMNS) for i in c}

# Storylines: a row's own games, where it branches off from, and the Smash Bros. games it's in.
g = {n: ids for n, _, _, ids in ROWS}; color = {n: c for n, c, *_ in ROWS}
LINES = {k: (n, color[n], sorted(a.split() + g[n] + b.split(), key=_at.get)) for k, n, a, b in [
('SB', 'Super Smash Bros.', '', ''),
('SM', 'Super Mario', 'dk', 's64 ssbm ssbb ssb4 ssbu'), ('M3', '3D Mario', 'smw', ''), ('MK', 'Mario Kart', 'smw', ''),
('DK', 'Donkey Kong', '', 's64 ssbm ssbb ssb4 ssbu'), ('YO', 'Yoshi', 'smw', 's64 ssbm ssbb ssb4 ssbu'), ('WA', 'Wario', 'sml2', 'ssbb ssb4 ssbu'),
('ZE', 'Zelda', '', 's64 ssbm ssbb ssb4 ssbu'), ('PK', 'Pokémon', '', 's64 ssbm ssbb ssb4 ssbu'), ('KB', 'Kirby', '', 's64 ssbm ssbb ssb4 ssbu'),
('SF', 'Star Fox', '', 's64 ssbm ssbb ssb4 ssbu'), ('MT', 'Metroid', '', 's64 ssbm ssbb ssb4 ssbu'), ('MP', 'Metroid Prime', 'sm', ''),
('FE', 'Fire Emblem', '', 'ssbm ssbb ssb4 ssbu'), ('AC', 'Animal Crossing', '', 'ssb4 ssbu'), ('SP', 'Splatoon', '', 'ssbu')]}
KEYS = {'ZE': ['zelda']}; SHORT = {}; MAIN = []; SIZES = {}
BREAKS = {'ssb4': 'Super Smash Bros.<br>for 3DS and Wii U', 'fe1': 'Fire Emblem: Shadow Dragon<br>and the Blade of Light', 'lgp': 'Pokémon: Let’s Go,<br>Pikachu! and Eevee!'}

_era = [('Arcade and NES', '#465566', 1981, 1990), ('Super Nintendo and Game Boy', '#5B3FA0', 1991, 1995), ('Nintendo 64', '#2F6F4F', 1996, 2000), ('GameCube and Game Boy Advance', '#3B4FA0', 2001, 2005),
    ('Wii and DS', '#2A6F8E', 2006, 2011), ('Wii U and 3DS', '#1F5FA8', 2012, 2016), ('Switch', '#A8322E', 2017, 2024), ('Switch 2', '#7A2F5F', 2025, 2099)]
GROUPS = [(n, '', c, [i for i, t in TITLES.items() if a <= t['year'] <= b]) for n, c, a, b in _era]; GROUP_LABEL = {}

STEP = 444; TIERS = [(n, ids, 560 + q*STEP) for q, (n, _, _, ids) in enumerate(ROWS)]
OWN_ROW = {k: y for k, (n, *_) in LINES.items() for r, _, y in TIERS if r == n}
_bottom = TIERS[-1][2] + 120 + 130 + 50
ALSO = {i: ('zelda-timeline.html', 'See it on the Zelda story timeline') for i in g['Zelda']}
PAGE = dict(file='nintendo.html', short='Nintendo', title='Nintendo games timeline', h1='Nintendo, series by series', sub_x=1300,
    sub=['The main games in Nintendo’s biggest series, by the year they came out in North America. Colored lines show where a series branches off, and where they all meet: Super Smash Bros.',
         'Each row is one series. Click a color to follow it, or click a game for more.'],
    lead='SB', card=(240, 240), wide={i: 150 for i in SMASH}, step=16, gap=33, key='wide', plain='game', lanes=True, fit=2310, series='', count='Game', order='release', about='Nintendo',
    width=150 + 58 + 240 + (len(COLUMNS)-1)*318 + 300*len(SMASH), bottom=_bottom, height=_bottom + 330,
    credit='Box art from <a href="https://en.wikipedia.org">Wikipedia</a>, owned by Nintendo and its partners.',
    note=['Years are for North America, except for games that only came out in Japan.', 'Metacritic has no scores for games from before the Nintendo 64, or for Game Boy and Game Boy Color games.', 'Remakes and spin-offs are mostly left out. Unofficial fan-made chart.'])
