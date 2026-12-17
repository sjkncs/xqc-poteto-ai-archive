#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把每个 ep 的抽帧拼成 4x4 联系表（每 30s 一帧）。"""
import glob
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = r"C:\bili-index\bili_zaozao"
COLS, ROWS = 4, 4
CW, CH = 426, 240
PAD, LAB = 6, 20
PER = COLS * ROWS

try:
    FONT = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", 15)
except Exception:
    FONT = ImageFont.load_default()


def sheet_for(epdir):
    files = sorted(glob.glob(os.path.join(epdir, "frames", "f_*.jpg")))
    outdir = os.path.join(epdir, "sheets")
    os.makedirs(outdir, exist_ok=True)
    for si in range(0, len(files), PER):
        batch = files[si:si + PER]
        W = COLS * CW + (COLS + 1) * PAD
        H = ROWS * (CH + LAB) + (ROWS + 1) * PAD
        sheet = Image.new("RGB", (W, H), (12, 16, 20))
        d = ImageDraw.Draw(sheet)
        for i, f in enumerate(batch):
            r, c = divmod(i, COLS)
            x = PAD + c * (CW + PAD)
            y = PAD + r * (CH + LAB + PAD)
            im = Image.open(f).convert("RGB").resize((CW, CH), Image.LANCZOS)
            sheet.paste(im, (x, y))
            t = (si + i) * 30
            d.text((x + 3, y + CH + 2), f"{os.path.basename(f)}  t~{t//60}:{t%60:02d}", font=FONT, fill=(220, 230, 240))
        out = os.path.join(outdir, f"sheet_{si//PER+1:02d}.jpg")
        sheet.save(out, quality=86)
    return len(files), (len(files) + PER - 1) // PER


if __name__ == "__main__":
    eps = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "ep*")))
    for e in eps:
        n, s = sheet_for(e)
        print(os.path.basename(e), n, "帧 →", s, "张联系表")
