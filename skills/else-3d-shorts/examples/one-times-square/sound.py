"""Foley and a New Year's Eve swing bed for the One Times Square film. usage: python3 sound.py <audio dir with words.json> -> sfx.wav, music.wav; then mix.sh"""
import json, math, os, sys, wave
import numpy as np
OUT = sys.argv[1]; WD = json.load(open(OUT + "/words.json")); w = lambda i: WD[i][0]
SC = [0.] + [w(i) - .14 for i in (14, 26, 47, 57, 75, 99, 124)]
sr = 48000; DUR = WD[-1][1] + .22; N = int(DUR * sr) + sr; rng = np.random.default_rng(2); sfx = np.zeros(N); mus = np.zeros(N)
H = os.path.dirname(os.path.abspath(__file__)); ENG = os.environ.get("ELSE3D_ENGINE", H + "/../../engine"); exec(open(ENG + "/sfx_lib.py").read())
def lp(x, n): return np.convolve(x, np.ones(n) / n, "same")
def murmur(d):                                   # crowd noise
    x = lp(noise(d), 30) * 3; e = np.interp(np.arange(len(x)), np.linspace(0, len(x), 40), rng.uniform(.5, 1, 40)); return x * e * np.minimum(1, np.minimum(tt(d) / .3, (d - tt(d)) / .4)).clip(0)[:len(x)]
def cheer(d): x = tt(d); return (lp(noise(d), 7) * (.6 + .4 * np.sin(x * 40)) + sum(.25 * np.sin(2 * np.pi * np.cumsum(f * (1 + .08 * np.sin(x * r))) / sr) for f, r in ((620, 9), (810, 7), (980, 11)))) * np.minimum(1, x / .25) * np.exp(-x * 1.4)
def firework(): x = tt(1.); return lp(noise(1.), 12) * np.exp(-x * 9) * 1.8 + np.convolve(noise(1.), [1, -1], "same") * np.exp(-x * 4) * (rng.random(len(x)) > .985) * 1.2
def click(): return lock_click()
def steps(t, n, g, gap=.13):
    for k in range(n): add(sfx, box_land(), t + k * gap, g)
def spin(t, n=10, g=.3):
    for k in range(n): add(sfx, tick(), t + k * .06, g)
CUTS=[w(i)-.14 for i in (9,14,26,33,40,47,57,64,67,75,79,87,99,107,112,117,124,131)]
for t in CUTS: add(sfx, whoosh(.40), t - .20, .42)
# 1 hook: bills flutter, the wall wipes away, EMPTY slams
add(sfx, boom(), 0, .35); add(sfx, register(), .1, .4)
for k in range(9): add(sfx, rustle(.2), .3 + k * .33, .2)
add(sfx, slide(w(13) - w(11)), w(11), .5); add(sfx, riser(.5), w(13) - .5, .2); add(sfx, thud(), w(13) + .1, .95)
# 2 the ball drops, 2027 lights up
add(sfx, ding(), SC[1] + .1, .2)
for k in range(8): x = tt(.22); add(sfx, np.sin(2 * np.pi * (1500 - k * 90) * x) * np.exp(-x * 14), w(21) + k * .075, .16)
add(sfx, register(), w(24), .4); add(sfx, firework(), w(24) + .02, .5); add(sfx, cheer(1.1), w(24), .35)
# 3 lights click off, tenants walk, idea, inside / outside
add(sfx, flip(), SC[2] + .12, .6)
for k in range(12): add(sfx, click(), w(28) + k * (w(32) - w(28)) / 12, .35)
steps(w(28), 12, .22); add(sfx, slide(.3), w(33) - .1, .25); add(sfx, ding(), w(37) + .05, .5)
add(sfx, pop(700), w(40), .4); add(sfx, beep(190, .28), w(43) + .02, .5); add(sfx, pop(1100), w(44), .4); add(sfx, ding(), w(46) + .02, .45)
# 4 signs land
for t in (w(49), w(50) + .1, w(52), w(52) + .42, w(53) + .2): add(sfx, whoosh(.3), t - .28, .3); add(sfx, thud(), t, .75); add(sfx, clink(), t + .02, .25)
add(sfx, pop(), w(55), .3)
# 5 rents and the doughnut
add(sfx, box_land(), w(58) - .05, .6); add(sfx, click(), w(58) + .2, .5); spin(w(61) - .15, 9); add(sfx, register(), w(61) + .4, .5)
add(sfx, box_land(), w(64) - .05, .6); add(sfx, click(), w(64) + .15, .5); spin(w(66) - .15, 11); add(sfx, register(), w(66) + .5, .5)
add(sfx, slide(.35), w(67) - .1, .4)
for k in range(17): add(sfx, tick(), w(67) + .1 + k * (w(71) - w(67)) / 17, .3)
add(sfx, ding(), w(71), .45)
# 6 crowd, then screens around the world
add(sfx, pop(600), w(75), .45); add(sfx, murmur(w(87) - w(77)), w(77), .5); spin(w(79), 18, .28); steps(w(80), 16, .14, .17); add(sfx, pop(), w(81), .3)
for k in range(12): add(sfx, beep(900 + 140 * (k * 5 % 7), .05), w(90) + k * .07, .16)
add(sfx, boom(), w(93), .4); add(sfx, cheer(1.6), w(94), .3)
# 7 twist, rebuild, doors, ticket, window
add(sfx, riser(.7), SC[6] - .7, .25); add(sfx, boom(), SC[6] + .1, .75)
for k in range(4): add(sfx, box_land(), w(102) + k * .12, .5)
for k in range(6): add(sfx, thud(), w(102) + .55 + k * .16, .22)
spin(w(105) - .1, 14); add(sfx, register(), w(106) + .35, .5); add(sfx, slide(.5), w(108), .5); add(sfx, ding(), w(108) + .25, .3)
for k in range(12): add(sfx, click(), w(108) + k * .1, .22)
steps(w(108) + .2, 10, .18); add(sfx, rustle(.35), w(112), .45); add(sfx, register(), w(116), .4); add(sfx, slide(.3), w(119), .3); add(sfx, pop(), w(121), .35)
# 8 past the ball, to the signs, and round again
add(sfx, flip(), SC[7] + .12, .5); add(sfx, slide(.7), w(127), .45)
for k in range(3): add(sfx, pop(700 + 160 * k), w(131) - .1 + k * .1, .35)
add(sfx, whoosh(.4), w(135) - .5, .35); add(sfx, register(), w(135) - .3, .35)

