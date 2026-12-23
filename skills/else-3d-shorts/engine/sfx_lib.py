"""Foley helpers carried over from the Rolex Short (needs np, sr, rng)."""
def add(buf, sig, t, g=1.0):
    i = max(0, int(t * sr)); j = min(len(buf), i + len(sig))
    if j > i:
        buf[i:j] += sig[:j - i] * g


def tt(d): return np.arange(int(d * sr)) / sr
def pop(f0=900): x = tt(.12); return np.sin(2 * np.pi * np.cumsum(f0 * np.exp(-x * 18) + 300) / sr) * np.exp(-x * 35)
def tick(): x = tt(.025); return np.sin(2 * np.pi * 2400 * x) * np.exp(-x * 300)
def clink(): x = tt(.25); return (np.sin(2 * np.pi * 3100 * x) + .6 * np.sin(2 * np.pi * 4700 * x)) * np.exp(-x * 22)
def noise(d): return rng.standard_normal(int(d * sr))


def whoosh(d=.5):
    x = np.convolve(noise(d), np.ones(10) / 10, "same"); return x * np.sin(np.linspace(0, np.pi, len(x))) ** 2


def ding():
    x = tt(.9); return (np.sin(2 * np.pi * 1320 * x) * np.exp(-x * 5) + .7 * np.sin(2 * np.pi * 1980 * x) * np.exp(-x * 6) * (x > .12))


def thud():
    x = tt(.35); body = np.sin(2 * np.pi * (60 + 80 * np.exp(-x * 30)) * x) * np.exp(-x * 14)
    slap = np.convolve(noise(.35), np.ones(4) / 4, "same") * np.exp(-x * 60)
    return body + .5 * slap


def register():
    x = tt(1.2); ka = np.convolve(noise(1.2), np.ones(3) / 3, "same") * np.exp(-x * 80) * .6
    bell = sum(np.sin(2 * np.pi * f * x) * np.exp(-x * dcy) for f, dcy in ((2093, 3.5), (2637, 4), (3136, 5))) * (x > .08)
    return ka + .5 * bell


def boom():
    x = tt(1.4); return np.sin(2 * np.pi * (45 + 40 * np.exp(-x * 6)) * x) * np.exp(-x * 2.6)


def riser(d=1.0):
    x = tt(d); n = np.convolve(noise(d), np.ones(6) / 6, "same"); return n * (x / d) ** 2

rustle = lambda d: np.convolve(noise(d), [1, -1], "same") * np.exp(-tt(d) * 3) * (0.5 + 0.5 * np.sin(2 * np.pi * 13 * tt(d)) ** 2)
def slide(d=.35):
    x = tt(d); return np.convolve(noise(d), np.ones(6) / 6, "same") * np.sin(np.linspace(0, np.pi, len(x))) * .8
def chalk(d):
    x = tt(d); return np.convolve(noise(d), [1, -1, 1], "same") * (.5 + .5 * np.sin(2 * np.pi * 7 * x) ** 2) * .35
def beep(f=2000, d=.12):
    x = tt(d); return np.sin(2 * np.pi * f * x) * np.minimum(1, (d - x) / .02)
def jingle(d=.5):
    x = tt(d); return sum(np.sin(2 * np.pi * f * x) * np.exp(-x * 9) for f in (5200, 6300, 7400)) * .3 * (np.convolve(noise(d), np.ones(2) / 2, "same") * .3 + 1)
def flip():
    x = tt(.12); return np.convolve(noise(.12), [1, -1], "same") * np.exp(-x * 40) * .6
def glass():
    x = tt(.3); return (np.sin(2 * np.pi * 1800 * x) + .5 * np.sin(2 * np.pi * 2900 * x)) * np.exp(-x * 14) * .5
def tabla(f=320):
    x = tt(.3); return np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-x * 30))) / sr) * np.exp(-x * 12)
def coin():
    return clink()
def brush(d):
    x = tt(d); return np.convolve(noise(d), np.ones(3) / 3, "same") * (.4 + .6 * np.sin(2 * np.pi * 3 * x) ** 2) * .5
def camera():
    x = tt(.2); return np.convolve(noise(.2), [1, -1], "same") * np.exp(-x * 50) * .8
def milkcan():
    x = tt(.6); return sum(np.sin(2 * np.pi * f * x) * np.exp(-x * dc) for f, dc in ((520, 6), (1310, 9), (2210, 12))) * .5

def rattle(d):
    x = tt(d); return np.convolve(noise(d), [1, -1], "same") * (.3 + .7 * (np.sin(2 * np.pi * 9 * x) > .6)) * .25
def box_land():
    x = tt(.18); return np.convolve(noise(.18), np.ones(8) / 8, "same") * np.exp(-x * 40) * 1.4 + np.sin(2 * np.pi * 140 * x) * np.exp(-x * 30) * .5
def lock_click():
    x = tt(.2); return (np.sin(2 * np.pi * 3600 * x) * np.exp(-x * 120) + np.convolve(noise(.2), [1, -1], "same") * np.exp(-x * 90) * .5) + np.roll(np.sin(2 * np.pi * 2600 * x) * np.exp(-x * 140), int(.06 * sr))
def ratchet(d):
    out = np.zeros(int(d * sr))
    for k in range(int(d / .07)):
        s = lock_click()[:int(.05 * sr)] * .5; i = int(k * .07 * sr); out[i:i + len(s)] += s[:len(out) - i]
    return out
def strain(d):
    x = tt(d); return np.sin(2 * np.pi * (55 + 6 * np.sin(2 * np.pi * 7 * x)) * x) * np.minimum(1, x / .2) * np.minimum(1, (d - x) / .2) * .7 + rattle(d)
