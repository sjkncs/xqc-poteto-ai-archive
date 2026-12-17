#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 poteto 演讲的两个关键做法写进各工具长期记忆。"""
import io
import os

HOME = os.environ["USERPROFILE"]
STAMP = "20261216e"
MARKER = "验证即证据：录屏、状态机与预注册盲测（poteto 演讲，2026-12）"

BLOCK = """
## 验证即证据：录屏、状态机与预注册盲测（poteto 演讲，2026-12）

> 来源：AI Engineer Code Summit（2026-11-11）poteto 演讲的中文解读（B 站 BV1eQCRzMEeF、BV1ukCvzCErt）。

1. **验收要证据，不要自述**：说"修好了"不算，给录屏、真实按下的按钮、状态机图或能复跑的测试。
2. **预注册盲测**：保留一段规则前，先定三组（全量/仅领域/空白）× 各跑 3 次，抹掉组名让独立模型盲打分，
   并在实验前写死"赢几分才留"。事后画线算作弊，赢不过干净组就删。
3. **规则搬家**：能从 AGENTS.md 等文字搬进 CI/lint/类型/属性测试的，一律搬走并删原文字。
4. **注释是负债**：过期的注释会被下一个 agent 当权威（真实事故：183 个 setTimeouts 被"合法化"）。
   能用命名、类型、错误信息表达的，别靠注释。
5. **数字口径**：台上数字来自团队自报（11k PR/月、0.47% 回退、~70% token 花在验证），未外部审计。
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
