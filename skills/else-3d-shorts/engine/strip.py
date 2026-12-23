"""usage: python3 strip.py <out.jpg> <frame.jpg> ...   contact sheet for a quick look"""
import sys, os
from PIL import Image, ImageDraw
fs = sys.argv[2:]; c = min(8, len(fs)); w, h = 300, 533; im = Image.new("RGB", (c * w, -(-len(fs) // c) * h))
for i, f in enumerate(fs):
    q = Image.open(f).convert("RGB").resize((w, h)); ImageDraw.Draw(q).text((5, 5), os.path.basename(f)[:-4], fill="white"); im.paste(q, (i % c * w, i // c * h))
im.save(sys.argv[1], quality=88)
