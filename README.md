# Story maps

Interactive charts of the Marvel Cinematic Universe, the X-Men and Spider-Man multiverse, and Star Wars. Every film and series is linked to the storylines that run through it.

- `index.html`: the MCU. 55 films and series in release order, 23 storylines. Lines are dashed where they may carry on into *Avengers: Secret Wars*, which isn't confirmed.
- `marvel-multiverse.html`: how the X-Men, Deadpool and Spider-Man films from outside the MCU lead into *No Way Home*, *Deadpool & Wolverine* and *Avengers: Doomsday*. 26 films, 9 storylines. The two X-Men casts have a row each and join at *Days of Future Past*. Films are in release order, except *Logan*, which is set last.
- `star-wars.html`: Star Wars. 26 films and series in story order, split by era, with series on one row and every film on the other. 11 storylines.
- `star-wars-clone-wars.html`, `star-wars-bad-batch.html`, `star-wars-rebels.html`: one timeline per animated show, by story arc, with the films and shows each story continues in. Columns are seasons, rows are kinds of story, and the white line is the main story. A storyline you have lit stays lit when you move to another show. Click the show's poster on the Star Wars chart to open it.

## Use it

Download the files and open `index.html` in a browser. Nothing needs installing.

- **Hover over a line** to light up only the titles on it. Click to keep it lit.
- **Read the story**: when a storyline is lit, a panel shows what it's about. Open it for a short summary and its stops in order, or minimize it to one line.
- **Zoom** by pinching, with the slider, or with Ctrl and scroll on a PC. **Fit** goes back to the starting size.
- **Click a poster** for a bigger poster, a short description and the storylines it belongs to. Pick a storyline to see everything on it as a numbered row, in story or release order.
- On the Star Wars chart, the posters of *The Clone Wars*, *The Bad Batch* and *Rebels* open that show's own timeline. Click the name or rating under them for the pop-up. **Star Wars timeline** or Escape goes back to where you were.
- On a phone, tap a storyline in the row of buttons, or tap near a line on the chart. If several lines are close together, it asks which one you mean.
- On a phone, **Options** hides or shows the buttons below.
- **Main story** lights up the titles you need for the central plot.
- **IMDb colors** and **Metacritic colors** each turn that rating's colors on or off. Metacritic uses its own ranges: 61 and up is green, 40 to 60 is yellow, 39 and under is red.
- **Simple posters** swaps the real posters for simple artwork. Add `?posters=simple` to the address to start that way.

### On your phone

On a Windows PC, run `Start website.bat` and open the address it shows on a phone on the same Wi-Fi. Keep the window open while you use it.

## Print versions

`print/` has every chart with the simple artwork, as PNG and PDF.

## Change it

The titles, dates, ratings, descriptions and storylines are in `build/mcu.py`, `build/multiverse.py` and `build/starwars.py`. The storyline summaries are in `build/stories.py`. The story arcs and episode lists are in `build/arcs.py`, and the layout of each show's timeline is in `build/clone_wars.py`, `build/bad_batch.py` and `build/rebels.py`. The look and behavior are in `build/page.css` and `build/page.js`. Don't edit the HTML files directly, because they are built from these.

```
cd build
pip install numpy scipy
python3 build.py mcu
python3 build.py multiverse
python3 build.py starwars
python3 build.py clone_wars
python3 build.py bad_batch
python3 build.py rebels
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
- Ratings are IMDb user ratings looked up in December 2026. Some of the Star Wars series ratings are from 2025.
- Loki seasons share the series rating on IMDb.
- The label under each title is the Metacritic critic score, looked up in December 2026. Where Metacritic scores seasons separately, each season is listed.

- Story arcs: arcs are placed by their first episode, in the order they aired. The arc groupings are this project's own. Arc pictures are frames from the episodes.

## Credits

Real posters load from [TMDB](https://www.themoviedb.org) and episode images from [TVmaze](https://www.tvmaze.com). Neither is stored here. This product uses the TMDB API but is not endorsed or certified by TMDB. The simple artwork is original. The font is Barlow Condensed, under the license in `build/fonts/LICENSE`.

This is an unofficial fan project. Marvel and Star Wars belong to their owners.