# --- music: a bright swing groove in F at a tempo that fits a whole number of bars, so the loop is clean ---
bars = round(DUR / (240 / 126)); beat = DUR / bars / 4; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
CHD = [[53, 57, 60, 62], [50, 53, 57, 60], [55, 58, 62, 65], [48, 52, 58, 62]]     # F6 Dm7 Gm7 C9
def tone(f, d, dc, h=(1, .4, .15)): x = tt(d); return sum(a * np.sin(2 * np.pi * f * (q + 1) * x) for q, a in enumerate(h)) * np.exp(-x * dc) * np.minimum(1, x / .004)
def brass(f, d): x = tt(d); return sum(np.sin(2 * np.pi * f * q * x + .02 * q * np.sin(34 * x)) / q ** 1.15 for q in range(1, 7)) * np.minimum(1, x / .03) * np.exp(-x * 5)
def kick(): x = tt(.3); return np.sin(2 * np.pi * (48 + 80 * np.exp(-x * 40)) * x) * np.exp(-x * 11)
def snare(): x = tt(.18); return np.convolve(noise(.18), [1, -.6], "same") * np.exp(-x * 24) * .22 + np.sin(2 * np.pi * 190 * x) * np.exp(-x * 30) * .3
def ride(): x = tt(.22); return np.convolve(noise(.22), [1, -1], "same") * np.exp(-x * 22) * .1
def bell(): x = tt(.1); return np.convolve(noise(.1), [1, -1], "same") * np.exp(-x * 45) * .1 + sum(np.sin(2 * np.pi * f * x) for f in (5300, 6700, 8100)) * np.exp(-x * 40) * .03
for b in range(bars):
    t = b * 4 * beat; ch = CHD[b % 4]; hot = b >= round(w(47) / (4 * beat)) and not (SC[6] - .1 < t + beat < SC[6] + .8)
    walk = [ch[0] - 12, ch[1] - 12, ch[2] - 12, ch[3] - 13]
    for q in range(4):
        tb = t + q * beat; sw = tb + beat * .66
        add(mus, tone(hz(walk[q]), beat * .95, 4), tb, .42); add(mus, ride(), tb, 1); add(mus, bell(), tb, .9); add(mus, bell(), sw, .6)
        if q % 2: add(mus, snare(), tb, .55); add(mus, ride(), sw, .8)
        else: add(mus, kick(), tb, .6)
    for tb in (t + beat * .66, t + beat * 2.66):
        for m in ch: add(mus, tone(hz(m + 12), .5, 7), tb, .07)
    if hot:
        for q, (o, m) in enumerate(((0, ch[2]), (.66, ch[3]), (1.66, ch[1] + 12), (2.66, ch[2]))):
            add(mus, brass(hz(m + 12), .4), t + o * beat, .055)
g0, g1 = int((SC[6] - .3) * sr), int((SC[6] + .08) * sr); mus[g0:g1] *= np.linspace(1, 0, g1 - g0) ** 2     # breath before the twist
e = int(DUR * sr); n = int(.02 * sr)
for z in (mus, sfx): z[e - n:e] *= np.linspace(1, 0, n); z[e:] = 0
for nm, x in (("sfx.wav", sfx), ("music.wav", mus)):
    x = x[:e] / np.abs(x).max() * .9
    with wave.open(OUT + "/" + nm, "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((x * 32767).astype(np.int16).tobytes())
