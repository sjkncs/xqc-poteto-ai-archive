#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""低内存稳健版：单进程逐块转写 ep3（beam=1，失败就等内存再试）。"""
import glob
import io
import os
import time
import traceback

from faster_whisper import WhisperModel

ROOT = r"F:\bili-index\bili_zaozao"
MODEL = r"C:\bili-index\models\whisper-base-en"
EPS = ["ep4", "ep5", "ep6", "ep7", "ep8"]  # 顺序处理

log = io.open(r"C:\bili-index\zaozao_retry.log", "a", encoding="utf-8")

def say(msg):
    log.write(time.strftime("%H:%M:%S ") + msg + "\n")
    log.flush()

while True:
    try:
        model = WhisperModel(MODEL, device="cpu", compute_type="int8", local_files_only=True, cpu_threads=4)
        break
    except Exception as e:
        say("model load fail: " + str(e)[:120])
        time.sleep(30)

for ep in EPS:
    files = sorted(glob.glob(os.path.join(ROOT, ep, "c_[0-9][0-9][0-9].wav")))
    for f in files:
        out = f[:-4] + ".txt"
        if os.path.exists(out):
            continue
        idx = int(os.path.basename(f)[2:5])
        off = idx * 480.0
        for attempt in range(20):
            try:
                segs, _ = model.transcribe(f, language="en", vad_filter=False, beam_size=1)
                lines = [f"[{off + s.start:7.2f} → {off + s.end:7.2f}] {s.text.strip()}" for s in segs]
                io.open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
                say(f"{ep} c{idx:03d} OK {len(lines)} 段")
                break
            except Exception as e:
                say(f"{ep} c{idx:03d} attempt {attempt} fail: {str(e)[:100]}")
                time.sleep(30)
        else:
            say(f"{ep} c{idx:03d} GAVE UP")
            break
    say(f"{ep} loop done")
say("ALL DONE")
log.close()
