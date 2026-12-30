"""Story arcs and episode lists for the animated Star Wars shows.
Each show has its own chart: clone_wars.py, bad_batch.py and rebels.py. They pick arcs from here."""
import starwars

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
def _arc(show, title, eps, art, about): return dict(show=show, title=title, eps=sorted(_span(eps)), art=art, about=about, poster=None)
def _ext(key, about=None):            # films and series that already have a card on the main Star Wars chart
    t = starwars.TITLES[key]; return dict(show='ext', title=t['title'].split(': ', 1)[1] if t['title'].startswith('Episode') else t['title'], eps=[], art=t['art'], about=about or t['about'], poster=t['poster'], main=key)

# Major arcs in story order. The art value is (motif, color, figure).
MAJOR = {
'chr': _arc('tcw', 'Battle of Christophsis', '2x16 1x16', ('city', '#4F6F8F', 1), "The Clone Wars film picks up straight after these two. Anakin tries out a stealth ship to break a blockade, then Rex and Cody look for a traitor among their own men while Ventress waits. Watch them first, even though they aired later."),
'film': _ext('cwf', "Anakin is given a Padawan he didn't ask for: Ahsoka Tano. Her story starts here and runs through three animated shows and into live action."),
'malev': _arc('tcw', 'Hunt for the Malevolence', '1x2-4', ('planets', '#4A5F8F', 0), "The Jedi hunt General Grievous and his giant warship. It's the start of a chase that runs until Revenge of the Sith."),
'lair': _arc('tcw', 'The lair of Grievous', '1x6-7,10', ('columns', '#5F6F5A', 1), "Grievous gets hold of R2-D2 and his secrets, and Anakin and Ahsoka go to get him back. Then Kit Fisto walks into the general's own home."),
'dom': _arc('tcw', 'Domino Squad', '3x1 1x5 3x2', ('columns', '#5B7FA6', 1), "A struggling group of clone cadets has to become a team, then hold an outpost alone, then defend Kamino. It introduces Fives and Echo, who matter for years."),
'ryl': _arc('tcw', 'The battle for Ryloth', '3x3 1x19-21', ('mountain', '#B07A34', 1), "The Republic fights to free Ryloth. Freedom fighter Cham Syndulla joins in. His daughter Hera grows up to be one of the heroes of Rebels."),
'holo': _arc('tcw', 'The holocron heist', '2x1-3', ('shards', '#3F8FA8', 1), "Bounty hunter Cad Bane breaks into the Jedi Temple for Darth Sidious. What he steals puts Force-sensitive children in danger."),
'geo': _arc('tcw', 'Second Battle of Geonosis', '2x5-8', ('beams', '#B8643A', 1), "The Jedi return to Geonosis to destroy a droid factory. Ahsoka teams up with fellow Padawan Barriss Offee, and something nasty follows them home."),
'chase': _arc('tcw', 'Chasing Grievous', '2x9-10', ('storm', '#6A7A5A', 1), "The Jedi set a trap for Grievous and hunt him across Saleucami. Rex meets a clone who left the army to raise a family."),
'learn': _arc('tcw', 'Ahsoka on her own', '2x11 3x4,7', ('city', '#5F7F6A', 1), "Three stories where Ahsoka has to manage without Anakin: chasing a stolen lightsaber, finding two kidnapped girls, and protecting Padmé from a vision."),
'mandp': _arc('tcw', 'Satine and Mandalore', '2x12-14 3x5-6', ('dawn', '#3F7F9C', 1), "Obi-Wan protects Duchess Satine of Mandalore from Death Watch, warriors who want the old ways back. Later, she finds her own government rotting from inside."),
'boba': _arc('tcw', "Young Boba Fett's revenge", '2x20-22', ('wasteland', '#7A8A4C', 1), "Boba Fett, still a boy, goes after Mace Windu for killing his father. Bounty hunters Aurra Sing and Bossk help him."),
'ziro': _arc('tcw', 'Cad Bane and Ziro the Hutt', '3x8 1x22 3x9', ('city', '#7A4F9C', 1), "Cad Bane takes hostages at the Senate to free the crime lord Ziro. Then the hunt is on for what Ziro knows about the Hutt families."),
'night': _arc('tcw', 'The Nightsisters', '3x12-14', ('forest', '#8E3A3A', 1), "Betrayed by Count Dooku, Asajj Ventress goes home to the witches of Dathomir. Their plan for revenge creates Savage Opress, and hints that Maul is alive."),
'mortis': _arc('tcw', 'Mortis', '3x15-17', ('eclipse', '#4E7A8A', 1), "Anakin, Obi-Wan and Ahsoka are drawn to a world ruled by a family who are the Force itself. Rebels and Ahsoka both come back to it."),
'cit': _arc('tcw', 'The Citadel', '3x18-20', ('hex', '#A8623A', 1), "A strike team breaks into a prison built to hold Jedi. It's Captain Tarkin's first appearance, and it changes things for Domino Squad."),
'plost': _arc('tcw', 'Padawan Lost', '3x21-22', ('forest', '#4F7A4A', 1), "Ahsoka is taken to an island where captured Jedi children are hunted. She has to lead them with no lightsaber and no help on the way. Chewbacca makes an appearance."),
'shad': _arc('tcw', 'Grievous on Naboo', '4x4', ('canal', '#6A8A5A', 1), "Jar Jar stands in for a Gungan leader to stop a Separatist invasion, and General Grievous walks into a trap. The episode is called Shadow Warrior."),
'umb': _arc('tcw', 'Umbara', '4x7-10', ('void', '#3A5F9C', 1), "In the dark on Umbara, Rex and the 501st serve under a Jedi general who doesn't care how many of them die. They have to choose between orders and each other."),
'zyg': _arc('tcw', 'Slaves of Zygerria', '4x11-13', ('arena', '#A8703A', 1), "Anakin, Obi-Wan, Ahsoka and Rex go undercover to find a kidnapped colony. It hits close to home for Anakin."),
'lux': _arc('tcw', 'Ahsoka and Lux Bonteri', '3x10 4x14', ('stage', '#9C7A3A', 1), "Ahsoka makes a friend on the other side of the war. When she meets Lux again, he has gone to Death Watch for help, and she runs into Bo-Katan Kryze for the first time."),
'rako': _arc('tcw', 'Obi-Wan undercover', '4x15-18', ('masks', '#6B5F4A', 1), "Obi-Wan fakes his death and takes on the face of a criminal to stop a plot against the Chancellor. Cad Bane is on the crew."),
'maulret': _arc('tcw', "Maul's return", '4x19-22', ('storm', '#A02E2E', 1), "Dooku sends an army after the Nightsisters, and Ventress has to start over with a bounty crew led by young Boba Fett. Meanwhile, Savage Opress finds his lost brother, Maul, who wants revenge on Obi-Wan."),
'ond': _arc('tcw', 'Rebels of Onderon', '5x2-5', ('branches', '#4F8A4E', 1), "The Jedi secretly train rebels to free their planet. Saw and Steela Gerrera lead them, and Saw never stops fighting after this."),
'coll': _arc('tcw', 'Maul takes Mandalore', '5x1,14-16', ('fracture', '#B0402E', 1), "Maul unites crime families and Death Watch, then turns on Mandalore and its ruler. The Darksaber changes hands. It changes the lives of Obi-Wan, Satine and Bo-Katan Kryze."),
'gath': _arc('tcw', 'The younglings', '5x6-9', ('aurora', '#5F8FC0', 1), "Ahsoka guides six Jedi children as they find crystals for their first lightsabers. The droid Huyang teaches them, and he returns in Ahsoka."),
'dsq': _arc('tcw', 'D-Squad and Gregor', '5x10-13', ('comic', '#5F8FB0', 0), "R2-D2 joins a team of droids on a secret mission. They find Gregor, a clone commando who has forgotten who he is. He returns in The Bad Batch and Rebels."),
'trial': _arc('tcw', 'Ahsoka on trial', '5x17-20', ('stage', '#8A6A3A', 1), "After a bombing at the Jedi Temple, Ahsoka is blamed and goes on the run. Ventress is one of the few who helps. It ends with a choice that shapes the rest of her life."),
'fives': _arc('tcw', 'The clone conspiracy', '6x1-4', ('circuit', '#4A7F9C', 1), "A clone does something unthinkable in battle. Fives looks for the reason and gets close to the secret inside every clone."),
'yoda': _arc('tcw', "Yoda's journey", '6x10-13', ('ripples', '#4E8A6A', 1), "Yoda hears the voice of Qui-Gon Jinn and leaves to learn how a Jedi can live on after death. He also sees some of what is coming."),
'mart': _arc('tcw', 'Ahsoka and the Martez sisters', '7x5-8', ('road', '#6A7F9C', 1), "Away from the Jedi, Ahsoka lands in the lower levels of Coruscant with two sisters in trouble with the Pykes. Bo-Katan is watching."),
'bbarc': _arc('tcw', 'Meet the Bad Batch', '7x1-4', ('comic', '#9C4A3A', 1), "Rex suspects someone he lost is still alive. He gets help from Clone Force 99, a squad of unusual clones who go on to their own show."),
'siege': _arc('tcw', 'The Siege of Mandalore', '7x9-12', ('snow', '#4A6FA0', 1), "Ahsoka, Rex and Bo-Katan go after Maul on Mandalore. It runs at the same time as Revenge of the Sith, and brings the show's biggest stories together."),
'iii': _ext('iii'),
'tales': _ext('tales'),
'maul': _ext('maul'),
'bb1': _arc('bb', 'After Order 66', '1x1-3', ('rain', '#5A7F8F', 1), "The Bad Batch won't follow the new Empire and run with Omega, a young clone. They meet Saw Gerrera, and a young Padawan who grows up to be Kanan. One of the squad stays behind: Crosshair."),
'chip': _arc('bb', "The chips in the clones' heads", '1x7-8', ('circuit', '#5A7F9C', 1), "Captain Rex finds the squad and tells them why the clones turned on the Jedi. They have to get their own chips out before it happens to them. Then Crosshair tracks them down."),
'bbb': _arc('bb', 'The hunt for Omega', '1x4,9', ('desert', '#A8703A', 1), "Someone has put a price on Omega. Fennec Shand and Cad Bane are both after her, for different clients."),
'bbr': _arc('bb', 'Occupied Ryloth', '1x11-12', ('mountain', '#A05A34', 1), "The Empire settles in on Ryloth. A teenage Hera Syndulla gets her first taste of rebellion with her droid, Chopper."),
'kam': _arc('bb', 'The fall of Kamino', '1x14-16', ('ocean', '#3F6F86', 1), "The Empire starts replacing clones with recruits, and no longer needs the planet that made them. The squad rescues Gregor, then goes back to Kamino and faces Crosshair."),
'consp': _arc('bb', 'The clone conspiracy', '2x7-8', ('stage', '#7A8FA0', 1), "A clone tries to tell the Senate what really happened on Kamino. Rex and Senator Chuchi look for proof while the Empire decides what to do with its old soldiers."),
'cross': _arc('bb', 'Crosshair turns', '2x3,12', ('snow', '#7A8FA0', 1), "Crosshair stays loyal to the Empire. Then a mission with Commander Cody, and another at a frozen outpost, show him how it treats soldiers it no longer needs."),
'meta': _arc('bb', "Hemlock's experiments", '2x11', ('bubbles', '#6B4F86', 0), "The squad finds a wrecked ship and what it was carrying. It's the first look at Dr. Hemlock's work, and it ties back to the Zillo Beast."),
'pabu': _arc('bb', 'A home on Pabu', '2x13', ('ocean', '#3F9C9C', 1), "Phee shows the squad an island where refugees live in peace. For the first time, they could stop running."),
'tanA': _arc('bb', 'The road to Mount Tantiss', '2x14-16', ('gears', '#6B4F86', 1), "The trail of the missing clones leads to Dr. Hemlock and his secret lab. The squad's search for him runs into Saw Gerrera and costs them dearly."),
'esc': _arc('bb', 'Prisoners of Tantiss', '3x1-4', ('shards', '#8A3A4A', 1), "Omega and Crosshair are held at Mount Tantiss, where the Empire runs a cloning project it will do anything to protect. They plan a way out."),
'cx': _arc('bb', "Rex and the clone assassins", '3x5-7', ('storm', '#4F6F8F', 1), "Rex is hiding clones who left the Empire, and trained clone assassins are after them. Crosshair has to earn the squad's trust again."),
'hunt': _arc('bb', "Fennec Shand's price", '3x8', ('canal', '#8A6A3A', 1), "Hunter and Wrecker ask Fennec Shand for a lead and have to earn it by doing a job with her."),
'harb': _arc('bb', "Ventress and Omega's test", '3x9', ('grass', '#5F8A8F', 1), "Ventress turns up on Pabu to find out whether Omega is strong in the Force. The episode is short on answers, but it matters for both of them."),
'last': _arc('bb', 'The last stand at Tantiss', '3x10-15', ('burst', '#8A3A4A', 1), "The Empire comes for Omega again, and the squad goes to Mount Tantiss to end it. What happens there settles the fate of the clones still held inside."),
'solo': _ext('solo', "Han Solo's first big job is for the crime syndicate Crimson Dawn. The one who secretly runs it is a familiar face from The Clone Wars."),
'r1': _arc('reb', 'Ezra joins the Ghost', '1x1-2,5,10', ('planets', '#C8703A', 1), "Street thief Ezra Bridger falls in with the crew of the Ghost and finds out he can use the Force. Kanan, a Jedi in hiding, agrees to teach him."),
'par': _arc('reb', "Ezra's parents", '1x8-9 2x11', ('fracture', '#A86A4A', 1), "Ezra was seven when the Empire took his parents. An old family friend brings back that day. A season later, a vision sends him home to Lothal to find out what happened to them. It shapes the choice he has to make at the end of the show."),
'hope': _arc('reb', 'Vision of Hope', '1x12', ('tv', '#8A7A9C', 0), "Ezra has a vision about Senator Trayvis, the one voice speaking out against the Empire, and the crew sets out to meet him. It teaches Ezra that a vision can be true and still be read wrong, and leads into the end of the season."),
'call': _arc('reb', 'The Call of the purrgil', '2x15', ('planets', '#6A5FA8', 0), "Ezra connects with the purrgil, giant creatures that travel through hyperspace. The episode is called The Call. It looks like a side trip, but the finale and Ahsoka make little sense without it."),
'r1fin': _arc('reb', 'The rescue of Kanan', '1x13-15', ('burst', '#B0502E', 1), "Kanan is captured and Tarkin wants answers. The crew risks everything to get him back, and finally meets the secret agent called Fulcrum."),
'and': _ext('and', "Cassian Andor goes from thief to rebel. Saw Gerrera is here too, running his own hard-line fight, on the way to Rogue One."),
'sieL': _arc('reb', 'The siege of Lothal', '2x1-2', ('eclipse', '#7A3A3A', 1), "Darth Vader comes to Lothal and drives the crew off. When Ahsoka reaches out to him through the Force, she senses something she doesn't want to believe."),
'rclo': _arc('reb', 'Rex returns', '2x3-4 3x6', ('wasteland', '#A08A5C', 1), "Ahsoka sends the crew to find an old friend: Captain Rex, living quietly in the desert. Kanan has good reason not to trust clones. Later, they find a battle that never ended."),
'rryl': _arc('reb', "Hera goes home", '2x16 3x5', ('sunhill', '#B07A3A', 1), "Hera has to work with her father, Cham Syndulla, whose war for Ryloth never ended. Later, she comes up against Grand Admiral Thrawn in her own childhood home."),
'twi': _arc('reb', 'Twilight of the Apprentice', '2x5,10,18,21-22', ('columns', '#8E2F4A', 1), "With Inquisitors closing in, Ahsoka, Kanan and Ezra follow Yoda's advice to the Sith world of Malachor. They find Maul there, and Darth Vader is on his way."),
'conc': _arc('reb', 'Sabine and Fenn Rau', '2x13', ('planets', '#8A6A4A', 1), "The rebels need to pass through Mandalorian space, and Sabine Wren has to face a warrior of her own people. It opens her family's story."),
'dark': _arc('reb', 'Sabine and the Darksaber', '3x7,15-16', ('beams', '#3F7F9C', 1), "Sabine ends up with the Darksaber, the blade that Mandalore's leaders have carried. She has to decide whether to take it home."),
'hom': _arc('reb', 'Heroes of Mandalore', '4x1-2', ('storm', '#4F7F9C', 1), "Sabine goes back to free her father and face a weapon she designed. Bo-Katan Kryze joins the fight, which leads into The Mandalorian."),
'sun': _arc('reb', "Maul's last hunt", '3x3,11,20', ('desert', '#B8643A', 1), "Maul uses Ezra to find the answer to one question: where is Obi-Wan Kenobi? The trail leads to Tatooine, and to the end of a very old story."),
'thr': _arc('reb', 'Thrawn closes in', '3x1-2,10,17,21-22', ('hex', '#3A5F9C', 1), "Grand Admiral Thrawn studies the rebels instead of rushing them. Agent Kallus starts to question his side as Thrawn gets closer to their base."),
'gog': _arc('reb', 'Saw Gerrera on Geonosis', '3x12-13 4x3-4', ('circuit', '#8A7A3A', 1), "The crew helps Saw look into what the Empire did on Geonosis. He'll do things that the other rebels won't, and the clues point to the Death Star."),
'jn': _arc('reb', 'Jedi Night', '4x5-10', ('lights', '#C0703A', 1), "The crew returns to Lothal to stop Thrawn's new fighter. When Hera is captured, Kanan plans a rescue."),
'wbw': _arc('reb', 'A World Between Worlds', '4x11-13', ('void', '#5F6FB0', 1), "Following the Lothal wolves, Ezra finds a doorway in the Jedi Temple that leads outside time. The Emperor wants it, and an old friend is in reach."),
'fin': _arc('reb', 'The battle for Lothal', '4x14-15', ('dawn', '#C8803A', 1), "The crew makes its last stand to free Ezra's home from Thrawn. The final scene sets up the live-action show Ahsoka."),
'ro': _ext('ro', "Jyn Erso and Cassian Andor go after the plans for the Death Star. Jyn was raised by Saw Gerrera, and his long war ends here. Look out for the Ghost, too."),
'man': _ext('man', "Din Djarin's search for a home for Grogu brings in Bo-Katan Kryze, Ahsoka and Boba Fett. The Imperials who want Grogu are working on cloning."),
'bbf': _ext('bbf', "Boba Fett tries to rule Jabba's old territory with Fennec Shand. The second half turns into Din Djarin's story: the Darksaber, the fall of Mandalore and why he has to go there. Cad Bane and Ahsoka appear too."),
'man3': _ext('man3', "The end of the Mandalore and Darksaber story that began in The Clone Wars. Bo-Katan gets another chance to bring her people home. The Empire's cloning work continues, and Zeb from Rebels has a cameo."),
'aho': _ext('aho', "In many ways this is Rebels Season 5. Ahsoka, Sabine, Hera and Huyang look for Ezra and try to stop Thrawn's return. It also points back to Mortis."),
'mag': _ext('mag', "Din Djarin and Grogu work for the New Republic, with Zeb from Rebels in the mix. They're sent after Rotta the Hutt, the baby from The Clone Wars film."),
'tcw': _ext('tcw', "The Clone Wars comes first. It introduces the clones, Ahsoka, Mandalore's troubles and Maul's return. Click its poster on the chart for its own timeline."),
'bb': _ext('bb', "What happens to the clones after the war. Click its poster on the chart for its own timeline."),
'reb': _ext('reb', "Picks up Ahsoka, Maul, Rex, Saw Gerrera, Hera and Mandalore's story years later. Click its poster on the chart for its own timeline."),
'ix': _ext('ix', "An old enemy returns. The cloning experiments in The Bad Batch and The Mandalorian help explain how that was possible."),
}
# Stories that stand alone, in story order.
MINOR = {
'm2': _arc('tcw', 'Ambush', '1x1', ('forest', '#5F8A5A', 1), "Yoda and three clones take on a droid army to win over the king of Toydaria."),
'm5': _arc('tcw', 'Bombad Jedi', '1x8', ('forest', '#7A8A4C', 1), "Jar Jar Binks is mistaken for a Jedi while trying to save Padmé."),
'm6': _arc('tcw', 'Cloak of Darkness', '1x9', ('beams', '#5A5F9C', 1), "Ventress goes to free a captured Separatist leader from a Republic ship, and Ahsoka is one of the guards."),
'm8': _arc('tcw', 'Dooku captured', '1x11-12', ('road', '#8A7A4C', 1), "Pirate Hondo Ohnaka catches Count Dooku and tries to sell him. This is Hondo's first story."),
'm9': _arc('tcw', 'Crash on Maridun', '1x13-14', ('grass', '#8A9A4C', 1), "Stranded Jedi ask peaceful villagers for help and bring the war to their door."),
'm10': _arc('tcw', 'Trespass', '1x15', ('snow', '#6A8FB0', 1), "A peace talk on an ice world goes wrong when the locals' rights are ignored."),
'm11': _arc('tcw', 'Blue Shadow Virus', '1x17-18', ('bubbles', '#3F7FA8', 0), "A scientist brings back a deadly virus on Naboo, and the team is trapped with it."),
'm12': _arc('tcw', 'Bounty Hunters', '2x17', ('grass', '#A08A3A', 1), "Jedi and bounty hunters protect a farming village from Hondo's pirates, in the style of Seven Samurai."),
'zillo': _arc('tcw', 'The Zillo Beast', '2x18-19', ('arena', '#6E8A4E', 0), "A battle wakes a creature that nothing can hurt. Palpatine wants to know why, and that curiosity comes back in The Bad Batch."),
'm13': _arc('tcw', 'Clovis and the banks', '2x4 6x5-7', ('columns', '#8A6A9C', 1), "Padmé's old friend Rush Clovis returns twice, and it brings out the worst in Anakin."),
'm18': _arc('tcw', 'Votes and murder in the Senate', '3x11 2x15', ('stage', '#9C7A3A', 1), "Padmé tries to end the war with votes, and a senator is murdered."),
'm20': _arc('tcw', 'War on Mon Cala', '4x1-3', ('ocean', '#2F7F9C', 0), "A fight over who will be king turns into an underwater war."),
'm22': _arc('tcw', "R2-D2 and C-3PO's travels", '4x5-6', ('retro', '#B08A3A', 0), "The droids go on a mercy mission and end up on a string of strange worlds."),
'm25': _arc('tcw', 'The Disappeared', '6x8-9', ('branches', '#9C6A3A', 1), "Mace Windu and Jar Jar look into missing elders on Bardotta."),
'n1': _arc('bb', 'Jobs for Cid', '1x5-6,10,13 2x4', ('skyline', '#8A5A4A', 1), "The squad takes odd jobs to pay its debts: a baby rancor, a droid heist, a rescue, a spice raid and a race."),
'n2': _arc('bb', "Dooku's war chest", '2x1-2', ('mountain', '#7A6A8A', 1), "One big score could set the squad up for life, if they can lift it from under the Empire."),
'n3': _arc('bb', 'Entombed', '2x5', ('columns', '#6A7F5A', 1), "A treasure map leads to ancient ruins and something still working inside."),
'n4': _arc('bb', 'Tribe', '2x6', ('forest', '#3F7A5A', 1), "The squad helps Gungi, the Wookiee from the younglings arc, get home to Kashyyyk."),
'n5': _arc('bb', 'Stranded', '2x9-10', ('canal', '#A07A4C', 1), "Their ship is stolen in the desert. Tech opens up to Omega about change."),
'o1': _arc('reb', 'Droids in Distress', '1x3', ('retro', '#C08A3A', 0), "R2-D2 and C-3PO cross paths with the crew, and Zeb faces his people's past."),
'o2': _arc('reb', 'Fighter Flight', '1x4', ('aurora', '#C07A4A', 1), "Ezra and Zeb get on each other's nerves and steal a TIE fighter."),
'o3': _arc('reb', 'Undercover cadet', '1x6', ('hex', '#8A8A8A', 1), "Ezra goes undercover at the Imperial Academy."),
'o4': _arc('reb', 'Out of Darkness', '1x7', ('void', '#7A6A9C', 1), "Hera and Sabine are stranded with creatures that hate the light."),
'o6': _arc('reb', "Idiot's Array", '1x11', ('stage', '#A8803A', 1), "Lando Calrissian wins the crew's help in a card game."),
'o8': _arc('reb', 'Brothers of the Broken Horn', '2x6', ('road', '#9C7A4A', 1), "Ezra gets mixed up with the pirate Hondo Ohnaka."),
'o9': _arc('reb', 'Wings of the Master', '2x7', ('dawn', '#6A8FB0', 0), "Hera test-flies the first B-wing."),
'o10': _arc('reb', 'Blood Sisters', '2x8', ('fracture', '#9C4A6A', 1), "Sabine runs into Ketsu Onyo, an old friend who is now a bounty hunter."),
'o11': _arc('reb', 'Stealth Strike', '2x9', ('beams', '#6A7A8A', 1), "Kanan and Rex have to work together to rescue Ezra."),
'o12': _arc('reb', 'A Princess on Lothal', '2x12', ('grass', '#9CA86A', 1), "Young Princess Leia brings ships to the rebels under the Empire's nose."),
'o13': _arc('reb', "Zeb's people", '2x14,17', ('snow', '#8A7AB0', 1), "Zeb learns that his people may have a future, then gets stranded with Agent Kallus, which changes them both."),
'o15': _arc('reb', 'The Forgotten Droid', '2x19', ('retro', '#C0703A', 0), "Chopper goes looking for a new leg and makes a friend."),
'o16': _arc('reb', 'Chopper Base', '2x20', ('dunes', '#A0703A', 1), "The rebels set up a base, and giant spiders object."),
'o17': _arc('reb', 'Wedge Antilles defects', '3x4', ('aurora', '#5F7FB0', 1), "Sabine goes undercover to help Imperial pilots switch sides. One of them is Wedge."),
'o18': _arc('reb', 'Iron Squadron', '3x8', ('storm', '#7A8A9C', 1), "A stubborn young crew won't leave its home to the Empire."),
'o19': _arc('reb', 'The Wynkahthu Job', '3x9', ('eclipse', '#9C6A4A', 1), "Hondo talks the crew into salvaging a ship that is falling apart."),
'o20': _arc('reb', 'Warhead', '3x14', ('lights', '#A85A3A', 0), "A friendly droid turns out to be a walking bomb."),
'o21': _arc('reb', 'Secret Cargo', '3x18', ('burst', '#C09A4A', 1), "The crew escorts Mon Mothma, and the Rebel Alliance is born."),
'o22': _arc('reb', 'Double Agent Droid', '3x19', ('circuit', '#6A8F8F', 0), "Chopper is taken over by the Empire, and AP-5 saves the day."),
}
# One frame from each arc, from TVmaze (https://www.tvmaze.com/api allows linking to its images).
STILLS = {'dom': '348/871467', 'ryl': '348/871481', 'geo': '348/870003', 'mandp': '348/870010', 'boba': '348/870018', 'night': '203/508669', 'mortis': '203/508672', 'cit': '203/508675', 'umb': '203/508686', 'rako': '203/508696', 'maulret': '346/866171', 'ond': '34/85608', 'coll': '34/85620', 'trial': '34/85623', 'fives': '34/85596', 'yoda': '34/85595', 'mart': '247/619378', 'bbarc': '351/878514', 'siege': '252/631397', 'bb1': '447/1118478', 'bbb': '447/1118489', 'bbr': '447/1118492', 'kam': '447/1118495', 'consp': '446/1115074', 'tanA': '453/1133046', 'harb': '510/1276037', 'r1': '78/196239', 'r1fin': '78/196255', 'sieL': '25/63953', 'rclo': '25/63955', 'rryl': '45/113301', 'twi': '52/131859', 'thr': '78/196323', 'gog': '92/232374', 'dark': '95/237565', 'sun': '88/222157', 'jn': '148/372201', 'wbw': '149/374275', 'fin': '149/374302', 'malev': '348/871465', 'lair': '348/871472', 'holo': '347/869999', 'chase': '348/870007', 'learn': '348/870009', 'ziro': '348/871484', 'plost': '203/508678', 'shad': '203/508683', 'zyg': '203/508690', 'lux': '203/508694', 'gath': '34/85612', 'dsq': '34/85618', 'chip': '447/1118487', 'cross': '447/1118474', 'pabu': '452/1130888', 'esc': '505/1262812', 'cx': '507/1268439', 'hunt': '509/1273691', 'last': '511/1279846', 'meta': '449/1124533', 'conc': '42/105453', 'hom': '132/331743', 'chr': '348/871478', 'par': '78/196242', 'hope': '78/196252', 'call': '44/110699'}
for _k, _v in STILLS.items(): MAJOR[_k]['poster'] = 'https://static.tvmaze.com/uploads/images/original_untouched/%s.jpg' % _v
assert set(STILLS) == {k for k, t in MAJOR.items() if t['show'] != 'ext'}
TITLES = {**MAJOR, **MINOR}
for show, eps in EPISODES.items():        # every episode is on the chart exactly once
    used = [e for t in TITLES.values() if t['show'] == show for e in t['eps']]
    assert sorted(used) == sorted(eps), (show, sorted(set(eps) ^ set(used)), [e for e in used if used.count(e) > 1])


