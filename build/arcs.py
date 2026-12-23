"""The Star Wars animated story arcs chart. Edit this file, then run: python3 build.py arcs"""
import starwars

PAGE = dict(file='star-wars-arcs.html', short='Animated arcs', title='Star Wars animated story arcs', h1='Star Wars animated, arc by arc', sub_x=1560,
    sub=['The Clone Wars, The Bad Batch and Rebels, grouped into story arcs in story order. Lines show which arcs carry on, and into which shows and films.',
         'Follow a color to follow that storyline. Click an arc for its episodes. Stories that stand alone are in the rows at the bottom.'],
    lead='AH', width=8900, height=2830, bottom=2060, key='wide', gap=33, dividers=True, series='Live-action or other series', count='Story', order='story', about='Star Wars',
    note=['Clone Wars arcs follow the official StarWars.com order.', 'An arc sits where most of its story happens, even if one episode is set earlier or later.', 'Unofficial fan-made chart. Arc artwork is original.'])

# ---- Every episode: show -> {(season, number): title}
def _eps(text): return {(int(s), i + 1): t for s, line in (l.split(': ', 1) for l in text.strip().split('\n')) for i, t in enumerate(line.split(' | '))}
EPISODES = {
'tcw': _eps('''1: Ambush | Rising Malevolence | Shadow of Malevolence | Destroy Malevolence | Rookies | Downfall of a Droid | Duel of the Droids | Bombad Jedi | Cloak of Darkness | Lair of Grievous | Dooku Captured | The Gungan General | Jedi Crash | Defenders of Peace | Trespass | The Hidden Enemy | Blue Shadow Virus | Mystery of a Thousand Moons | Storm Over Ryloth | Innocents of Ryloth | Liberty on Ryloth | Hostage Crisis
2: Holocron Heist | Cargo of Doom | Children of the Force | Senate Spy | Landing at Point Rain | Weapons Factory | Legacy of Terror | Brain Invaders | Grievous Intrigue | The Deserter | Lightsaber Lost | The Mandalore Plot | Voyage of Temptation | Duchess of Mandalore | Senate Murders | Cat and Mouse | Bounty Hunters | The Zillo Beast | The Zillo Beast Strikes Back | Death Trap | R2 Come Home | Lethal Trackdown
3: Clone Cadets | ARC Troopers | Supply Lines | Sphere of Influence | Corruption | The Academy | Assassin | Evil Plans | Hunt for Ziro | Heroes on Both Sides | Pursuit of Peace | Nightsisters | Monster | Witches of the Mist | Overlords | Altar of Mortis | Ghosts of Mortis | The Citadel | Counterattack | Citadel Rescue | Padawan Lost | Wookiee Hunt
4: Water War | Gungan Attack | Prisoners | Shadow Warrior | Mercy Mission | Nomad Droids | Darkness on Umbara | The General | Plan of Dissent | Carnage of Krell | Kidnapped | Slaves of the Republic | Escape from Kadavo | A Friend in Need | Deception | Friends and Enemies | The Box | Crisis on Naboo | Massacre | Bounty | Brothers | Revenge
5: Revival | A War on Two Fronts | Front Runners | The Soft War | Tipping Points | The Gathering | A Test of Strength | Bound for Rescue | A Necessary Bond | Secret Weapons | A Sunny Day in the Void | Missing in Action | Point of No Return | Eminence | Shades of Reason | The Lawless | Sabotage | The Jedi Who Knew Too Much | To Catch a Jedi | The Wrong Jedi
6: The Unknown | Conspiracy | Fugitive | Orders | An Old Friend | The Rise of Clovis | Crisis at the Heart | The Disappeared, Part I | The Disappeared, Part II | The Lost One | Voices | Destiny | Sacrifice
7: The Bad Batch | A Distant Echo | On the Wings of Keeradaks | Unfinished Business | Gone with a Trace | Deal No Deal | Dangerous Debt | Together Again | Old Friends Not Forgotten | The Phantom Apprentice | Shattered | Victory and Death'''),
'bb': _eps('''1: Aftermath | Cut and Run | Replacements | Cornered | Rampage | Decommissioned | Battle Scars | Reunion | Bounty Lost | Common Ground | Devil's Deal | Rescue on Ryloth | Infested | War-Mantle | Return to Kamino | Kamino Lost
2: Spoils of War | Ruins of War | The Solitary Clone | Faster | Entombed | Tribe | The Clone Conspiracy | Truth and Consequences | The Crossing | Retrieval | Metamorphosis | The Outpost | Pabu | Tipping Point | The Summit | Plan 99
3: Confined | Paths Unknown | Shadows of Tantiss | A Different Approach | The Return | Infiltration | Extraction | Bad Territory | The Harbinger | Identity Crisis | Point of No Return | Juggernaut | Into the Breach | Flash Strike | The Cavalry Has Arrived'''),
'reb': _eps('''1: Spark of Rebellion, Part 1 | Spark of Rebellion, Part 2 | Droids in Distress | Fighter Flight | Rise of the Old Masters | Breaking Ranks | Out of Darkness | Empire Day | Gathering Forces | Path of the Jedi | Idiot's Array | Vision of Hope | Call to Action | Rebel Resolve | Fire Across the Galaxy
2: The Siege of Lothal, Part 1 | The Siege of Lothal, Part 2 | The Lost Commanders | Relics of the Old Republic | Always Two There Are | Brothers of the Broken Horn | Wings of the Master | Blood Sisters | Stealth Strike | The Future of the Force | Legacy | A Princess on Lothal | The Protector of Concord Dawn | Legends of the Lasat | The Call | Homecoming | The Honorable Ones | Shroud of Darkness | The Forgotten Droid | The Mystery of Chopper Base | Twilight of the Apprentice, Part 1 | Twilight of the Apprentice, Part 2
3: Steps Into Shadow, Part 1 | Steps Into Shadow, Part 2 | The Holocrons of Fate | The Antilles Extraction | Hera's Heroes | The Last Battle | Imperial Super Commandos | Iron Squadron | The Wynkahthu Job | An Inside Man | Visions and Voices | Ghosts of Geonosis, Part 1 | Ghosts of Geonosis, Part 2 | Warhead | Trials of the Darksaber | Legacy of Mandalore | Through Imperial Eyes | Secret Cargo | Double Agent Droid | Twin Suns | Zero Hour, Part 1 | Zero Hour, Part 2
4: Heroes of Mandalore, Part 1 | Heroes of Mandalore, Part 2 | In the Name of the Rebellion, Part 1 | In the Name of the Rebellion, Part 2 | The Occupation | Flight of the Defender | Kindred | Crawler Commandeers | Rebel Assault | Jedi Night | Dume | Wolves and a Door | A World Between Worlds | A Fool's Hope | Family Reunion - and Farewell'''),
}
SHOWS = {'tcw': ('The Clone Wars', '#1F5FA8'), 'bb': ('The Bad Batch', '#A3352B'), 'reb': ('Rebels', '#A9560F'), 'ext': ('Other films and series', '#465566')}

