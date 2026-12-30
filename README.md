# Story maps

Interactive charts of the Marvel Cinematic Universe, the X-Men and Spider-Man multiverse, Star Wars, Nintendo's game series, and Disney and Pixar's film series. Every title is linked to the storylines or series that run through it.

- `index.html`: the MCU. 55 films and series in release order, 23 storylines. Lines are dashed where they may carry on into *Avengers: Secret Wars*, which isn't confirmed.
- `marvel-multiverse.html`: how the X-Men, Deadpool and Spider-Man films from outside the MCU lead into *No Way Home*, *Deadpool & Wolverine* and *Avengers: Doomsday*. 26 films, 9 storylines. The two X-Men casts have a row each and join at *Days of Future Past*. Films are in release order, except *Logan*, which is set last.
- `star-wars.html`: Star Wars. 26 films and series in story order, split by era, with series on one row and every film on the other. 11 storylines.
- `star-wars-clone-wars.html`, `star-wars-bad-batch.html`, `star-wars-rebels.html`: one timeline per animated show, by story arc, with the films and shows each story continues in. Columns are seasons, rows are kinds of story, and the white line is the main story. A storyline you have lit stays lit when you move to another show. Click the show's poster on the Star Wars chart to open it.
- `nintendo.html`: Nintendo's biggest series, one row each, by year. 157 games. Lines show where a series branches off (Donkey Kong into Mario, Mario into Yoshi, Wario, Mario Kart and the 3D games) and meet at every *Super Smash Bros.* game.
- `zelda-timeline.html`: *The Legend of Zelda* in Nintendo's official story order, with the three timelines that split at *Ocarina of Time*, and its 2026 remake below it. Open it from any Zelda game on the Nintendo chart.
- `disney.html`: 65 Disney and Pixar film series with two or more films, 190 films in all, including remakes and straight-to-video sequels.

## Use it

Download the files and open `index.html` in a browser. Nothing needs installing.

- **Category** opens a list of every chart, grouped by Marvel, Star Wars, Nintendo, and Disney and Pixar.
- **Hover over a line** to light up only the titles on it. Click to keep it lit.
- **Read the story**: when a storyline is lit, a panel shows what it's about. Open it for a short summary and its stops in order, or minimize it to one line.
- **See all in order**: the same panel opens a full screen of that storyline's posters, back to back and numbered. Switch between story and release order where they differ, tap a poster for its details, and **Back to chart** or Escape goes back.
- **Zoom** by pinching, with the slider, or with Ctrl and scroll on a PC. **Fit** goes back to the starting size.
- **Click a poster** for a bigger poster, a short description and the storylines it belongs to. Pick a storyline to see everything on it as a numbered row, in story or release order.
- On the Star Wars chart, the posters of *The Clone Wars*, *The Bad Batch* and *Rebels* open that show's own timeline. Click the name or rating under them for the pop-up. **Star Wars timeline** or Escape goes back to where you were.
- **Storyline** (or **Series**) opens a list of every line on the chart. Pick one to light it up and go to it, or press × to clear it. Long lists have a search box.
- On a phone, you can also tap near a line on the chart. If several lines are close together, it asks which one you mean.
- On a phone, **Options** hides or shows the buttons below.
- **Main story** lights up the titles you need for the central plot.
- **IMDb colors** and **Metacritic colors** each turn that rating's colors on or off. Metacritic uses its own ranges: 61 and up is green, 40 to 60 is yellow, 39 and under is red.
- **Simple posters** swaps the real posters for simple artwork. Add `?posters=simple` to the address to start that way.

### On your phone

On a Windows PC, run `Start website.bat` and open the address it shows on a phone on the same Wi-Fi. Keep the window open while you use it.

## Print versions

`print/` has every chart with the simple artwork, as PNG and PDF.

## Change it

The titles, dates, ratings, descriptions and storylines are in `build/mcu.py`, `build/multiverse.py` and `build/starwars.py`. The Nintendo games are in `build/nintendo_games.txt` and the Disney films in `build/disney_films.txt`, one per line. Their scores are in `build/nintendo_scores.txt` and `build/disney_scores.txt`. The list behind **Category** is `CHARTS` in `build/build.py`. The storyline summaries are in `build/stories.py`. The story arcs and episode lists are in `build/arcs.py`, and the layout of each show's timeline is in `build/clone_wars.py`, `build/bad_batch.py` and `build/rebels.py`. The look and behavior are in `build/page.css` and `build/page.js`. Don't edit the HTML files directly, because they are built from these.

```
cd build
pip install numpy scipy
python3 build.py mcu
python3 build.py multiverse
python3 build.py starwars
python3 build.py clone_wars
python3 build.py bad_batch
python3 build.py rebels
python3 build.py nintendo
python3 build.py zelda
python3 build.py disney
```

If you add or move titles or storylines, find a new layout before you build (about two minutes per chart):

```
g++ -O3 -march=native -o sa sa.cpp
g++ -O3 -march=native -o tiers tiers.cpp
python3 solve.py starwars
```

To use another poster, change that title's `poster` value to the path of a TMDB image.

## What's included

- MCU: every film, plus the live-action Disney+ series. Loki is split by season.
- X-Men and Spider-Man multiverse: the X-Men, Deadpool and live-action Spider-Man films. *The New Mutants*, the *Venom* films, *Morbius*, *Madame Web*, *Kraven the Hunter*, the *Spider-Verse* films, the older *Fantastic Four* films, *Blade*, *Daredevil* and *Elektra* are left out.
- Star Wars: canon films and main series. *The Mandalorian* is split because *The Book of Boba Fett* comes before Season 3. The three *Tales* series share one card. *Resistance*, *Visions*, *Young Jedi Adventures*, shorts and LEGO titles are left out.
- Nintendo: the main games in 16 series, by North American release year. *F-Zero*, *EarthBound*, *Pikmin*, *Xenoblade*, *Paper Mario*, *Kid Icarus* and most remakes and spin-offs are left out. The 2026 *Ocarina of Time* is in.
- Disney and Pixar: series with at least two films, from cinemas, video, Disney Channel and Disney+. Marvel, Star Wars, *Air Bud*, *Beverly Hills Chihuahua*, *Halloweentown* and series from Fox are left out.
- Ratings are IMDb user ratings looked up in December 2026. Some of the Star Wars series ratings are from 2025.
- Disney and Pixar: IMDb ratings come from public copies of IMDb's data made between 2020 and 2026, with the newest films looked up one by one, so a rating can be about 0.1 off today's. Most straight-to-video and Disney Channel films have no Metacritic score.
- Nintendo: critic scores only. Metacritic starts with the Nintendo 64 and has no Game Boy or Game Boy Color games. Where two versions have different scores, both are shown.
- Loki seasons share the series rating on IMDb.
- The two boxes under each title are the IMDb user rating (with a star) and the Metacritic critic score, looked up in December 2026. Where Metacritic scores seasons separately, each season is listed.

- Story arcs: arcs are placed by their first episode, in the order they aired. The arc groupings are this project's own. Arc pictures are frames from the episodes.

## Credits

Real posters load from [TMDB](https://www.themoviedb.org) and episode images from [TVmaze](https://www.tvmaze.com). Box art and some film posters load from [Wikipedia](https://en.wikipedia.org). None of them are stored here. This product uses the TMDB API but is not endorsed or certified by TMDB. The simple artwork is original. The font is Barlow Condensed, under the license in `build/fonts/LICENSE`.

This is an unofficial fan project. Marvel, Star Wars, Nintendo, Disney and Pixar belong to their owners.
