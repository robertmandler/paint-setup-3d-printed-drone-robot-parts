# Paint setup for 3D-printed drone and robot parts

**The shop air system that feeds the paint gun, shown step by step in a 9-minute narrated 3D film.**

This setup is for painting 3D-printed parts used in drones and robots. The paint seals them from sun
and moisture. Good paint needs clean, dry air, so the film covers the whole air line, from the
compressor tank to the hose at the paint booth. The code that builds the film is here too.

Directed by Robert Mandler (Delia Distributing Inc). The code was written with Claude.

## [Open the live 3D shop](https://robertmandler.github.io/paint-setup-3d-printed-drone-robot-parts/)

[![The shop air system in live 3D: tank, blue line, filters, yellow hose and reel](docs/live-3d.jpg)](https://robertmandler.github.io/paint-setup-3d-printed-drone-robot-parts/)

It runs in the browser, on a phone or a computer. Turn it, tap a part to see what it is, or press
**Follow the air** to go from the tank to the paint gun one stop at a time. The film plays on the same page.

**[Watch the film](https://robertmandler.github.io/paint-setup-3d-printed-drone-robot-parts/#film)** or
[download it](https://github.com/robertmandler/paint-setup-3d-printed-drone-robot-parts/raw/main/film/Paint_Setup_Shop_Air.mp4) (MP4, 720p, 9 min 12 s, 57 MB)

![The regulator at the tank valve, from the film](docs/regulator.jpg)

> **Read this before you copy it.** This is one shop, with one set of parts. As of December 31, 2026
> the system in the film has not been built or tested yet. The 3D shop was drawn from photographs, not
> measured. Compressed air can injure or kill. Follow the manuals for your own compressor and parts,
> and where the film and a manual disagree, the manual wins.

## The line

Compressor tank → tank valve → **regulator** → 6 ft hose → blue 3/4 in. tubing across the ceiling →
filter → fine filter → dryer → yellow hose → hose reel → paint booth

| | |
|---|---|
| ![Tank, short hose and blue line](docs/tank_to_blue_line.jpg) | ![The three filters on the far wall](docs/filters.jpg) |
| The tank, the short hose and the start of the blue line | The filters go at the far end, where the air has cooled |

Two choices do most of the work:

- **The regulator is at the tank.** The compressor fills to 175 psi, but the first filter bowl is
  marked 145 psi. The regulator lets 120 psi into the line, and the tank keeps its full 175.
- **The filters are at the far end, not at the compressor.** Air leaves the pump hot and wet. It cools
  along the line and drops water before it reaches the filters.

## Chapters

| Time | Step |
|---|---|
| 0:00 | Tank to paint booth: the whole line |
| 0:27 | The parts |
| 1:10 | The pressure limit, and why the regulator is there |
| 1:55 | Make it safe |
| 2:05 | The tank on its pallet |
| 2:27 | At the tank valve: nipple, regulator, gauge, plug, hose |
| 2:55 | Start of the blue line |
| 3:10 | How to make a MaxLine joint |
| 3:35 | Up the stud, across the ceiling, down the far wall |
| 4:15 | The filters and the dryer |
| 5:37 | The tool outlet |
| 6:05 | The hose door |
| 6:34 | The hose reel |
| 7:40 | First start |
| 8:04 | Air in the line, leak check, regulator test |
| 8:39 | Every time you paint |

About 2:05: the tank in this shop stays on its shipping pallet. Ingersoll Rand says never to run it
that way, and the film says so too.

## Main parts

| Part | Used here |
|---|---|
| Compressor | Ingersoll Rand TS4N5, 80 gal, 175 psi maximum |
| Regulator | Speedaire 4ZM22, 1/2 in. NPT, 300 psi maximum inlet |
| Gauge | 0-200 psi, 1/4 in. NPT, back mount |
| At the tank | 1/2 in. male brass nipple, 1/4 in. brass plug, 1/2 in. to 1/4 in. brass bushing |
| Tubing | RapidAir MaxLine M7500 kit, 3/4 in. |
| Filters | THB W80 filter/regulator, FM86 fine filter, LM86 dryer, 3/8 in. NPT |
| Hoses | 3/8 in. x 6 ft at the tank, 3/8 in. x 50 ft Goodyear to the reel |
| Reel | Not chosen yet. The film calls for 1/4 in. NPT threads and allows 21 in. of height |

## How the film is made

| File | What it does |
|---|---|
| `script.py` | The narration, sentence by sentence |
| `say.py`, `fixvoice.py` | Speak it with Kokoro text-to-speech and measure every sentence into `timing.json` |
| `scene.py` | The 3D shop, compressor, fittings, hoses and filters, built in Blender from code |
| `story.py` | Camera shots, moving parts and labels, timed to the sentences |
| `run.py`, `farm.py` | Run Blender: test pictures, label positions, then every frame |
| `compose.py` | Adds labels and captions, places the real photos, joins picture and voice |
| `photos/`, `tex/` | Photographs of the shop, and surfaces cut from them |
| `export3d.py` | Takes the finished shop out of `scene.py` as a model with every part named |
| `index.html`, `viewer/` | The live 3D page. Uses three.js. Part names and notes are in `viewer/src/parts.js` |

The voice is made first and the picture is timed to it, so changing one sentence only re-draws the
shots it touches.

Built with Blender 5.0, Python 3.12, FFmpeg and Kokoro. To rebuild it:

```
python say.py                      # needs the Kokoro model files; writes voice/voice.wav and voice/timing.json
python fixvoice.py                 # writes voice/voice2.wav
                                   # copy voice/voice2.wav to voice.wav and voice/timing.json to timing.json
set FPS=24
python run.py track C:/full/path/to/track.json
python farm.py                     # draws every frame into frames/
python compose.py make film.mp4
```

To rebuild the live page after a change:

```
blender -b --factory-startup -P export3d.py -- OUT_FOLDER
npx @gltf-transform/cli meshopt OUT_FOLDER/shop_raw.glb viewer/shop.glb --level medium
npm i three esbuild
npx esbuild viewer/src/main.js --bundle --minify --format=iife --outfile=viewer/viewer.js
```

The Blender path in `run.py` and `farm.py`, and the Windows fonts in `compose.py`, are set for the
machine this was built on. Change them for yours.

## Notes

- Product names belong to their owners. None of these companies made, paid for or approved this film.
- No license has been chosen yet. All rights reserved until one is added.