def _span(text):                      # '5x1,14-16' -> [(5, 1), (5, 14), (5, 15), (5, 16)]
    out = []
    for part in text.split(' '):
        s, nums = part.split('x')
        for q in nums.split(','):
            a, _, b = q.partition('-'); out += [(int(s), e) for e in range(int(a), int(b or a) + 1)]
    return out
def _arc(show, title, eps, art, about): return dict(show=show, title=title, eps=_span(eps), art=art, about=about, poster=None)
def _ext(key, about=None):            # films and series that already have a card on the main Star Wars chart
    t = starwars.TITLES[key]; return dict(show='ext', title=t['title'].split(': ', 1)[1] if t['title'].startswith('Episode') else t['title'], eps=[], art=t['art'], about=about or t['about'], poster=t['poster'], main=key)

# Major arcs in story order. The art value is (motif, color, figure).
MAJOR = {
'film': _ext('cwf', "Anakin is given a Padawan he didn't ask for: Ahsoka Tano. Her story starts here and runs through three animated shows and into live action."),
'dom': _arc('tcw', 'Domino Squad', '3x1 1x5 3x2', ('columns', '#5B7FA6', 1), "A struggling group of clone cadets has to become a team, then hold an outpost alone, then defend Kamino. It introduces Fives and Echo, who matter for years."),
'ryl': _arc('tcw', 'The battle for Ryloth', '3x3 1x19-21', ('mountain', '#B07A34', 1), "The Republic fights to free Ryloth. Freedom fighter Cham Syndulla joins in. His daughter Hera grows up to be one of the heroes of Rebels."),
'holo': _arc('tcw', 'The holocron heist', '2x1-3', ('shards', '#3F8FA8', 1), "Bounty hunter Cad Bane breaks into the Jedi Temple for Darth Sidious. What he steals puts Force-sensitive children in danger."),
'zillo': _arc('tcw', 'The Zillo Beast', '2x18-19', ('arena', '#6E8A4E', 0), "A battle wakes a creature that nothing can hurt. Palpatine wants to know why, and that curiosity comes back in The Bad Batch."),
'geo': _arc('tcw', 'Second Battle of Geonosis', '2x5-8', ('beams', '#B8643A', 1), "The Jedi return to Geonosis to destroy a droid factory. Ahsoka teams up with fellow Padawan Barriss Offee, and something nasty follows them home."),
'mandp': _arc('tcw', 'The Mandalore plot', '2x12-14', ('dawn', '#3F7F9C', 1), "Obi-Wan protects Duchess Satine of Mandalore from Death Watch, warriors who want the old ways back. This is where Mandalore's modern story starts."),
'boba': _arc('tcw', "Young Boba Fett's revenge", '2x20-22', ('wasteland', '#7A8A4C', 1), "Boba Fett, still a boy, goes after Mace Windu for killing his father. Bounty hunters Aurra Sing and Bossk help him."),
'corr': _arc('tcw', 'Corruption on Mandalore', '3x5-6', ('skyline', '#5F8F9C', 1), "Satine's peaceful government is rotting from inside. Padmé and Ahsoka each help to find out who is behind it."),
'ziro': _arc('tcw', 'Cad Bane and Ziro the Hutt', '3x8 1x22 3x9', ('city', '#7A4F9C', 1), "Cad Bane takes hostages at the Senate to free the crime lord Ziro. Then the hunt is on for what Ziro knows about the Hutt families."),
'night': _arc('tcw', 'The Nightsisters', '3x12-14', ('forest', '#8E3A3A', 1), "Betrayed by Count Dooku, Asajj Ventress goes home to the witches of Dathomir. Their plan for revenge creates Savage Opress, and hints that Maul is alive."),
'mortis': _arc('tcw', 'Mortis', '3x15-17', ('eclipse', '#4E7A8A', 1), "Anakin, Obi-Wan and Ahsoka are drawn to a world ruled by a family who are the Force itself. Rebels and Ahsoka both come back to it."),
'cit': _arc('tcw', 'The Citadel', '3x18-20', ('hex', '#A8623A', 1), "A strike team breaks into a prison built to hold Jedi. It's Captain Tarkin's first appearance, and it changes things for Domino Squad."),
'umb': _arc('tcw', 'Umbara', '4x7-10', ('void', '#3A5F9C', 1), "In the dark on Umbara, Rex and the 501st serve under a Jedi general who doesn't care how many of them die. They have to choose between orders and each other."),
'rako': _arc('tcw', 'Obi-Wan undercover', '4x15-18', ('masks', '#6B5F4A', 1), "Obi-Wan fakes his death and takes on the face of a criminal to stop a plot against the Chancellor. Cad Bane is on the crew."),
'mass': _arc('tcw', "Ventress on her own", '4x19-20', ('dunes', '#A85A4A', 1), "Count Dooku sends an army after the Nightsisters. Ventress has to start over, and takes a job with a bounty crew led by young Boba Fett."),
'maulret': _arc('tcw', "Maul's return", '4x21-22', ('storm', '#A02E2E', 1), "Savage Opress finds his lost brother, Maul, and brings him back. Maul wants revenge on Obi-Wan, who gets help from Ventress."),
'ond': _arc('tcw', 'Rebels of Onderon', '5x2-5', ('branches', '#4F8A4E', 1), "The Jedi secretly train rebels to free their planet. Saw and Steela Gerrera lead them, and Saw never stops fighting after this."),
'gath': _arc('tcw', 'The younglings', '5x6-9', ('aurora', '#5F8FC0', 1), "Ahsoka guides six Jedi children as they find crystals for their first lightsabers. The droid Huyang teaches them, and he returns in Ahsoka."),
'coll': _arc('tcw', 'Maul takes Mandalore', '4x14 5x1,14-16', ('fracture', '#B0402E', 1), "Maul unites crime families and Death Watch, then turns on Mandalore. It changes the lives of Obi-Wan, Satine and Bo-Katan Kryze."),
'trial': _arc('tcw', 'Ahsoka on trial', '5x17-20', ('stage', '#8A6A3A', 1), "After a bombing at the Jedi Temple, Ahsoka is blamed and goes on the run. Ventress is one of the few who helps. It ends with a choice that shapes the rest of her life."),
'fives': _arc('tcw', 'The clone conspiracy', '6x1-4', ('circuit', '#4A7F9C', 1), "A clone does something unthinkable in battle. Fives looks for the reason and gets close to the secret inside every clone."),
'yoda': _arc('tcw', "Yoda's journey", '6x10-13', ('ripples', '#4E8A6A', 1), "Yoda hears the voice of Qui-Gon Jinn and leaves to learn how a Jedi can live on after death. He also sees some of what is coming."),
'mart': _arc('tcw', 'Ahsoka and the Martez sisters', '7x5-8', ('road', '#6A7F9C', 1), "Away from the Jedi, Ahsoka lands in the lower levels of Coruscant with two sisters in trouble with the Pykes. Bo-Katan is watching."),
'bbarc': _arc('tcw', 'Meet the Bad Batch', '7x1-4', ('comic', '#9C4A3A', 1), "Rex suspects someone he lost is still alive. He gets help from Clone Force 99, a squad of unusual clones who go on to their own show."),
'siege': _arc('tcw', 'The Siege of Mandalore', '7x9-12', ('snow', '#4A6FA0', 1), "Ahsoka, Rex and Bo-Katan go after Maul on Mandalore. It runs at the same time as Revenge of the Sith, and brings the show's biggest stories together."),
'iii': _ext('iii'),
'tales': _ext('tales'),
'bb1': _arc('bb', 'After Order 66', '1x1-3,7', ('rain', '#5A7F8F', 1), "The Bad Batch won't follow the new Empire and run with Omega, a young clone. They meet Saw Gerrera, a young Padawan who grows up to be Kanan, and Captain Rex."),
'maul': _ext('maul'),
'bbb': _arc('bb', 'The hunt for Omega', '1x4,8-9', ('desert', '#A8703A', 1), "Someone has put a price on Omega. Fennec Shand and Cad Bane are both after her, for different clients."),
'bbr': _arc('bb', 'Occupied Ryloth', '1x11-12', ('mountain', '#A05A34', 1), "The Empire settles in on Ryloth. A teenage Hera Syndulla gets her first taste of rebellion with her droid, Chopper."),
'kam': _arc('bb', 'The fall of Kamino', '1x14-16', ('ocean', '#3F6F86', 1), "The Empire no longer needs its clone army or the planet that made it. The squad goes back to Kamino one last time and faces Crosshair."),
'consp': _arc('bb', "Crosshair and the clones' fate", '2x3,7-8,12', ('snow', '#7A8FA0', 1), "Crosshair stays loyal to the Empire and sees what it does with soldiers it no longer needs. Rex and Echo look for proof of what happened on Kamino."),
'tanA': _arc('bb', 'The road to Mount Tantiss', '2x11,14-16', ('gears', '#6B4F86', 1), "The trail of missing clones leads to Dr. Hemlock and his secret lab. The squad's search for him goes through Saw Gerrera and costs them dearly."),
'harb': _arc('bb', "Ventress and Omega's test", '3x9', ('grass', '#5F8A8F', 1), "Ventress turns up on Pabu to find out whether Omega is strong in the Force. The episode is short on answers, but it matters for both of them."),
'tanB': _arc('bb', 'Escape from Tantiss', '3x1-7,10-15', ('shards', '#8A3A4A', 1), "Omega and Crosshair are held at Mount Tantiss, where the Empire is running a cloning project it will do anything to protect. The squad comes for them."),
'solo': _ext('solo', "Han Solo's first big job is for the crime syndicate Crimson Dawn. The one who secretly runs it is a familiar face from The Clone Wars."),
'r1': _arc('reb', 'Ezra joins the Ghost', '1x1-2,5,10', ('planets', '#C8703A', 1), "Street thief Ezra Bridger falls in with the crew of the Ghost and finds out he can use the Force. Kanan, a Jedi in hiding, agrees to teach him."),
'r1fin': _arc('reb', 'The rescue of Kanan', '1x13-15', ('burst', '#B0502E', 1), "Kanan is captured and Tarkin wants answers. The crew risks everything to get him back, and finally meets the secret agent called Fulcrum."),
'and': _ext('and', "Cassian Andor goes from thief to rebel. Saw Gerrera is here too, running his own hard-line fight, on the way to Rogue One."),
'sieL': _arc('reb', 'The siege of Lothal', '2x1-2', ('eclipse', '#7A3A3A', 1), "Darth Vader comes to Lothal and drives the crew off. When Ahsoka reaches out to him through the Force, she senses something she doesn't want to believe."),
'rclo': _arc('reb', 'Rex returns', '2x3-4 3x6', ('wasteland', '#A08A5C', 1), "Ahsoka sends the crew to find an old friend: Captain Rex, living quietly in the desert. Kanan has good reason not to trust clones. Later, they find a battle that never ended."),
'conc': _arc('reb', "Sabine and Concord Dawn", '2x13', ('planets', '#8A6A4A', 1), "The rebels need to pass Mandalorian space, and Sabine Wren has to face a warrior of her own people, Fenn Rau. It opens her family's story."),
'rryl': _arc('reb', "Hera goes home", '2x16 3x5', ('sunhill', '#B07A3A', 1), "Hera has to work with her father, Cham Syndulla, whose war for Ryloth never ended. Later, she comes up against Grand Admiral Thrawn in her own childhood home."),
'twi': _arc('reb', 'Twilight of the Apprentice', '2x5,10,18,21-22', ('columns', '#8E2F4A', 1), "With Inquisitors closing in, Ahsoka, Kanan and Ezra follow Yoda's advice to the Sith world of Malachor. They find Maul there, and Darth Vader is on his way."),
'dark': _arc('reb', "Sabine and the Darksaber", '3x7,15-16', ('beams', '#3F7F9C', 1), "Sabine ends up with the Darksaber, the blade that Mandalore's leaders have carried. She has to decide whether to take it home."),
'sun': _arc('reb', "Maul's last hunt", '3x3,11,20', ('desert', '#B8643A', 1), "Maul uses Ezra to find the answer to one question: where is Obi-Wan Kenobi? The trail leads to Tatooine, and to the end of a very old story."),
'thr': _arc('reb', 'Thrawn closes in', '3x1-2,10,17,21-22', ('hex', '#3A5F9C', 1), "Grand Admiral Thrawn studies the rebels instead of rushing them. Agent Kallus starts to question his side as Thrawn gets closer to their base."),
'gog': _arc('reb', 'Saw Gerrera and the secret weapon', '3x12-13 4x3-4', ('circuit', '#8A7A3A', 1), "The crew helps Saw look into what the Empire did on Geonosis. He'll do things that the other rebels won't, and the clues point to the Death Star."),
'hom': _arc('reb', 'Heroes of Mandalore', '4x1-2', ('storm', '#4F7F9C', 1), "Sabine goes back to free her father and face a weapon she designed. Bo-Katan Kryze joins the fight, which leads into The Mandalorian."),
'jn': _arc('reb', 'Jedi Night', '4x5-10', ('lights', '#C0703A', 1), "The crew returns to Lothal to stop Thrawn's new fighter. When Hera is captured, Kanan plans a rescue."),
'wbw': _arc('reb', 'A World Between Worlds', '4x11-13', ('void', '#5F6FB0', 1), "Following the Lothal wolves, Ezra finds a doorway in the Jedi Temple that leads outside time. The Emperor wants it, and an old friend is in reach."),
'fin': _arc('reb', 'The battle for Lothal', '4x14-15', ('dawn', '#C8803A', 1), "The crew makes its last stand to free Ezra's home from Thrawn. The final scene sets up the live-action show Ahsoka."),
'ro': _ext('ro', "Jyn Erso and Cassian Andor go after the plans for the Death Star. Jyn was raised by Saw Gerrera, and his long war ends here. Look out for the Ghost, too."),
'man': _ext('man', "Din Djarin's search for a home for Grogu brings in Bo-Katan Kryze, Ahsoka and Boba Fett. The Imperials who want Grogu are working on cloning."),
'bbf': _ext('bbf', "Boba Fett tries to rule Jabba's old territory with Fennec Shand. Cad Bane makes his live-action debut, and Ahsoka appears."),
'man3': _ext('man3', "Bo-Katan gets another chance to bring her people home to Mandalore. The Empire's cloning work continues, and Zeb from Rebels has a cameo."),
'aho': _ext('aho', "In many ways this is Rebels Season 5. Ahsoka, Sabine, Hera and Huyang look for Ezra and try to stop Thrawn's return. It also points back to Mortis."),
'mag': _ext('mag', "Din Djarin and Grogu work for the New Republic, with Zeb from Rebels in the mix. They're sent after Rotta the Hutt, the baby from The Clone Wars film."),
'ix': _ext('ix', "An old enemy returns. The cloning experiments in The Bad Batch and The Mandalorian help explain how that was possible."),
}
# Stories that stand alone, in story order.
MINOR = {
'm1': _arc('tcw', 'Battle of Christophsis', '2x16 1x16', ('city', '#4F6F8F', 1), "Two prequels to the Clone Wars film: Anakin tries out a stealth ship, and the clones find a traitor in their ranks."),
'm2': _arc('tcw', 'Ambush', '1x1', ('forest', '#5F8A5A', 1), "Yoda and three clones take on a droid army to win over the king of Toydaria."),
'm3': _arc('tcw', 'Hunt for the Malevolence', '1x2-4', ('planets', '#4A5F8F', 0), "The Jedi hunt General Grievous and his giant warship."),
'm4': _arc('tcw', 'R2-D2 goes missing', '1x6-7', ('retro', '#4A7FB0', 0), "Anakin loses R2-D2 in a battle and won't stop until he gets him back."),
'm5': _arc('tcw', 'Bombad Jedi', '1x8', ('forest', '#7A8A4C', 1), "Jar Jar Binks is mistaken for a Jedi while trying to save Padmé."),
'm6': _arc('tcw', 'Cloak of Darkness', '1x9', ('beams', '#5A5F9C', 1), "Ventress goes to free a captured Separatist leader from a Republic ship."),
'm7': _arc('tcw', 'Lair of Grievous', '1x10', ('columns', '#5F6F5A', 1), "Kit Fisto and his former student walk into the home of General Grievous."),
'm8': _arc('tcw', 'Dooku captured', '1x11-12', ('road', '#8A7A4C', 1), "Pirate Hondo Ohnaka catches Count Dooku and tries to sell him. This is Hondo's first story."),
'm9': _arc('tcw', 'Crash on Maridun', '1x13-14', ('grass', '#8A9A4C', 1), "Stranded Jedi ask peaceful villagers for help and bring the war to their door."),
'm10': _arc('tcw', 'Trespass', '1x15', ('snow', '#6A8FB0', 1), "A peace talk on an ice world goes wrong when the locals' rights are ignored."),
'm11': _arc('tcw', 'Blue Shadow Virus', '1x17-18', ('bubbles', '#3F7FA8', 0), "A scientist brings back a deadly virus on Naboo, and the team is trapped with it."),
'm12': _arc('tcw', 'Bounty Hunters', '2x17', ('grass', '#A08A3A', 1), "Jedi and bounty hunters protect a farming village from Hondo's pirates, in the style of Seven Samurai."),
'm13': _arc('tcw', 'Clovis and the banks', '2x4 6x5-7', ('columns', '#8A6A9C', 1), "Padmé's old friend Rush Clovis returns twice, and it brings out the worst in Anakin."),
'm14': _arc('tcw', 'Chasing Grievous', '2x9-10', ('storm', '#6A7A5A', 1), "The Jedi set a trap for Grievous. Rex meets a clone who left the army to raise a family."),
'm15': _arc('tcw', 'Lightsaber Lost', '2x11', ('city', '#5F7F6A', 1), "A pickpocket steals Ahsoka's lightsaber, and an elderly Jedi helps her get it back."),
'm16': _arc('tcw', 'Sphere of Influence', '3x4', ('aurora', '#5A7FA8', 1), "Ahsoka and Senator Chuchi look for the kidnapped daughters of an official."),
'm17': _arc('tcw', 'Assassin', '3x7', ('eclipse', '#6A5A9C', 1), "Ahsoka has visions of Padmé's death and tries to stop them from coming true."),
'm18': _arc('tcw', 'Peace talks in the Senate', '3x10-11 2x15', ('stage', '#9C7A3A', 1), "Padmé tries to end the war with votes. Ahsoka meets Lux Bonteri, and a senator is murdered."),
'm19': _arc('tcw', 'Padawan Lost', '3x21-22', ('forest', '#4F7A4A', 1), "Ahsoka is taken to an island where captured Jedi children are hunted. Chewbacca makes an appearance."),
'm20': _arc('tcw', 'War on Mon Cala', '4x1-3', ('ocean', '#2F7F9C', 0), "A fight over who will be king turns into an underwater war."),
'm21': _arc('tcw', 'Shadow Warrior', '4x4', ('canal', '#6A8A5A', 1), "Jar Jar stands in for a Gungan leader, and General Grievous walks into a trap."),
'm22': _arc('tcw', "R2-D2 and C-3PO's travels", '4x5-6', ('retro', '#B08A3A', 0), "The droids go on a mercy mission and end up on a string of strange worlds."),
'm23': _arc('tcw', 'Slaves of Zygerria', '4x11-13', ('arena', '#A8703A', 1), "Anakin, Obi-Wan, Ahsoka and Rex go undercover to find a kidnapped colony. It hits close to home for Anakin."),
'm24': _arc('tcw', 'D-Squad', '5x10-13', ('comic', '#5F8FB0', 0), "R2-D2 joins a team of droids on a secret mission. They meet Gregor, a clone with no memory, who returns in later shows."),
'm25': _arc('tcw', 'The Disappeared', '6x8-9', ('branches', '#9C6A3A', 1), "Mace Windu and Jar Jar look into missing elders on Bardotta."),
'n1': _arc('bb', 'Jobs for Cid', '1x5-6,10,13 2x4', ('skyline', '#8A5A4A', 1), "The squad takes odd jobs to pay its debts: a baby rancor, a droid heist, a rescue, a spice raid and a race."),
'n2': _arc('bb', "Dooku's war chest", '2x1-2', ('mountain', '#7A6A8A', 1), "One big score could set the squad up for life, if they can lift it from under the Empire."),
'n3': _arc('bb', 'Entombed', '2x5', ('columns', '#6A7F5A', 1), "A treasure map leads to ancient ruins and something still working inside."),
'n4': _arc('bb', 'Tribe', '2x6', ('forest', '#3F7A5A', 1), "The squad helps Gungi, the Wookiee from the younglings arc, get home to Kashyyyk."),
'n5': _arc('bb', 'Stranded', '2x9-10', ('canal', '#A07A4C', 1), "Their ship is stolen in the desert. Tech opens up to Omega about change."),
'n6': _arc('bb', 'Pabu', '2x13', ('ocean', '#3F9C9C', 1), "Phee shows the squad an island where refugees live in peace. It could be home."),
'n7': _arc('bb', 'Bad Territory', '3x8', ('canal', '#8A6A3A', 1), "Hunter and Wrecker ask Fennec Shand for help and have to earn it."),
'o1': _arc('reb', 'Droids in Distress', '1x3', ('retro', '#C08A3A', 0), "R2-D2 and C-3PO cross paths with the crew, and Zeb faces his people's past."),
'o2': _arc('reb', 'Fighter Flight', '1x4', ('aurora', '#C07A4A', 1), "Ezra and Zeb get on each other's nerves and steal a TIE fighter."),
'o3': _arc('reb', 'Undercover cadet', '1x6', ('hex', '#8A8A8A', 1), "Ezra goes undercover at the Imperial Academy."),
'o4': _arc('reb', 'Out of Darkness', '1x7', ('void', '#7A6A9C', 1), "Hera and Sabine are stranded with creatures that hate the light."),
'o5': _arc('reb', "Ezra's parents", '1x8-9 2x11', ('fracture', '#A86A4A', 1), "Ezra learns what happened to his parents, in two parts a season apart."),
'o6': _arc('reb', "Idiot's Array", '1x11', ('stage', '#A8803A', 1), "Lando Calrissian wins the crew's help in a card game."),
'o7': _arc('reb', 'Vision of Hope', '1x12', ('tv', '#8A7A9C', 0), "The crew tries to save a senator who speaks out against the Empire."),
'o8': _arc('reb', 'Brothers of the Broken Horn', '2x6', ('road', '#9C7A4A', 1), "Ezra gets mixed up with the pirate Hondo Ohnaka."),
'o9': _arc('reb', 'Wings of the Master', '2x7', ('dawn', '#6A8FB0', 0), "Hera test-flies the first B-wing."),
'o10': _arc('reb', 'Blood Sisters', '2x8', ('fracture', '#9C4A6A', 1), "Sabine runs into Ketsu Onyo, an old friend who is now a bounty hunter."),
'o11': _arc('reb', 'Stealth Strike', '2x9', ('beams', '#6A7A8A', 1), "Kanan and Rex have to work together to rescue Ezra."),
'o12': _arc('reb', 'A Princess on Lothal', '2x12', ('grass', '#9CA86A', 1), "Young Princess Leia brings ships to the rebels under the Empire's nose."),
'o13': _arc('reb', "Zeb's people", '2x14,17', ('snow', '#8A7AB0', 1), "Zeb learns that his people may have a future, then gets stranded with Agent Kallus, which changes them both."),
'o14': _arc('reb', 'The Call', '2x15', ('planets', '#6A5FA8', 0), "Ezra connects with the purrgil, whales that travel through space. They matter later."),
'o15': _arc('reb', 'The Forgotten Droid', '2x19', ('retro', '#C0703A', 0), "Chopper goes looking for a new leg and makes a friend."),
'o16': _arc('reb', 'Chopper Base', '2x20', ('dunes', '#A0703A', 1), "The rebels set up a base, and giant spiders object."),
'o17': _arc('reb', 'Wedge Antilles defects', '3x4', ('aurora', '#5F7FB0', 1), "Sabine goes undercover to help Imperial pilots switch sides. One of them is Wedge."),
'o18': _arc('reb', 'Iron Squadron', '3x8', ('storm', '#7A8A9C', 1), "A stubborn young crew won't leave its home to the Empire."),
'o19': _arc('reb', 'The Wynkahthu Job', '3x9', ('eclipse', '#9C6A4A', 1), "Hondo talks the crew into salvaging a ship that is falling apart."),
'o20': _arc('reb', 'Warhead', '3x14', ('lights', '#A85A3A', 0), "A friendly droid turns out to be a walking bomb."),
'o21': _arc('reb', 'Secret Cargo', '3x18', ('burst', '#C09A4A', 1), "The crew escorts Mon Mothma, and the Rebel Alliance is born."),
'o22': _arc('reb', 'Double Agent Droid', '3x19', ('circuit', '#6A8F8F', 0), "Chopper is taken over by the Empire, and AP-5 saves the day."),
}
TITLES = {**MAJOR, **MINOR}
for show, eps in EPISODES.items():        # every episode is on the chart exactly once
    used = [e for t in TITLES.values() if t['show'] == show for e in t['eps']]
    assert sorted(used) == sorted(eps), (show, sorted(set(eps) ^ set(used)), [e for e in used if used.count(e) > 1])

