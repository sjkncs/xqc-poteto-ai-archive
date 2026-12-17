#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把"参考图 + persistent mode + 多视角验收 + 站会"写进各工具长期记忆。"""
import io
import os

HOME = os.environ["USERPROFILE"]
STAMP = "20261216c"
MARKER = "参考图、persistent mode 与多代理站会（xQc/土豆姐，2026-12）"

BLOCK = """
## 参考图、persistent mode 与多代理站会（xQc/土豆姐，2026-12）

> 来源：xQc 与土豆姐的直播切片（一摩尔炸鸡翅搬运，10 段已转写）。

1. **参考图 > 文字**：要还原某种视觉风格，给参考图并说"照着这张复刻"，比堆形容词准。
2. **不会术语就直接问模型**："我不知道图形/这个领域术语，先告诉我术语和含义"，是合法且高效的一步。
3. **persistent mode**：明确写"质量没达到这个参照之前不要停"，用于需要反复迭代的视觉/质量任务。
4. **多视角验收**：3D/视觉产物必须看侧面与背面，正面好看可能只是"纸板贴片"。
5. **多代理要站会**：开完后每 N 分钟要一次进度汇报（谁在做什么、卡在哪、交付了什么证据）。
6. **串行任务不要 swarm**：拆不开的任务 swarm 反而慢，agent 互相对话本身有通信开销；渲染/建模吃本地算力，与云端 agent 数无关。
"""

TARGETS = [
    os.path.join(HOME, ".dsh", "AGENTS.md"),
    os.path.join(HOME, ".codex", "AGENTS.md"),
    os.path.join(HOME, ".claude", "CLAUDE.md"),
    os.path.join(HOME, ".grokbot", "AGENTS.md"),
    os.path.join(HOME, ".gemini", "GEMINI.md"),
    os.path.join(HOME, ".antigravity", "AGENTS.md"),
    os.path.join(HOME, ".antigravity", "rules.md"),
]

for p in TARGETS:
    if not os.path.exists(p):
        print("跳过（不存在）", p)
        continue
    text = io.open(p, encoding="utf-8").read()
    if MARKER in text:
        print("已存在", p)
        continue
    with io.open(p, "rb") as f:
        data = f.read()
    with io.open(p + f".bak-{STAMP}", "wb") as f:
        f.write(data)
    io.open(p, "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n" + BLOCK)
    print("已追加", p, f"({len(text)} → {os.path.getsize(p)})")
