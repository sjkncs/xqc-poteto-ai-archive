#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 poteto 六条原则写进各 CLI 的长期记忆，并生成 A4 速查表 PDF。"""
import io
import os
import shutil
from datetime import datetime

HOME = os.environ["USERPROFILE"]
STAMP = "20261213"
MARKER = "AI 协作原则（poteto，2026-12）"

BLOCK = """
## AI 协作原则（poteto，2026-12）

> 出处：@poteto（Lauren Tan，Grok/xAI）的公开分享：6 张提示词卡 + "i trust my agents" 金字塔
> + B 站搬运 BV1Km1ezMEVs。长期有效，不需要用户每次重申。

1. **先复述再动手**：用大白话复述「目标 / 卡点 / 打算分几步」，把猜测点单独标出来，等确认后再做。
2. **别小修小补**：不做临时绕过的补丁式修改；先给重构思路，砍掉冗余步骤，再动手。
3. **先跑通再固化**：用最直接的步骤把任务跑通；同一个错误出现两次以上，才固化成规则/脚本/技能。
4. **词穷时让 AI 反采访**：用户表达不清时，每次只问 1 个关键问题，3–5 轮内把目标、对象、卡点挖出来，并顺手教更准确的行业表达。
5. **深挖不要拉长**：不写空话凑篇幅；每个结论说清它依赖哪个隐藏假设，必要时给一个反直觉但有依据的洞见。
6. **需求结构化成四块**：目标结果（交什么）、边界约束（不能碰什么）、验收标准（怎样算合格）、参考样例（按什么风格）。

**信任金字塔（可靠 → 不可靠）**：codebase → static analysis → verification → prose(规则/skill/本文件) → human review。
能用代码和测试约束的，不要靠写长规则。

**验证优先于逐行审查**：禁掉 agent 常错的模式，把 CI/测试/类型检查放前面，然后放手让它合并。
**定期审计本文件**：能被 lint/测试表达的规则，删文字改机制；新增长规则前先做对照，而不是越多越好。
"""

# 1) 三个已有的记忆文件
TARGETS = [
    (os.path.join(HOME, ".codex", "AGENTS.md"), "Codex"),
    (os.path.join(HOME, ".claude", "CLAUDE.md"), "Claude Code"),
    (os.path.join(HOME, ".grokbot", "AGENTS.md"), "Grok Bot"),
]
# 2) Gemini / Antigravity 全局记忆（不存在则创建）
GEM = os.path.join(HOME, ".gemini", "GEMINI.md")

report = []
for path, name in TARGETS:
    if not os.path.exists(path):
        report.append((name, path, "不存在，跳过"))
        continue
    shutil.copyfile(path, path + f".bak-{STAMP}")
    text = io.open(path, encoding="utf-8").read()
    if MARKER in text:
        report.append((name, path, "已存在，未重复写入"))
        continue
    io.open(path, "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n" + BLOCK)
    report.append((name, path, f"已追加（{len(text)} → {os.path.getsize(path)} 字节，备份 .bak-{STAMP}）"))

# Gemini / Antigravity
if os.path.exists(GEM):
    shutil.copyfile(GEM, GEM + f".bak-{STAMP}")
    text = io.open(GEM, encoding="utf-8").read()
    if MARKER in text:
        report.append(("Gemini/Antigravity", GEM, "已存在，未重复写入"))
    else:
        io.open(GEM, "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n" + BLOCK)
        report.append(("Gemini/Antigravity", GEM, "已追加"))
else:
    os.makedirs(os.path.dirname(GEM), exist_ok=True)
    io.open(GEM, "w", encoding="utf-8", newline="\n").write("# GEMINI.md\n" + BLOCK)
    report.append(("Gemini/Antigravity", GEM, "新建并写入"))

for name, path, status in report:
    print(f"{name:18s} {status}\n                   {path}")

