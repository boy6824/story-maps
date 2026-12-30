"""The Zelda story timeline, in Nintendo's official order. Descriptions and box art come from nintendo_games.txt.
After changing it, run: python3 solve.py zelda && python3 build.py zelda"""
import nintendo
A, B, C, D = '#3FD08A', '#F0453E', '#5CD0F5', '#FFB03A'
ROWS = [('The hero is defeated', B, 'alttp la oos albw tfh eow zel zel2'), ('Start, then child era', A, 'ss mc fs oot mm tp fsa botw totk'), ('Adult era', C, 'ww ph st')]
COLUMNS = [(h, c.split()) for h, c in [('The beginning', 'ss'), ('The beginning', 'mc'), ('The beginning', 'fs'), ('The split', 'oot'), ('Three timelines', 'alttp mm ww'), ('Three timelines', 'la tp ph'),
    ('Three timelines', 'oos fsa st'), ('Three timelines', 'albw'), ('Three timelines', 'tfh'), ('Three timelines', 'eow'), ('Three timelines', 'zel'), ('Three timelines', 'zel2'), ('Set apart', 'botw'), ('Set apart', 'totk')]]
_c = {n: c for _, c, ids in ROWS for n in ids.split()} | {'mm': '#FFD84A', 'tp': '#FFD84A', 'fsa': '#FFD84A', 'botw': '#C98BFF', 'totk': '#C98BFF'}
_n = {A: 'Before the split', B: 'The hero is defeated', C: 'Adult era', '#FFD84A': 'Child era', '#C98BFF': 'Far future'}
TITLES = {n: nintendo.GAMES[n] | dict(title=nintendo.GAMES[n]['title'].replace('Zelda: ', ''), color=_c[n], show=_n[_c[n]], art=('sunhill', _c[n], 0)) for _, c in COLUMNS for n in c}
TITLES['oot'] |= dict(about="Link travels seven years into the future to stop Ganondorf. What happens in the last fight splits the story into three timelines: Link loses, Link is sent back to his childhood, or the world goes on without him.")
TITLES['botw'] |= dict(about="Link wakes after 100 years into a ruined Hyrule. Nintendo sets this and its sequel apart from the three timelines, so it doesn't say which one they follow.")
TITLES['ootr'] = nintendo.GAMES['ootr'] | dict(title='Ocarina of Time (remake)', color=A, show='Before the split', art=('sunhill', A, 0))
LINES = {k: (n, c, t.split()) for k, n, c, t in [('ST', 'Before the split', A, 'ss mc fs oot'), ('DF', 'The hero is defeated', B, 'oot alttp la oos albw tfh eow zel zel2'),
    ('CH', 'Child era', '#FFD84A', 'oot mm tp fsa'), ('AD', 'Adult era', C, 'oot ww ph st'), ('FU', 'Breath of the Wild and Tears of the Kingdom', '#C98BFF', 'botw totk')]}
KEYS = {k: ['zelda'] for k in LINES if k == 'ST'}; SHORT = {}; MAIN = []; SIZES = {}; BREAKS = {}; METACRITIC = nintendo.METACRITIC
GROUPS = [('One story', '', '#1F6F4F', 'ss mc fs oot ootr'.split()), ('Three stories', '', '#465566', 'alttp mm ww la tp ph oos fsa st albw tfh eow zel zel2'.split()), ('Far in the future', '', '#5B3FA0', ['botw', 'totk'])]; GROUP_LABEL = {}
TIERS = [(n, ids.split(), 580 + q*490) for q, (n, _, ids) in enumerate(ROWS)]
EXTRA = {'ootr': ('oot', TIERS[2][2], 'ST', ['Remade in 2026.', 'Same story,', 'same split.'])}      # a card under another one, on the same lines
ALSO = {n: ('nintendo.html#' + n, 'See it on the Nintendo timeline') for n in TITLES if n != 'fs'}
_b = TIERS[-1][2] + 120 + 130 + 50
PAGE = dict(file='zelda-timeline.html', short='Zelda', title='The Legend of Zelda story timeline', h1='The Legend of Zelda, in story order', sub_x=1900,
    sub=['Nintendo’s official order. Ocarina of Time can end three ways, and each ending has its own future.', 'Click a color to follow one timeline, or click a game for more.'],
    lead='ST', card=(240, 240), step=16, gap=33, key='wide', plain='game', series='', count='Game', order='story', about='Zelda', back=('nintendo.html', 'Nintendo timeline'),
    width=150 + 58 + 240 + (len(COLUMNS)-1)*330, bottom=_b, height=_b + 330,
    credit='Box art from <a href="https://en.wikipedia.org">Wikipedia</a>, owned by Nintendo.', note=['The order is from Nintendo’s Zelda website. Older books put a few games elsewhere.', 'Unofficial fan-made chart.'])
