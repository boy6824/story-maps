"""The X-Men, Deadpool and Spider-Man multiverse chart. Edit this file, then run: python3 build.py multiverse"""
import mcu

PAGE = dict(file='marvel-multiverse.html', short='Multiverse', title='X-Men and Spider-Man multiverse map', h1='X-Men and Spider-Man, across the multiverse', sub_x=2080,
    sub=['The films from outside the MCU, and how they lead into No Way Home, Deadpool & Wolverine and Avengers: Doomsday. In release order.',
         'Follow a color to follow that storyline. Click a poster for its story and watch order.'],
    lead='MU', width=7200, height=2440, step=20, gap=46, key='wide', maybe='dd', series='Series', count='film', order='release', about='Marvel',
    note=['IMDb: user ratings. Metacritic: critic scores out of 100. Both from December 2026.', 'The X-Men films change their own history, so not every story lines up.', 'Unofficial fan-made chart.'])

def _t(title, released, rating, art, poster, about, **more): return dict(title=title, kind='film', released=released, rating=rating, art=art, poster='/' + poster + '.jpg', about=about, **more)

# The art value is (motif, color, figure) for the minimalist poster.
TITLES = {
'x1': _t('X-Men', 'Jul 14, 2000', 7.3, ('beams', '#3F5F9E', 1), 'bRDAc4GogyS9ci3ow7UnInOcriN', "Wolverine, a loner with no memory of his past, is taken in by Professor X and his school for mutants. They have to stop Magneto, who sees a war with humans coming."),
's1': _t('Spider-Man', 'May 3, 2002', 7.5, ('skyline', '#B03A3A', 0), 'gh4cZbhZxyTbgxQPxD0dOudNPTn', "A spider bite gives shy Peter Parker (Tobey Maguire) amazing powers. He learns what they're for just as the Green Goblin starts to terrorize New York."),
'x2': _t('X2', 'May 2, 2003', 7.4, ('snow', '#4A7296', 1), 'bWMw0FMsY8DICgrQnrTSWbzEgtr', "After an attack on the president, Colonel Stryker comes for the mutants. The X-Men have to work with Magneto, and Wolverine gets closer to his past."),
's2': _t('Spider-Man 2', 'Jun 30, 2004', 7.5, ('city', '#A8502F', 0), 'olxpyq9kJAZ2NU1siLshhhXEPR7', "Being Spider-Man is costing Peter his job, his studies and Mary Jane. He wants to quit, but Doctor Octopus is putting the whole city at risk."),
'x3': _t('X-Men: The Last Stand', 'May 26, 2006', 6.6, ('burst', '#A84A2E', 1), 'a2xicU8DpKtRizOHjQLC1JyCSRS', "A cure for mutants splits their world in two. Magneto builds an army, and Jean Grey comes back with a power that no one can control."),
's3': _t('Spider-Man 3', 'May 4, 2007', 6.3, ('rain', '#5A5F6E', 0), 'sqZKCRYGovZ8aN99VVJSdL8Ja9k', "Peter's life is finally going well when a black suit from space brings out the worst in him. Sandman, Venom and an old friend all want revenge."),
'wo': _t('X-Men Origins: Wolverine', 'May 1, 2009', 6.5, ('forest', '#6E7A4A', 1), 'yj8LbTju1p7CUJg7US2unSBk33s', "How Logan became Wolverine, from his brother Victor to the experiment that gave him metal claws. It also has an early version of Deadpool, which later films ignore."),
'fc': _t('X-Men: First Class', 'Jun 3, 2011', 7.7, ('ocean', '#3A6E9C', 1), 'hNEokmUke0dazoBhttFN0o3L7Xv', "In 1962, young Charles Xavier and Erik Lehnsherr are friends. They bring together the first team of mutants during the Cuban Missile Crisis."),
'a1': _t('The Amazing Spider-Man', 'Jul 3, 2012', 6.9, ('hex', '#3F6FA8', 0), 'dQ8TOCYgP9pzQvSb1cmaalYqdb5', "A new universe with a new Peter Parker (Andrew Garfield). Looking into his parents' disappearance leads him to a scientist who becomes the Lizard."),
'tw': _t('The Wolverine', 'Jul 26, 2013', 6.7, ('mountain', '#8A4A3A', 1), '9zvDWFdc22pzq0BMcEsQaakBgPj', "Years after The Last Stand, Logan goes to Japan to see a man whose life he saved. The credits scene leads straight into Days of Future Past."),
'a2': _t('The Amazing Spider-Man 2', 'May 2, 2014', 6.6, ('storm', '#3A78B0', 0), 'h4NC0pkqvDX7Q6TI3PyW4NJKEYi', "Peter tries to keep his distance from Gwen Stacy to protect her. Electro takes over the city's power, and his old friend Harry Osborn needs something from him."),
'dofp': _t('X-Men: Days of Future Past', 'May 23, 2014', 7.9, ('split', '#5A4A8A', 0), 'bvN8iUpHyBIvniUk4e52SUZMA7Z', "Mutants are being wiped out in the future, so Wolverine's mind is sent back to 1973 to change history. Both X-Men casts are in it, and it rewrites the timeline."),
'dp1': _t('Deadpool', 'Feb 12, 2016', 8.0, ('road', '#B0332F', 1), 'fSRb7vyIP8rQpL0I47P3qUsEKX3', "Wade Wilson agrees to an experiment to cure his cancer. It leaves him scarred, impossible to kill and very talkative, and he goes after the man who did it."),
'apo': _t('X-Men: Apocalypse', 'May 27, 2016', 6.8, ('desert', '#7A5A9C', 1), '2mtQwJKVKQrZgTz49Dizb25eOQQ', "In 1983, the first mutant wakes up after thousands of years and decides to start the world over. Young Cyclops, Jean Grey, Storm and Nightcrawler step up."),
'lo': _t('Logan', 'Mar 3, 2017', 8.1, ('desert', '#A8743A', 1), 'fnbjcRDYn6YviCcePDnGdyAkYsB', "In 2029, a worn-out Logan is taking care of an ailing Professor X near the border. A girl with powers like his needs to get to safety."),
'dp2': _t('Deadpool 2', 'May 18, 2018', 7.6, ('comic', '#A83E52', 1), 'to0spRl1CMDvyUbOnbb4fTk3VAd', "Deadpool puts a team together to protect a young mutant from Cable, a soldier from the future. The credits scenes play around with time travel."),
'v1': _t('Venom', 'Oct 5, 2018', 6.6, ('void', '#4A5462', 1), '2uNW4WbgBXL25BAbXGLnLqX71Sw', "Reporter Eddie Brock gets an alien living inside him. The two of them argue a lot, but they make a good team against the company that brought it to Earth."),
'is': _t('Spider-Man: Into the Spider-Verse', 'Dec 14, 2018', 8.4, ('comic', '#C0397A', 0), 'iiZZdoQBEYBv6id8su7ImL0oCbD', "Teenager Miles Morales gets spider powers, then meets Spider-People from other universes. They need to get home, and he needs to believe in himself."),
'dph': _t('Dark Phoenix', 'Jun 7, 2019', 5.7, ('eclipse', '#B0582E', 1), 'kZv92eTc0Gg3mKxqjjDAM73z9cy', "A rescue in space leaves Jean Grey with a power she can't control. It breaks up the X-Men and is the last film with the First Class cast."),
'nm': _t('The New Mutants', 'Aug 28, 2020', 5.3, ('masks', '#4E6A6E', 1), 'xZNw9xxtwbEf25NYoz52KdbXHPM', "Five young mutants are kept in a hospital, and their worst fears start coming to life. It's a horror story that stands on its own."),
'v2': _t('Venom: Let There Be Carnage', 'Oct 1, 2021', 5.9, ('gears', '#A02E2E', 1), 'rjkmN1dniUHVYAtwuV3Tji7FsDO', "Eddie interviews a serial killer who ends up with a symbiote of his own, Carnage. The credits scene leads into No Way Home."),
'mo': _t('Morbius', 'Apr 1, 2022', 5.1, ('lights', '#3F7A78', 1), '6JjfSchsU6daXk2AKX8EEBjO3Fm', "Dr. Michael Morbius tries to cure his blood disease and becomes a kind of vampire. The credits scenes bring in the Vulture from Homecoming."),
'at': _t('Spider-Man: Across the Spider-Verse', 'Jun 2, 2023', 8.5, ('kaleido', '#5A4FC0', 0), '8Vt6mWEReuy4Of61Lnj5Xj704m8', "Miles joins Gwen and a society of Spider-People who guard the multiverse. When he's told what has to happen to him, he goes his own way. It ends on a cliffhanger."),
'v3': _t('Venom: The Last Dance', 'Oct 25, 2024', 6.0, ('sunhill', '#5A6E8A', 1), 'aosm8NMQ3UyoBVpSxyimorCQykC', "Eddie and Venom are on the run from the army and from hunters sent by the symbiotes' creator. It's the end of their story together."),
'by': _t('Spider-Man: Beyond the Spider-Verse', 'Jun 18, 2027', None, ('shards', '#B0398A', 0), 'jsMslDmt9Epo7Psq1JQph6Wukm3', "The end of Miles Morales's trilogy, and it isn't out yet. It picks up from the cliffhanger in Across the Spider-Verse.", tag='June 2027'),
}
MCU = ['hc', 'ffh', 'nwh', 'mom', 'mv', 'dw', 'bnd', 'dd', 'sw']      # shared with the MCU chart
TITLES |= {k: mcu.TITLES[k] for k in MCU}

