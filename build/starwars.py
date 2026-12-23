"""The Star Wars chart. Edit this file, then run: python3 build.py starwars"""

PAGE = dict(file='star-wars.html', short='Star Wars', title='Star Wars storyline map', h1='Star Wars, story by story', sub_x=1290,
    sub=['Every canon film and the main series, in story order and split by era. Series, saga films and spin-offs each have their own row.',
         'Follow a color to follow that storyline. Click a poster for its story and watch order.'],
    lead='SK', height=2330, step=20, gap=46, key='wide', series='Series', count='Star Wars story', order='story', about='Star Wars',
    note=['IMDb: user ratings from 2025 and 2026. Metacritic: critic scores out of 100.',
          'Dates use BBY and ABY: years before and after A New Hope.', 'Unofficial fan-made chart.'])

def _t(title, kind, released, rating, art, poster, about): return dict(title=title, kind=kind, released=released, rating=rating, art=art, poster='/' + poster + '.jpg', about=about)

# Listed in story order. The art value is (motif, color, figure) for the minimalist poster.
TITLES = {
'aco': _t('The Acolyte', 'series', 'Jun 4, 2024', 4.3, ('forest', '#4E7A5A', 1), 'bnVL7o0r7rnOIFZMHr6eoDigpON', "A century before the Skywalker saga, someone is killing Jedi. Master Sol's investigation leads to his former student and a secret from both their pasts."),
'i': _t('Episode I: The Phantom Menace', 'film', 'May 19, 1999', 6.5, ('arena', '#B8843A', 1), '6wkfovpn7Eq8dYNKaG5PY3q2oq6', "Two Jedi protect Queen Amidala from an invasion and find Anakin Skywalker, a boy strong in the Force. The Sith, long thought gone, show themselves."),
'ii': _t('Episode II: Attack of the Clones', 'film', 'May 16, 2002', 6.6, ('rain', '#4A6FA8', 1), 'oZNPzxqM2s5DyVWab09NTQScDQt', "Anakin guards Padmé Amidala while Obi-Wan follows an assassin to a secret clone army. The Clone Wars begin."),
'cwf': _t('The Clone Wars (film)', 'film', 'Aug 15, 2008', 6.0, ('split', '#A85A3A', 0), 'iJQfixW818LUdSXlCDL3JZm0S0g', "Anakin gets a Padawan he didn't ask for, Ahsoka Tano. Their first mission is to rescue Jabba the Hutt's son. This film launches the series."),
'tcw': _t('The Clone Wars (series)', 'series', '2008 to 2020', 8.5, ('planets', '#3E6FA0', 1), 'e1nWfnnCVqxS2LeTO3dwGyAsG2V', "Anakin, Obi-Wan, Ahsoka and the clone troopers fight across the galaxy. The show fills in the war, and its last four episodes happen during Revenge of the Sith."),
'iii': _t('Episode III: Revenge of the Sith', 'film', 'May 19, 2005', 7.7, ('storm', '#A83A2A', 1), 'xfSAoBEm9MNBjmlNcDYLvLSMlnq', "As the war ends, Chancellor Palpatine plays on Anakin's fear of losing Padmé. The Republic, the Jedi and a friendship all fall together."),
'tales': _t('Tales of the Jedi, Empire and Underworld', 'series', '2022 to 2025', 7.1, ('branches', '#5F8A8F', 1), 'k3nWQb0E8mLSR8acSkJP78VRVMv', "Three sets of six shorts that jump around the timeline. Jedi follows Ahsoka and Count Dooku. Empire follows Morgan Elsbeth and Barriss Offee. Underworld follows Asajj Ventress and Cad Bane. The IMDb rating is the middle score of the three."),
'bb': _t('The Bad Batch', 'series', '2021 to 2024', 7.8, ('ocean', '#4F7A86', 1), '5mHus672nuinyaE0FtqvD0AddcY', "When the war ends, a squad of unusual clones refuses to fall in line with the new Empire. They go on the run with Omega, a young clone who changes everything."),
'maul': _t('Maul: Shadow Lord', 'series', 'Apr 6, 2026', 8.5, ('eclipse', '#A02E2E', 1), 'fTfLd3s9yBNOzbFHD2aXvwEs93H', "Soon after the Clone Wars, Maul rebuilds his criminal empire on a planet the Empire hasn't reached. A young Jedi on the run could be his new apprentice."),
'solo': _t('Solo: A Star Wars Story', 'film', 'May 25, 2018', 6.9, ('road', '#B07A34', 1), '4oD6VEccFkorEBTEDXtpLAaz0Rl', "Young Han Solo joins a crew of thieves, meets Chewbacca and Lando Calrissian, and takes a job that puts him in debt to a crime syndicate."),
'obi': _t('Obi-Wan Kenobi', 'series', 'May 27, 2022', 7.0, ('dunes', '#B0894E', 1), 'qJRB789ceLryrLvOKrZqLKr2CGf', "Ten years after losing Anakin, Obi-Wan is hiding on Tatooine and watching over Luke. A kidnapping draws him out, and Darth Vader finds out he's alive."),
'and': _t('Andor', 'series', '2022 to 2025', 8.6, ('gears', '#B5613A', 1), 'khZqmwHQicTYoS7Flreb9EddFZC', "Cassian Andor starts as a thief who wants to be left alone. Over five years, he becomes a rebel willing to give everything. It leads straight into Rogue One."),
'reb': _t('Rebels', 'series', '2014 to 2018', 8.1, ('aurora', '#C8703A', 1), 'eLrScs6Bs26JMcS8hiZhf7YRROr', "Street thief Ezra Bridger joins the crew of the Ghost and learns the ways of the Force from Kanan, a Jedi in hiding. Their small cell becomes part of something much bigger."),
'ro': _t('Rogue One: A Star Wars Story', 'film', 'Dec 16, 2016', 7.8, ('beams', '#3F7F8F', 1), 'i0yw1mFbB7sNGHCs7EXZPzFkdA1', "Jyn Erso and Cassian Andor lead a desperate mission to steal the plans for the Death Star. It ends right where A New Hope begins."),
'iv': _t('Episode IV: A New Hope', 'film', 'May 25, 1977', 8.6, ('sunhill', '#C98A3A', 1), '6FfCtAuVAW8XJjZ7eWeLibRLWTw', "Farm boy Luke Skywalker finds a message from Princess Leia. With Obi-Wan Kenobi and Han Solo, he sets out to rescue her and face the Empire's new weapon."),
'v': _t('Episode V: The Empire Strikes Back', 'film', 'May 21, 1980', 8.7, ('snow', '#5B86B0', 1), 'nNAeTmF4CtdSgMDplXTDPOpYzsX', "The Empire scatters the Rebels. Luke trains with Yoda while Han and Leia run from Darth Vader, who has a trap waiting for all of them."),
'vi': _t('Episode VI: Return of the Jedi', 'film', 'May 25, 1983', 8.3, ('forest', '#3F8A4E', 1), 'jQYlydvHm3kUix1f8prMucrplhm', "Luke and his friends rescue Han from Jabba the Hutt, then the Rebels attack a second Death Star. Luke believes there is still good in his father."),
'man': _t('The Mandalorian Seasons 1 and 2', 'series', '2019 to 2020', 8.6, ('wasteland', '#8C7A5C', 1), 'sWgBv7LV2PRoQgkxwlibdGXKz1S', "Bounty hunter Din Djarin breaks the rules of his guild to protect Grogu, a child strong in the Force. He looks for the child's people and meets Ahsoka and Bo-Katan."),
'bbf': _t('The Book of Boba Fett', 'series', 'Dec 29, 2021', 7.1, ('desert', '#A8623A', 1), 'gNbdjDi1HamTCrfvM9JeA94bNi2', "Boba Fett takes over Jabba the Hutt's territory with Fennec Shand. Its last three episodes continue The Mandalorian, so watch it before Season 3."),
'man3': _t('The Mandalorian Season 3', 'series', 'Mar 1, 2023', 8.6, ('shards', '#5F8F9C', 1), 'eU1i6eHXlzMOlEq0ku1Rzq7Y4wA', "Din Djarin goes to the ruins of Mandalore to be forgiven for breaking his creed. Bo-Katan Kryze gets another chance to unite their people."),
'aho': _t('Ahsoka', 'series', 'Aug 22, 2023', 7.4, ('ripples', '#A8B0BC', 1), 'eiJeWeCAEZAmRppnXHiTWDcCd3Q', "Ahsoka Tano and Sabine Wren race to stop the return of Grand Admiral Thrawn and to find their lost friend Ezra. It continues Rebels. Season 2 is due January 20, 2027."),
'sc': _t('Skeleton Crew', 'series', 'Dec 2, 2024', 7.0, ('retro', '#3F8FA8', 0), 'srQbJhLRKoAwRrNN5ga7webPHbC', "Four kids find an old starship buried near home and get lost in the galaxy. Getting back means trusting a man who may or may not be a Jedi."),
'mag': _t('The Mandalorian and Grogu', 'film', 'May 22, 2026', 6.7, ('arena', '#6E8A4E', 1), 'uwMKWjcNID0D9jjplsjkQS2OrB4', "Working for the New Republic, Din Djarin and Grogu are sent to rescue Rotta the Hutt, Jabba's son, in exchange for information about an Imperial warlord."),
'res': _t('Resistance', 'series', '2018 to 2020', 5.3, ('comic', '#C05A3A', 1), 'xul6SG8rar3wkHPY8YusUtxcdlZ', "Pilot Kazuda Xiono goes undercover at a refueling station to spy on the First Order. It starts before The Force Awakens and runs past The Last Jedi."),
'vii': _t('Episode VII: The Force Awakens', 'film', 'Dec 18, 2015', 7.7, ('burst', '#B0622E', 1), 'wqnLdwVXoBjKibFRR5U3y0aDUhs', "Thirty years on, Luke Skywalker is missing and the First Order is rising. A scavenger called Rey and a runaway stormtrooper are pulled into the search for him."),
'viii': _t('Episode VIII: The Last Jedi', 'film', 'Dec 15, 2017', 6.8, ('fracture', '#A8322E', 1), 'kOVEVeg59E0wsnXmF9nrh6OmWII', "Rey finds Luke, who wants nothing more to do with the Jedi. The Resistance runs for its life, and Rey and Kylo Ren find they have a connection."),
'ix': _t('Episode IX: The Rise of Skywalker', 'film', 'Dec 20, 2019', 6.3, ('dawn', '#4A5F9C', 1), 'db32LaOibwEliAmSL2jjDF6oDdj', "An old enemy returns, and the Resistance makes its last stand. Rey learns where she comes from and has to choose who she wants to be."),
}

