---
name: else-3d-shorts
description: Make a finished vertical Short (30-45 s) in The Else's 3D cartoon style, from script and voice to rendered MP4, sound, cover and a scheduled post. Use for a new Short, a daily Short, or a remake in the credit card / One Times Square style.
---

# 3D Shorts for The Else

Real three.js scenes with toon light, an ink line and a cream outline around every object, a new world every 1-3 seconds, big numbers
and word-by-word captions. The two finished films in `examples/` are the quality bar: look at `../../docs/preview.jpg` before you start.

## Steps

1. **Topic and facts.** One surprising true number about something people know. Open a source for every number and keep the links. Say
   "about" or give the year when a figure is old or estimated.
2. **Script.** 110-140 words, one short paragraph per beat, in `narration.txt`. The first sentence carries the number. The last word runs
   into the first line so the video loops.
3. **Project folder.** `cp -r starter <project>`, then replace the narration, scenes, titles and config.
4. **Voice.** `python3 engine/vo.py <project> <project>/audio`, then `python3 engine/tighten.py <project>/audio`, then copy
   `audio/words.json` to `<project>/words.json`. Every cut and title is tied to these word times.
5. **Shots.** 12-19 shots in `shots.json`. Each has the index of the word that opens it, a world, and a whip-pan direction.
   Never hold one shot for more than about 4 seconds.
6. **Scenes.** Write `props.js`, `scenes.js` and `overlay.js`. Read `references/scene-kit.md` for the ready-made people, buildings,
   billboards, ball host, cash, taxi and hand. Read `references/style.md` before framing anything.
7. **Look.** `python3 engine/build.py <project>`, then `node engine/shot.js <project> stills 540 <project>/s/ 0 1.5 3 ...` with at least one
   time per shot, then `python3 engine/strip.py look.jpg <project>/s/*.jpg`. Open the sheet, fix, and repeat until every shot is clean.
8. **Sound.** Copy `examples/one-times-square/sound.py` into the project and rewrite its cues for your word indexes. Run
   `ELSE3D_ENGINE=engine python3 <project>/sound.py <project>/audio`, then `bash engine/mix.sh <project>/audio`. Aim for about -14 LUFS.
9. **Render.** `bash engine/render.sh <project>` takes about 10 minutes for 45 seconds on 4 cores. To fix one shot, delete only its
   frames in `fr/` and run it again. Then `bash engine/encode.sh <project>`.
10. **Cover.** Describe it under `cover` in `config.json`, then `node engine/shot.js <project> cover <project>`.
11. **Check.** Go through the list below, then deliver. For posting, read `references/posting.md`. Nothing goes public without the owner's yes.

## Check before delivery

- Look at a frame every half second across the whole film, not only the shots you changed.
- No title or caption covers a face, the hero object or a number on a prop.
- Nothing important is cut off at the sides. Nobody walks through anybody else.
- No black specks or blown-out white. Both mean a light is too close to an object.
- The number on screen, the caption and the voice agree.
- The last frame matches the first.
- The video decodes cleanly, runs under 60 seconds, and the Instagram file is under 100 MB.
- Say plainly that you cannot listen to the audio, and ask the owner to play it once.

## Setup (once per machine)

`npm install` in `engine/`, `pip install -r requirements.txt`, ffmpeg, Playwright with Chromium (`npm i -g playwright && npx playwright
install chromium`), and the Inter font (`apt install fonts-inter`, or set `INTER_DIR` to a folder with the InterDisplay `.otf` files).
