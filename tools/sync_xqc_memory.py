#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 xQc 术语墙 + HQ 编排写进各工具长期记忆（与 poteto 六条同处）。"""
import io
import os

HOME = os.environ["USERPROFILE"]
STAMP = "20261216"
MARKER = "术语墙提示词（xQc，2026-12）"

BLOCK = """
## 术语墙提示词（xQc，2026-12）

> 来源：xQc 向土豆姐取经后给 AI 的"史上最强提示词"（B 站 BV15KmmzhEqG）。
> 做法：自然语言说玩法需求 + 贴一整份领域术语清单（渲染/动画/VFX/音频/流送/性能），让 agent 逐项覆盖。

1. **术语墙**：用户给领域时，先把该领域的一整套术语列全（哪怕几十上百条），再提需求。
   模型按术语逐项实现，细节覆盖度明显高于一句"做个好玩的游戏"。
2. **HQ 多会话**：主会话只做"总部"——收方向、排优先级、识别依赖、汇总子会话进度；
   只按用户授权向其他会话发指令。子会话各自汇报，不互相指挥。
3. **术语 ≠ 验收**：清单再长也必须配可运行判据（编译通过、离线测试、帧预算、性能分析），
   否则只是"听起来很厉害"。

已知风险：术语墙容易导致"堆功能"而非"做对体验"；每项都要有可验证的完成状态。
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