# Left to right on the chart: (heading, titles stacked in that column). This is story order.
COLUMNS = [('132 BBY', ['aco']), ('32 BBY', ['i']), ('22 BBY', ['ii']), ('22 BBY', ['cwf']), ('22 to 19 BBY', ['tcw']), ('19 BBY', ['iii']),
    ('Many years', ['tales']), ('19 BBY', ['bb']), ('About 18 BBY', ['maul']), ('13 to 9 BBY', ['solo', 'obi']), ('5 to 0 BBY', ['and']), ('5 to 0 BBY', ['reb']),
    ('0 BBY', ['ro']), ('0 BBY', ['iv']), ('3 ABY', ['v']), ('4 ABY', ['vi']), ('9 ABY', ['man']), ('9 ABY', ['bbf']), ('After 9 ABY', ['man3']), ('After 9 ABY', ['aho']),
    ('After 9 ABY', ['sc']), ('After 9 ABY', ['mag']), ('34 ABY', ['res', 'vii']), ('34 ABY', ['viii']), ('35 ABY', ['ix'])]

# Rows, top to bottom: (name, titles, height of the row's middle on the chart).
TIERS = [('TV series', [n for n, t in TITLES.items() if t['kind'] == 'series'], 660),
    ('Skywalker saga', 'i ii iii iv v vi vii viii ix'.split(), 1215),
    ('Spin-off films', ['cwf', 'solo', 'ro', 'mag'], 1755)]

