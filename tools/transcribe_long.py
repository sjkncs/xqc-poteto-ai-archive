#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""并行转写 84 分钟音频：11 个 8 分钟块，3 进程。"""
import glob
import io
import os
import re
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = r"C:\bili-index\bili_long"
MODEL = r"C:\bili-index\models\whisper-base-en"
OUT = os.path.join(ROOT, "transcript.txt")


def work(path):
    from faster_whisper import WhisperModel
    idx = int(re.search(r"c_(\d+)", os.path.basename(path)).group(1))
    off = idx * 480.0
    model = WhisperModel(MODEL, device="cpu", compute_type="int8", local_files_only=True)
    segs, _ = model.transcribe(path, language="en", vad_filter=True, beam_size=5)
    lines = [f"[{off + s.start:7.2f} → {off + s.end:7.2f}] {s.text.strip()}" for s in segs]
    with io.open(os.path.join(ROOT, f"c_{idx:02d}.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return idx, len(lines)


if __name__ == "__main__":
    files = sorted(glob.glob(os.path.join(ROOT, "c_[0-9][0-9].wav")))
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=3) as ex:
        for idx, n in ex.map(work, files):
            print(f"块 {idx} 完成：{n} 段（{time.time()-t0:.0f}s）", flush=True)
    # 合并
    merged = []
    for idx in range(len(files)):
        p = os.path.join(ROOT, f"c_{idx:02d}.txt")
        if os.path.exists(p):
            merged.append(io.open(p, encoding="utf-8").read().rstrip())
    io.open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(merged) + "\n")
    print("合并 →", OUT, f"{time.time()-t0:.0f}s")