COLUMNS = [('22 to 19 BBY', c.split()) for c in ('film dom', 'ryl holo', 'zillo geo', 'mandp boba', 'corr ziro', 'night', 'mortis cit', 'umb rako', 'mass', 'maulret ond', 'gath coll', 'trial fives', 'yoda mart bbarc')] + \
    [('19 BBY', ['siege']), ('19 BBY', ['iii', 'tales'])] + [('19 to 18 BBY', c.split()) for c in ('bb1 maul', 'bbb bbr', 'kam', 'consp tanA', 'harb tanB')] + [('13 to 5 BBY', ['solo', 'r1'])] + \
    [('5 to 0 BBY', c.split()) for c in ('r1fin and', 'sieL rclo', 'conc rryl', 'twi', 'dark sun', 'thr gog', 'hom jn', 'wbw', 'fin ro')] + [('9 ABY and after', c.split()) for c in ('man', 'bbf', 'man3', 'aho', 'mag ix')]
_g = lambda a, b: [n for _, c in COLUMNS[a:b] for n in c]
GROUPS = [('The Clone Wars', 'the film and seven seasons', '#1F5FA8', _g(0, 14)), ('After Order 66', 'The Bad Batch and its neighbors', '#A3352B', _g(14, 20)),
    ('Rebels', 'the road to the Rebellion', '#A9560F', _g(20, 30)), ('After the Empire', 'live action', '#0F6B66', _g(30, 35))]
