#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从缓存文本里按 BVID 顺序抽合集条目（标题取最近的前置 title，播放量取后置 view）。"""
import io
import json
import re

SPILL = r"C:\Users\Lenovo\AppData\Local\Temp\dsh-spill-lhpw2C\session-410070e09245\7a36dec23ff9-web_fetch.txt"
OUT = r"C:\bili-index\xqc_batch\season_ai.json"
OUT_ALL = r"C:\bili-index\xqc_batch\season_all.json"

raw = io.open(SPILL, encoding="utf-8", errors="replace").read()
# 只取合集 episodies 区域：从 ugc_season 开始
start = raw.find('"ugc_season"')
if start < 0:
    start = 0
body = raw[start:]

rows = {}
for m in re.finditer(r'"bvid":"(BV[0-9A-Za-z]{10})"', body):
    bvid = m.group(1)
    if bvid in rows:
        continue
    pre = body[max(0, m.start() - 4000):m.start()]
    titles = re.findall(r'"title":"((?:[^"\\]|\\.)*)"', pre)
    title = titles[-1] if titles else ""
    post = body[m.end():m.end() + 800]
    dv = re.search(r'"duration":(\d+)', post)
    vv = re.search(r'"view":(\d+)', post)
    rows[bvid] = {
        "bvid": bvid,
        "title": bytes(title, "utf-8").decode("unicode_escape", errors="replace") if "\\u" in title else title,
        "duration": int(dv.group(1)) if dv else None,
        "view": int(vv.group(1)) if vv else None,
    }

allrows = list(rows.values())
io.open(OUT_ALL, "w", encoding="utf-8").write(json.dumps(allrows, ensure_ascii=False, indent=1))
kw = re.compile(r"AI|提示词|土豆姐|Astra|swarm|Claude|Codex|GPT|token|模型|智能体|agent|编程|开源|OpenAI|Grok|Tibo|Vibe|PR|MCP|LLM")
ai = [r for r in allrows if kw.search(r["title"])]
io.open(OUT, "w", encoding="utf-8").write(json.dumps(ai, ensure_ascii=False, indent=1))
print(f"抽取 {len(allrows)} 条，AI 相关 {len(ai)} 条")
for r in sorted(ai, key=lambda x: -(x["duration"] or 0))[:30]:
    print(f"  {r['bvid']}  {r['duration']}s  {r['view']}  {r['title'][:70]}")
