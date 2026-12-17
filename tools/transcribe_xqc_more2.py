#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""转写剩余 29 段 xQc AI 切片（先 ffmpeg 转 16k wav，再多进程 base.en）。"""
import glob
import io
import os
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = r"F:\bili-index\xqc_more2"
MODEL = r"C:\bili-index\models\whisper-base-en"


def init():
    global _model
    from faster_whisper import WhisperModel
    _model = WhisperModel(MODEL, device="cpu", compute_type="int8", local_files_only=True, cpu_threads=4)


def work(item):
    bvid, wav = item
    out = os.path.join(os.path.dirname(wav), "transcript.txt")
    if os.path.exists(out):
        return bvid, -1
    for attempt in range(5):
        try:
            segs, _ = _model.transcribe(wav, language="en", vad_filter=False, beam_size=5)
            lines = [f"[{s.start:7.2f} → {s.end:7.2f}] {s.text.strip()}" for s in segs]
            io.open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
            return bvid, len(lines)
        except Exception as e:
            time.sleep(20)
    return bvid, -2


if __name__ == "__main__":
    dirs = sorted(glob.glob(os.path.join(ROOT, "BV*")))
    items = []
    for d in dirs:
        bvid = os.path.basename(d)
        m4a = os.path.join(d, bvid + ".m4a")
        wav = os.path.join(d, bvid + ".wav")
        if not os.path.exists(m4a):
            print("MISSING m4a", bvid, flush=True)
            continue
        if not os.path.exists(wav):
            subprocess.run([r"C:\Users\Lenovo\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin\ffmpeg.exe",
                            "-hide_banner", "-loglevel", "error", "-y", "-i", m4a, "-ar", "16000", "-ac", "1", wav],
                           check=False)
        items.append((bvid, wav))
    print("items:", len(items), flush=True)
    t0 = time.time()
    done = 0
    with ProcessPoolExecutor(max_workers=2, initializer=init) as ex:
        for bvid, n in ex.map(work, items):
            done += 1
            print(f"[{done}/{len(items)}] {bvid} {n} 段 ({time.time()-t0:.0f}s)", flush=True)
    print("MORE DONE", f"{time.time()-t0:.0f}s", flush=True)