# Left to right on the chart: (heading, titles stacked in that column). This is release order.
COLUMNS = [(y, t.split()) for y, t in (('2000', 'x1'), ('2002', 's1'), ('2003', 'x2'), ('2004', 's2'), ('2006', 'x3'), ('2007', 's3'), ('2009', 'wo'), ('2011', 'fc'), ('2012', 'a1'), ('2013', 'tw'),
    ('2014', 'dofp a2'), ('2016', 'dp1'), ('2016', 'apo'), ('2017', 'lo hc'), ('2018', 'dp2 v1'), ('2018', 'is'), ('2019', 'dph ffh'), ('2020', 'nm'), ('2021', 'v2'), ('2021', 'nwh'), ('2022', 'mom mo'),
    ('2023', 'mv at'), ('2024', 'dw v3'), ('2026', 'bnd'), ('2026', 'dd'), ('2027', 'by'), ('2027', 'sw'))]

# Rows, top to bottom: (name, titles, height of the row's middle on the chart).
_x = 'x1 x2 x3 wo fc tw dofp dp1 apo lo dp2 dph nm'.split()
TIERS = [('X-Men and Deadpool', _x, 660), ('The MCU', MCU, 1255), ('Spider-Man films', [n for n in TITLES if n not in _x + MCU], 1850)]

