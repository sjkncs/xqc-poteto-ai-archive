#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""转写合集（25 分钟）；输出逐句 + 分段摘要用的纯文本。"""
import io
import time

from faster_whisper import WhisperModel

WAV = r"C:\bili-index\bili_comp\audio.wav"
OUT = r"C:\bili-index\bili_comp\transcript.txt"

model = WhisperModel(r"C:\bili-index\models\whisper-base-en", device="cpu", compute_type="int8", local_files_only=True)
t0 = time.time()
segs, info = model.transcribe(WAV, language="en", vad_filter=True, beam_size=5)
lines = []
with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
    for s in segs:
        line = f"[{s.start:7.2f} → {s.end:7.2f}] {s.text.strip()}"
        lines.append(line)
        f.write(line + "\n")
print(f"{OUT}: {len(lines)} 段，{time.time()-t0:.0f}s")
