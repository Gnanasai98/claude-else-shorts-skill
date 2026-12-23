"""usage: python vo.py <episode dir> <workdir> -> vo.mp3, words.json (Andrew, +22%).
One take per paragraph (the service stalls on long streams), retried, then joined; tighten.py trims the joins."""
import asyncio, json, os, subprocess, sys, certifi
ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")  # behind a company proxy
if ca: certifi.where = lambda: ca
import edge_tts
L = [x.strip() for x in open(sys.argv[1] + "/narration.txt") if x.strip()]
D = sys.argv[2]; os.makedirs(D, exist_ok=True)
async def one(i, txt):
    c = f"{D}/p{i}.json"  # finished paragraphs are kept, so a re-run only makes the missing ones
    if os.path.exists(c):
        t, W = json.load(open(c))
        if t == txt: return W
    for k in range(6):
        try:
            async def go():
                W, A = [], b""
                async for ch in edge_tts.Communicate(txt, "en-US-AndrewMultilingualNeural", rate="+22%", boundary="WordBoundary").stream():
                    if ch["type"] == "audio": A += ch["data"]
                    elif ch["type"] == "WordBoundary":
                        s = ch["offset"] / 1e7; W.append([s, s + ch["duration"] / 1e7, ch["text"]])
                return W, A
            W, A = await asyncio.wait_for(go(), 12)
            open(f"{D}/p{i}.mp3", "wb").write(A); json.dump([txt, W], open(c, "w")); return W
        except Exception as e: print("retry", i, type(e).__name__, flush=True)
    raise SystemExit(f"tts failed on paragraph {i}")
async def main():
    Ws = [await one(i, t) for i, t in enumerate(L)]
    out, off, wavs = [], 0.0, []
    for i, W in enumerate(Ws):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{D}/p{i}.mp3", "-ar", "48000", "-ac", "1", f"{D}/p{i}.wav"], check=True)
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{D}/p{i}.wav"]))
        out += [[a + off, b + off, w] for a, b, w in W]; off += dur; wavs.append(f"file 'p{i}.wav'")
    open(D + "/l.txt", "w").write("\n".join(wavs))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", D + "/l.txt", "-b:a", "192k", D + "/vo.mp3"], check=True)
    json.dump(out, open(D + "/words.json", "w"), ensure_ascii=False)
asyncio.run(main())