for q, show in enumerate(('tcw', 'bb', 'reb')): GROUPS[q][3].extend(n for n, t in MINOR.items() if t['show'] == show)

LINES = {k: (n, c, t.split()) for k, (n, c, t) in {
'AH': ('Ahsoka Tano', '#FFD27F', 'film geo mortis gath trial mart siege tales r1fin sieL twi wbw fin man bbf aho'),
'MA': ('Darth Maul', '#F0453E', 'night maulret coll siege maul solo twi sun'),
'ML': ('Mandalore', '#5CD0F5', 'mandp corr coll mart siege maul conc dark hom man bbf man3'),
'CL': ('Rex, Echo and the clones', '#4C86FF', 'dom cit umb fives bbarc siege iii bb1 bbb kam consp tanB rclo'),
'VE': ('Asajj Ventress', '#E052E8', 'night mass maulret trial tales harb'),
'SG': ('Saw Gerrera', '#C08048', 'ond bb1 tanA and gog ro'),
'BH': ('Cad Bane and Boba Fett', '#C6DC3E', 'holo boba ziro rako mass tales bbb man bbf'),
'SY': ('Hera and the Syndullas', '#45B845', 'ryl bbr rryl jn aho'),
'FO': ('Mortis and the Force', '#F2EBDD', 'mortis yoda twi wbw aho'),
'GH': ('Ezra, Kanan and the Ghost', '#FF7F32', 'bb1 r1 r1fin sieL twi thr jn wbw fin man3 aho mag'),
'CN': ('The cloning program', '#8F68F5', 'zillo kam tanA tanB man man3 ix'),
}.items()}
SHORT = {'CL': 'Rex and the clones', 'BH': 'Bane and Boba Fett', 'SY': 'The Syndullas', 'GH': 'The Ghost crew'}
# The arcs you need for the stories that carry on: these get the yellow outline.
MAIN = 'film mandp night mortis maulret coll trial fives yoda mart siege iii bb1 kam tanA tanB maul r1 r1fin sieL twi dark sun thr hom jn wbw fin aho'.split()
SIZES = {}
BREAKS = {}
