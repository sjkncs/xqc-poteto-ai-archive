#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 84 分钟联动场提炼的新做法写进各工具长期记忆。"""
import io
import os

HOME = os.environ["USERPROFILE"]
STAMP = "20261216d"
MARKER = "84 分钟联动场补充（xQc/土豆姐/Thariq，2026-12）"

BLOCK = """
## 84 分钟联动场补充（xQc/土豆姐/Thariq，2026-12）

> 来源：B 站 BV1TnCXzQE5G（84 min，Lauren Tan + Thariq 进 xQc 直播）。

1. **先问"最垃圾的是哪、怎么修"**：让模型先诊断再动手，比"帮我改好"有效。
2. **skill 就是文字/工作流**，不是安装包；反复用的话术写成 skill。
3. **translator 模式**：把口语需求转成"游戏开发者/专业人会说"的 prompt，保留原意。
4. **先玩法、后画面**；让它先做 3–5 个粗糙原型再选；让它自建 debug 菜单调数值。
5. **描述清晰度是成败变量**：描述到"大家会想象出同一个画面"，模型才好做。
6. **已知短板**：人脸/写实人物效果明显弱于场景；别把写实人物当作验收样张。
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
