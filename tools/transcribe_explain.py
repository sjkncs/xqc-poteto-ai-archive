#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""转写两个中文讲解视频（多语模型 base，language=zh）。"""
import io
import time

from faster_whisper import WhisperModel

JOBS = [
    (r"C:\bili-index\bili_explain\BV1ukCvzCErt.wav", r"C:\bili-index\bili_explain\BV1ukCvzCErt.txt"),
    (r"C:\bili-index\bili_explain\BV1eQCRzMEeF.wav", r"C:\bili-index\bili_explain\BV1eQCRzMEeF.txt"),
]

model = WhisperModel(r"C:\bili-index\models\whisper-base", device="cpu", compute_type="int8", local_files_only=True)
for wav, out in JOBS:
    t0 = time.time()
    segs, info = model.transcribe(wav, language="zh", vad_filter=True, beam_size=5, initial_prompt="以下是普通话的四六级/编程讲解视频。")
    lines = [f"[{s.start:7.2f} → {s.end:7.2f}] {s.text.strip()}" for s in segs]
    io.open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print(f"{out}: {len(lines)} 段 {time.time()-t0:.0f}s", flush=True)
