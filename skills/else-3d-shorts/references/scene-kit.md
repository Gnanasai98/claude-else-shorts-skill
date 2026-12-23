# Scene kit

`build.py` joins engine files 10 to 60 with your `props.js`, `scenes.js` and `overlay.js` into one function, so every helper below is in scope.

| Helper | Gives you |
|---|---|
| `add(name, g => ({upd(id,l,t){}}))` | A world. Build once in `g`, move things in `upd` (`l` = seconds into the shot, `t` = film time) |
| `mesh(geometry, material, x, y, z, parent)` | A solid with shadows. Geometry: `RB` rounded box, `BX` box, `CY` cylinder, `CN` cone, `SP` sphere, `CP` capsule |
| `M(color, roughness, metal, {map, gloss, rim, emissive})` | The toon material. `glow(color, strength)` for lamps |
| `merged([[at(geometry, x,y,z, rx,ry,rz, scale), color], ...], vM, parent)` | Many coloured parts as one mesh. Use it for anything with more than about 10 parts |
| `cut(group, {ink, rim, bias})` | The ink and cream outlines |
| `still(w, h, x => {})`, `dyn(w, h, draw)` | Canvas textures, fixed or changing. `word`, `ell`, `lg` draw text, ellipses and gradients |
| `person(i, {arms, hat, coat, suit, skin})` | A person 1.7 tall facing +z. `arms`: `up`, `wave`, `box`. `hat`: `party`, `beanie`, `hard`, `hair`, `bun` |
| `board(ad, w, h, {tex})` | A lit billboard. Ads: cola, shoe, phone, taco, show, pup, rose, watch, rent, or your own texture |
| `bld(parent, x, z, w, h, d, i)`, `taxi()`, `lampPost(p, x, z)` | City |
| `newBall()` with `face('smug'\|'wow'\|'worry'\|'happy', t)` | The ball host |
| `signHand(texture, 'hoodie'\|'suit'\|'tux')` | A hand holding a 540 x 856 card |
| `brick(p)`, `coin(p)`, `billG`/`billM` | Cash bundles, coins, loose notes |
| `digits(p)`, `burst(p, x, y, z, color)`, `neon(text, color)`, `newBank()`, `newShop()` | 2027 sign, fireworks, neon, buildings |
| `spot`, `point`, `dome`, `sprite`, `wood` | Light, sky, glow, table top |
| `txt`, `pill`, `roll`, `fit`, `pop`, `proj` | Titles, labels, counting numbers, and `proj(vector)` for a label that follows an object |

Timing: `wt(i)` is when word `i` starts, `seg(t,a,b)` runs 0 to 1, `io` eases both ways, `out` eases to a stop, `back` overshoots, `hit(t,t0,d)` is a decaying bump.

Rules that keep it working:
- A frame may depend only on `t`. No `Math.random()` or clocks; use `rnd(i)`. Frames render in parallel and out of order.
- A shared world must reset everything at the top of `upd`, because the previous frame may have been another shot.
- For the loop, drive the last shot with `l - duration` so it reaches 0 exactly where the first shot starts.
- Reuse geometry and materials. A shot over about 3 seconds per 1440p frame is too heavy.
- The credit card film (`examples/credit-card/film.js`) also has a payment terminal, supercar, teacup, phone, gavel, receipts and a filling tube to copy.