# ---------------- A4 速查表 PDF ----------------
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONT = "MSYH"
for cand in (r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\msyh.ttf", r"C:\Windows\Fonts\simhei.ttf"):
    if os.path.exists(cand):
        try:
            pdfmetrics.registerFont(TTFont(FONT, cand, subfontIndex=0) if cand.endswith(".ttc") else TTFont(FONT, cand))
            break
        except Exception:
            continue

OUT = os.path.join(HOME, "Desktop", "poteto_六条原则_A4速查表.pdf")
W, H = A4
c = canvas.Canvas(OUT, pagesize=A4)

INK = (0.09, 0.10, 0.11)
GREY = (0.42, 0.45, 0.48)
ACC = (0.72, 0.30, 0.16)

c.setFillColorRGB(*INK)
c.setFont(FONT, 22)
c.drawString(18 * mm, H - 24 * mm, "AI 协作六条原则")
c.setFont(FONT, 10.5)
c.setFillColorRGB(*GREY)
c.drawString(18 * mm, H - 31 * mm, "来源：@poteto（Lauren Tan，Grok/xAI）公开分享 · 6 张提示词卡 + 信任金字塔")

cards = [
    ("01  先复述再动手", "用大白话复述：目标 / 卡点 / 分几步；猜测点单独标出来，等确认。", "省返工最便宜的一步"),
    ("02  别小修小补", "禁止创可贴式补丁；从底层结构重排，先给重构思路再动手。", "快 100 倍，不是快一点"),
    ("03  先跑通再固化", "先用最土的办法跑通；同一个错误出现两次以上才固化成规则/脚本。", "规则是负债"),
    ("04  词穷时让 AI 反采访", "一次只问 1 个关键问题，3–5 轮挖出目标/对象/卡点，顺手教术语。", "最后产出可执行提示词"),
    ("05  深挖，不要拉长", "不扩写凑字数；指出隐藏假设，给 1 个反直觉洞见，直接给硬结论。", "篇幅 ≠ 深度"),
    ("06  需求结构化成四块", "目标结果 / 边界约束 / 验收标准 / 参考样例。", "语言就是新的魔法"),
]

y = H - 44 * mm
for idx, (title, body, tag) in enumerate(cards):
    c.setFillColorRGB(0.97, 0.96, 0.94)
    c.roundRect(16 * mm, y - 22 * mm, W - 32 * mm, 20 * mm, 2 * mm, stroke=0, fill=1)
    c.setFillColorRGB(*ACC)
    c.setFont(FONT, 12.5)
    c.drawString(20 * mm, y - 6 * mm, title)
    c.setFillColorRGB(*INK)
    c.setFont(FONT, 9.6)
    c.drawString(20 * mm, y - 11.6 * mm, body)
    c.setFillColorRGB(*GREY)
    c.setFont(FONT, 8.4)
    c.drawString(20 * mm, y - 16.6 * mm, "→ " + tag)
    y -= 24.5 * mm

# 金字塔
py_top = y - 4 * mm
c.setFillColorRGB(*INK)
c.setFont(FONT, 12)
c.drawString(18 * mm, py_top, "信任金字塔（上=可靠，下=不可靠）")
layers = [
    ("codebase", "好的 API 设计 / 架构 / 重构", 0.78),
    ("static analysis", "lint · 类型 · 编译 · 测试 · CI", 0.84),
    ("verification", "形式化验证 · 运行时检查", 0.90),
    ("prose", "规则 · skill · AGENTS.md", 0.96),
    ("human review", "人工审查（最后一道，也最贵）", 1.0),
]
bx, bw = 24 * mm, 96 * mm
ty = py_top - 6 * mm
for i, (label, note, shade) in enumerate(layers):
    w = bw * shade
    c.setFillColorRGB(0.90 - i * 0.05, 0.91 - i * 0.05, 0.92 - i * 0.05)
    c.rect(bx + (bw - w) / 2, ty - 9 * mm, w, 8.2 * mm, stroke=0, fill=1)
    c.setFillColorRGB(*INK)
    c.setFont(FONT, 9.2)
    c.drawCentredString(bx + bw / 2, ty - 4.4 * mm, label)
    c.setFillColorRGB(*GREY)
    c.setFont(FONT, 7.6)
    c.drawString(bx + bw + 6 * mm, ty - 4.4 * mm, note)
    ty -= 9.6 * mm

c.setFillColorRGB(0.36, 0.38, 0.40)
c.setFont(FONT, 8.6)
c.drawString(18 * mm, ty - 4 * mm, "能用代码和测试约束的，不要靠写长规则；规则越多越不可靠。")
c.drawString(18 * mm, ty - 9 * mm, "定期审计：能被 lint/测试表达的规则，删文字改机制；新增长规则前先做对照。")

c.setFillColorRGB(*GREY)
c.setFont(FONT, 7.6)
c.drawRightString(W - 18 * mm, 12 * mm, "2026-12-13 · 已写入 Codex / Claude Code / Grok Bot / Gemini·Antigravity / DSH 的长期记忆")
c.showPage()
c.save()
print("\nA4 速查表 →", OUT, f"({os.path.getsize(OUT)/1024:.0f} KB)")