ROW, GAP = 480, 560        # distance between rows, and the middle of the first one
# The same storyline has the same key on every chart, so it stays lit when you move between them.
KEYS = dict(MS=['main'], AH=['ahsoka'], MA=['maul'], ML=['mandalore'], CL=['clones', 'rex'], RX=['rex', 'clones'], VE=['ventress'], SG=['saw'], CB=['bane'], BF=['boba'], GR=['grievous'], SY=['syndulla'], FO=['force'], CN=['cloning'], CR=['crosshair'], KJ=['kanan'], EZ=['ezra'], TH=['thrawn'])

def chart(show, before, after, rows, lines, labels, **page):
    """Everything build.py needs for one show's chart.
    Arcs run left to right by their first episode. Each one sits in the row whose story it is.
    `before` and `after` are columns of other films and series. A line's titles are sorted by column."""
    row = {n: q for q, (_, ids) in enumerate(rows) for n in ids.split()}
    lines = {k: (n, c, t.split()) for k, (n, c, t) in lines.items()}
    cols = [(h, c.split()) for h, c in before]; at = {n: i for i, (_, c) in enumerate(cols) for n in c}
    mine = sorted((n for n in row if MAJOR[n]['show'] == show and n not in at), key=lambda n: MAJOR[n]['eps'][0])
    first = i = len(cols); season = None
    for n in mine:
        s = MAJOR[n]['eps'][0][0]
        if s != season: i, season = len(cols), s
        clash = [at[k] for k in at if row[k] == row[n] or any(k in t and n in t for *_, t in lines.values())]
        i = at[n] = max([i] + [c+1 for c in clash])
        while len(cols) <= i: cols.append((f'Season {s}', []))
        cols[i][1].append(n)
    last = len(cols); cols += [(h, c.split()) for h, c in after]; at = {n: i for i, (_, c) in enumerate(cols) for n in c}
    lines = {k: (n, c, sorted(t, key=at.get)) for k, (n, c, t) in lines.items()}
    major = {n: MAJOR[n] for _, c in cols for n in c}; minor = dict(sorted(((k, t) for k, t in MINOR.items() if t['show'] == show), key=lambda x: x[1]['eps'][0]))
    lost = [k for k, t in MAJOR.items() if t['show'] == show and k not in major] + [n for n in major if n not in row or not any(n in t for *_, t in lines.values())]; assert not lost, lost
    for i, (_, c) in enumerate(cols): assert len({row[n] for n in c}) == len(c), ('two titles in one row', c)
    pick = lambda a, b: [n for _, c in cols[a:b] for n in c]
    groups = [g for g in (('Where it comes from', '', '#465566', pick(0, first)), (SHOWS[show][0], page['short_note'], SHOWS[show][1], pick(first, last)), ('Where the stories go next', '', '#0F6B66', pick(last, len(cols)))) if g[3]]
    tiers = [(n, ids.split(), GAP+q*ROW) for q, (n, ids) in enumerate(rows)]; bottom = tiers[-1][2]+136+98+50
    return dict(PAGE=dict(show=show, key='wide', step=16, gap=33, lead='MS', series='', count='Story', order='story', about='Star Wars', width=510*len(cols)+180, bottom=bottom, height=bottom+page.pop('extra'), **page), EPISODES=EPISODES, SHOWS=SHOWS, MAJOR=major, MINOR=minor,
        TITLES={**major, **minor}, COLUMNS=cols, GROUPS=groups, TIERS=tiers, LINES=lines, KEYS=KEYS, SHORT={k: v for k, v in labels.items() if k in lines}, MAIN=lines['MS'][2], SIZES={}, BREAKS={}, starwars=starwars)