# The colored bar at the top: (name, note, color, titles).
GROUPS = [('The first films', '2000 to 2007', '#2F5F9E', 'x1 s1 x2 s2 x3 s3'.split()), ('Prequels and a new Spider-Man', '2009 to 2014', '#8E2F33', 'wo fc a1 tw a2 dofp'.split()),
    ('Deadpool, Venom and Miles Morales', '2016 to 2020', '#5B3FA0', 'dp1 apo lo hc dp2 v1 is dph ffh nm'.split()), ('The universes meet', '2021 on', '#0F6B66', 'v2 nwh mo mom at mv dw v3 bnd dd by sw'.split())]
GROUP_LABEL = {n: g[0] for g in GROUPS for n in g[3]}

# Storylines: key: (name, color, titles from left to right).
LINES = {k: (n, c, t.split()) for k, (n, c, t) in {
'MU': ('The multiverse story', '#FFFFFF', 'is nwh mom at dw dd sw'),
'XM': ('The original X-Men', '#4C86FF', 'x1 x2 x3 dofp mv dd'),
'WO': ('Wolverine', '#FFE45C', 'x1 x2 x3 wo fc tw dofp apo lo dw dd'),
'PX': ('Professor X and Magneto', '#BDA0FF', 'x1 x2 x3 fc tw dofp apo lo dph mom dd'),
'FC': ('The younger X-Men', '#1FD3A8', 'fc dofp apo dph'),
'DP': ('Deadpool', '#F0453E', 'wo dp1 dp2 dw dd'),
'TM': ("Tobey Maguire's Spider-Man", '#C6DC3E', 's1 s2 s3 nwh dd'),
'AG': ("Andrew Garfield's Spider-Man", '#5CD0F5', 'a1 a2 nwh'),
'TH': ("Tom Holland's Spider-Man", '#FF7F32', 'hc ffh nwh bnd sw'),
'VE': ('Venom and Morbius', '#A9B4C2', 'v1 v2 nwh mo v3'),
'MM': ('Miles Morales', '#E052E8', 'is at by'),
}.items()}
KEYS = dict(MU=['multiverse', 'doomsday'], TH=['spiderman'])      # a lit line stays lit on the MCU chart

# Shorter names for the labels on the lines.
SHORT = {'MU': 'The multiverse', 'XM': 'Original X-Men', 'PX': 'Prof. X and Magneto', 'FC': 'Younger X-Men', 'TM': 'Maguire', 'AG': 'Garfield', 'TH': 'Holland'}

# Main story titles: these get the yellow outline.
MAIN = 'x1 x2 x3 dofp lo dp1 dp2 s1 s2 s3 a1 a2 hc ffh nwh mom dw bnd dd sw'.split()

SIZES = {'mom': 16.9, 'v2': 16.9, 'at': 15.8, 'by': 16.9}      # smaller caption text for long titles
BREAKS = {'mom': mcu.BREAKS['mom'], 'dw': mcu.BREAKS['dw'], 'a2': 'The Amazing<br>Spider-Man 2', 'a1': 'The Amazing<br>Spider-Man'}      # titles that need a set line break

# Metacritic critic scores out of 100, December 2026.
METACRITIC = dict(x1=64, s1=73, x2=68, s2=83, x3=58, s3=59, wo=40, fc=65, a1=66, tw=61, a2=53, dofp=75, dp1=65, apo=52, lo=77, dp2=66, v1=35, dph=43, nm=43, v2=49, mo=35, at=86, v3=41, by=None) | {'is': 87} | {k: mcu.METACRITIC[k] for k in MCU}
