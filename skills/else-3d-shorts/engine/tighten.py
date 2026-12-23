"""Cut long pauses between words: any gap over MAXG seconds is shortened to MAXG; word times are remapped.
usage: python tighten.py <dir with vo.mp3 + words.json> [maxgap]  -> vo_tight.wav, words.json (old kept as words_raw.json)"""
import json, subprocess, sys, wave, shutil, os
import numpy as np
D = sys.argv[1]; MAXG = float(sys.argv[2]) if len(sys.argv) > 2 else .28
sr = 48000
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", D + "/vo.mp3", "-ar", str(sr), "-ac", "1", D + "/vo_raw.wav"], check=True)
with wave.open(D + "/vo_raw.wav") as f:
    a = np.frombuffer(f.readframes(f.getnframes()), np.int16)
if not os.path.exists(D + "/words_raw.json"):
    shutil.copy(D + "/words.json", D + "/words_raw.json")
W = json.load(open(D + "/words_raw.json"))
cuts = []  # (start, end) of removed audio
for i in range(len(W) - 1):
    g0, g1 = W[i][1], W[i + 1][0]
    if g1 - g0 > MAXG:
        keep_after = MAXG * .6
        cuts.append((g0 + keep_after, g1 - (MAXG - keep_after)))
segs, last = [], 0.0
for s, e in cuts:
    segs.append(a[int(last * sr):int(s * sr)]); last = e
segs.append(a[int(last * sr):])
fade = int(.008 * sr)
out = []
for sg in segs:
    sg = sg.astype(np.float32)
    if len(sg) > 2 * fade:
        sg[:fade] *= np.linspace(0, 1, fade); sg[-fade:] *= np.linspace(1, 0, fade)
    out.append(sg)
o = np.concatenate(out).astype(np.int16)
with wave.open(D + "/vo_tight.wav", "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes(o.tobytes())
def remap(t):
    sh = 0
    for s, e in cuts:
        if t >= e: sh += e - s
        elif t > s: sh += t - s
    return t - sh
json.dump([[remap(x), remap(y), w] for x, y, w in W], open(D + "/words.json", "w"), ensure_ascii=False)
print(len(W), round(remap(W[-1][1]), 2))