# The colored bar at the top: (name, note, color, titles).
GROUPS = [('High Republic', '', '#8A6A1F', ['aco']), ('Fall of the Jedi', 'the prequels and the Clone Wars', '#2F5F9E', ['i', 'ii', 'cwf', 'tcw', 'iii']),
    ('Reign of the Empire', 'the dark years', '#8E2F33', ['tales', 'bb', 'maul', 'solo', 'obi']), ('Age of Rebellion', 'the original trilogy', '#A3521F', ['and', 'reb', 'ro', 'iv', 'v', 'vi']),
    ('The New Republic', 'the Mandalorian era', '#0F6B66', ['man', 'bbf', 'man3', 'aho', 'sc', 'mag']), ('Rise of the First Order', 'the sequels', '#5B3FA0', ['res', 'vii', 'viii', 'ix'])]
GROUP_LABEL = {n: g[0] for g in GROUPS for n in g[3]}

# Storylines: key: (name, color, titles from left to right).
LINES = {k: (n, c, t.split()) for k, (n, c, t) in {
'SK': ('Skywalker saga', '#FFFFFF', 'i ii iii iv v vi vii viii ix'),
'AN': ('Anakin and Darth Vader', '#F0453E', 'i ii cwf tcw iii maul obi reb ro iv v vi aho'),
'CW': ('The Clone Wars (the war)', '#5CD0F5', 'ii cwf tcw iii'),
'CL': ('Clone Wars show legacy', '#A9B4C2', 'cwf tcw tales bb maul reb man bbf aho mag'),
'AH': ('Ahsoka Tano', '#FFD27F', 'cwf tcw tales reb man bbf aho'),
'MA': ('Darth Maul', '#FF7F32', 'i tcw maul solo reb'),
'SI': ('The Sith', '#E052E8', 'aco i ii tcw iii tales maul reb iv v vi ix'),
'RE': ('The Rebellion', '#E8A90C', 'and reb ro iv v vi'),
'RL': ('Rebels legacy', '#8F68F5', 'reb ro man3 aho mag'),
'MD': ('The Mandalorian era', '#1FD3A8', 'man bbf man3 aho sc mag'),
'ML': ('Legacy of Mandalore', '#7C97BC', 'tcw reb man bbf man3'),
}.items()}

