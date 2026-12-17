#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""并行转写 8 集（65 个 480s 块，6 进程）。"""
import glob
import io
import os
import re
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = r"F:\bili-index\bili_zaozao"
MODEL = r"C:\bili-index\models\whisper-base-en"
NPROC = 2


def work(path):
    from faster_whisper import WhisperModel
    m = re.search(r"ep(\d+)[\\/](c_(\d+))", path)
    ep, idx = m.group(1), int(m.group(3))
    out = os.path.join(os.path.dirname(path), f"c_{idx:03d}.txt")
    if os.path.exists(out):
        return (ep, idx, -1)
    off = idx * 480.0
    model = WhisperModel(MODEL, device="cpu", compute_type="int8", local_files_only=True, cpu_threads=2)
    try:
        segs, _ = model.transcribe(path, language="en", vad_filter=False, beam_size=1)
        segs = list(segs)
    except Exception as e:
        return (ep, idx, -2)
    lines = [f"[{off + s.start:7.2f} → {off + s.end:7.2f}] {s.text.strip()}" for s in segs]
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return (ep, idx, len(lines))


if __name__ == "__main__":
    files = sorted(glob.glob(os.path.join(ROOT, "ep*", "c_[0-9][0-9][0-9].wav")))
    pri = {"ep3": 0, "ep2": 1, "ep1": 2, "ep4": 3, "ep5": 4, "ep6": 5, "ep7": 6, "ep8": 7}
    files.sort(key=lambda f: (pri.get(os.path.basename(os.path.dirname(f)), 9), f))
    print("chunks:", len(files), flush=True)
    t0 = time.time()
    done = 0
    with ProcessPoolExecutor(max_workers=NPROC) as ex:
        for ep, idx, n in ex.map(work, files, chunksize=1):
            done += 1
            if done % 1 == 0:
                print(f"[{done}/{len(files)}] ep{ep} c{idx:03d} {n} 段 ({time.time()-t0:.0f}s)", flush=True)
    # merge
    for d in sorted(glob.glob(os.path.join(ROOT, "ep*"))):
        parts = sorted(glob.glob(os.path.join(d, "c_[0-9][0-9][0-9].txt")))
        if parts:
            txt = "\n".join(io.open(p, encoding="utf-8").read().rstrip() for p in parts)
            io.open(os.path.join(d, "transcript.txt"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print("ALL DONE", f"{time.time()-t0:.0f}s", flush=True)
