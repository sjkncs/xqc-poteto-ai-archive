#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把"长内容切片并行"（xQc / slice-and-swarm）写进各工具长期记忆。"""
import io
import os

HOME = os.environ["USERPROFILE"]
STAMP = "20261216b"
MARKER = "长内容切片并行（xQc，2026-12）"

BLOCK = """
## 长内容切片并行（xQc，2026-12）

> 来源：xQc 看 OpenAI 的 agent 演示（B 站 BV1uvm2zQE8h / BV15KmmzhEqG，一摩尔炸鸡翅搬运转写）。

1. **切片 + 并行**：长视频/长文档里找某个东西，别让一个 agent 一秒秒拖进度条；
   把内容切成小块（如视频 1 秒/块），分发给多个 agent 各看一块，只回传命中者。
2. **先算账再 swarm**：swarm 的成本是 token 与合并；先估总量与并发上限，能串行扫完就别并行。
3. **跨块上下文会丢**：同一人物/事件跨镜头、跨段落的关联需要二次汇总或人工核验，
   并行只适合"定位/检索"，不适合需要全局理解的判断。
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