# Shorter names for the labels on the lines.
SHORT = {'AN': 'Anakin and Vader', 'CW': 'The Clone Wars', 'CL': 'Clone Wars legacy', 'MD': 'Mandalorian era'}

# Main story titles: these get the yellow outline.
MAIN = 'i ii tcw iii obi and reb ro iv v vi vii viii ix'.split()

# Smaller caption text for long titles.
SIZES = {'tales': 16.4, 'i': 17.2, 'v': 16.4, 'ix': 16.4, 'iii': 17.6, 'vii': 17.6}

# Titles that need a set line break.
BREAKS = {'cwf': 'The Clone Wars<br>(film)', 'tcw': 'The Clone Wars<br>(series)', 'man': 'The Mandalorian<br>Seasons 1 and 2', 'man3': 'The Mandalorian<br>Season 3', 'bbf': 'The Book of<br>Boba Fett', 'tales': 'Tales of the Jedi,<br>Empire, Underworld', 'mag': 'The Mandalorian<br>and Grogu', 'solo': 'Solo: A<br>Star Wars Story', 'ro': 'Rogue One: A<br>Star Wars Story', 'v': 'Episode V: The<br>Empire Strikes Back'}

# Metacritic critic scores out of 100, December 2026. Text is used where only some seasons, or several, have a score.
METACRITIC = {'aco': 67,
 'i': 51,
 'ii': 54,
 'cwf': 35,
 'tcw': 'Season 1: 64',
 'iii': 68,
 'tales': 'Jedi: 78, Empire: 76, Underworld: 70',
 'bb': 'Season 1: 67, Season 3: 68',
 'maul': 75,
 'solo': 62,
 'obi': 73,
 'reb': 'Season 1: 78',
 'ro': 65,
 'iv': 90,
 'v': 82,
 'vi': 58,
 'man': 'Season 1: 70, Season 2: 76',
 'bbf': 59,
 'man3': 70,
 'aho': 68,
 'sc': 72,
 'mag': 53,
 'res': None,
 'vii': 80,
 'viii': 84,
 'ix': 53,
 'and': 'Season 1: 74, Season 2: 92'}

# Series that have their own story arcs chart: title -> where that chart opens
ARCS = {'cwf': 'tcw', 'tcw': 'tcw', 'bb': 'bb', 'reb': 'reb'}
