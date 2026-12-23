"""usage: python3 build.py <project dir>  -> film.js and film.bundle.js in the project
Joins the engine files with the project's props.js, scenes.js and overlay.js. Cut times come from shots.json ("word" is the
index in words.json that opens the shot) so a new voice take moves every cut. A project without shots.json brings its own film.js."""
import json, os, subprocess, sys
E = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(sys.argv[1]); LEAD = .14
rd = lambda d, f: open(os.path.join(d, f), encoding="utf8").read()
js = lambda o: json.dumps(o, ensure_ascii=False)
if os.path.exists(P + "/shots.json"):
    W = json.loads(rd(P, "words.json")); S = json.loads(rd(P, "shots.json")); dur = round(W[-1][1] + .22, 3)
    t = [0 if i == 0 else round(W[s["word"]][0] - LEAD, 2) for i, s in enumerate(S)] + [dur]
    bad = [S[i]["id"] for i in range(len(S)) if t[i + 1] <= t[i]]
    if bad: sys.exit(f"shots out of order: {bad}")
    head = "\n".join([
        "import * as T from 'three';", "import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';",
        "import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';",
        "/* Built by build.py. createFilm(canvas,{W,H,cfg,words,meshes}) -> {render(t),DUR,SHOTS}. A frame depends only on t. */",
        f"export const DUR={dur};", "export const SHOTS=" + js([[s["id"], t[i], t[i + 1], s.get("about", "")] for i, s in enumerate(S)]) + ";",
        "const STILL=" + js([s["id"] for s in S if s.get("still")]) + ",WHIPS=" + js([s.get("whip", [1, 0]) for s in S[1:]]) + ";", ""])
    world = " const shotWorld=" + js({s["id"]: s["world"] for s in S}) + ";\n"
    parts = [rd(E, "10_core.js"), rd(E, "20_props.js"), rd(E, "30_stage.js"), rd(E, "40_kit.js"),
             rd(P, "props.js") if os.path.exists(P + "/props.js") else "", rd(P, "scenes.js"), world,
             rd(E, "50_post_and_type.js"), rd(P, "overlay.js"), rd(E, "60_captions_and_frame.js")]
    open(P + "/film.js", "w", encoding="utf8").write(head + "\n".join(parts))
    for s, a, b in zip(S, t, t[1:]): print(f"{s['id']:<12}{a:6.2f} {b - a:5.2f}s  {s.get('about', '')}")
    print("film", dur, "s,", int(dur * 30) + 1, "frames")
if not os.path.isdir(E + "/node_modules/three"): sys.exit("run `npm install` in the engine folder first")
entry = "import {createFilm,SHOTS,DUR} from './film.js';window.createFilm=createFilm;window.SHOTS=SHOTS;window.FILM_DUR=DUR;"
subprocess.run([E + "/node_modules/.bin/esbuild", "--bundle", "--minify", "--format=iife", "--sourcefile=entry.js", "--log-level=warning",
                "--outfile=" + P + "/film.bundle.js"], input=entry.encode(), cwd=P, env={**os.environ, "NODE_PATH": E + "/node_modules"}, check=True)
