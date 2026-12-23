# The Else Shorts skill

A Claude Code skill that makes vertical Shorts in a 3D cartoon style: script, voice, three.js scenes, sound, cover and posting.

![Frames from the One Times Square Short](docs/preview.jpg)

## Install

In Claude Code:

```
/plugin marketplace add Gnanasai98/claude-else-shorts-skill
/plugin install else-shorts@claude-else-shorts-skill
```

Or copy `skills/else-3d-shorts` into `.claude/skills/` of your project. Then ask: "Make a Short about why cinema popcorn costs so much."

## What's inside

| Path | What it is |
|---|---|
| `skills/else-3d-shorts/SKILL.md` | The steps, the checks and the setup |
| `skills/else-3d-shorts/engine/` | Voice, build, render, sound mix, encode and cover tools |
| `skills/else-3d-shorts/references/` | Style rules, the scene kit and posting |
| `skills/else-3d-shorts/starter/` | A small three-shot film to copy for each new Short |
| `skills/else-3d-shorts/examples/` | Source of two finished films: One Times Square and the credit card |

## Try it

After the setup in `SKILL.md`:

```
cd skills/else-3d-shorts
python3 engine/build.py examples/one-times-square
node engine/shot.js examples/one-times-square stills 540 /tmp/look/ 2 6.6 21.6 38.5
```

The voice uses Microsoft's online text-to-speech through `edge-tts`, so the narration text is sent there.
