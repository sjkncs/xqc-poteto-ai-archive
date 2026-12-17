#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AI 协作方法论 A4 速查表（poteto × xQc × Thariq）。"""
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, HRFlowable, KeepTogether)

OUT = r"C:\Users\Lenovo\Desktop\AI协作方法论_A4速查表_20261217.pdf"

pdfmetrics.registerFont(TTFont("MSYH", r"C:\Windows\Fonts\msyh.ttc", subfontIndex=0))
pdfmetrics.registerFont(TTFont("MSYHB", r"C:\Windows\Fonts\msyhbd.ttc", subfontIndex=0))

INK = colors.HexColor("#1c2430")
SUB = colors.HexColor("#5b6776")
ACC = colors.HexColor("#b4531f")      # one accent
ACC2 = colors.HexColor("#1f5f7a")
LINE = colors.HexColor("#c9d0d8")
BG = colors.HexColor("#f4f1ec")

st_title = ParagraphStyle("t", fontName="MSYHB", fontSize=21, leading=26, textColor=INK, spaceAfter=1)
st_sub = ParagraphStyle("s", fontName="MSYH", fontSize=8, leading=11.5, textColor=SUB)
st_lead = ParagraphStyle("l", fontName="MSYH", fontSize=9, leading=13, textColor=INK)
st_h = ParagraphStyle("h", fontName="MSYHB", fontSize=11, leading=14, textColor=ACC, spaceBefore=6, spaceAfter=3)
st_body = ParagraphStyle("b", fontName="MSYH", fontSize=8.6, leading=12, textColor=INK)
st_small = ParagraphStyle("sm", fontName="MSYH", fontSize=7.2, leading=9.6, textColor=SUB)
st_cell = ParagraphStyle("c", fontName="MSYH", fontSize=8.2, leading=11, textColor=INK)
st_cellb = ParagraphStyle("cb", fontName="MSYHB", fontSize=8.2, leading=11, textColor=INK)
st_num = ParagraphStyle("n", fontName="MSYHB", fontSize=12, leading=13, textColor=ACC, alignment=TA_LEFT)

story = []


def hr(color=LINE, w=0.6, sb=2, sa=4):
    story.append(HRFlowable(width="100%", thickness=w, color=color, spaceBefore=sb, spaceAfter=sa))


# ---------- header ----------
story.append(Paragraph("AI 协作方法论 · A4 速查表", st_title))
story.append(Paragraph("poteto（Grok） × xQc × Thariq（OpenAI Codex）｜ 2026-12-17 ｜ 依据 7 篇 vault 笔记（B 站搬运 + ASR 转写）", st_sub))
hr(ACC, 1.4, 4, 6)

lead = ("<b>一句话：别当保姆。</b>先把需求说清（复述 + 四块）→ 把领域词给足（术语墙）→ 给参考图与参照 → "
        "要一个夸张的目标（100×）→ 先玩法、先原型 → 分工 + 站会 → 验收交<b>实测证据</b>（录屏 / 状态机 / 测试）→ "
        "能把规则搬进 CI / lint / 测试的，就别写在文字里。")
story.append(Paragraph(lead, st_lead))
story.append(Spacer(1, 5))

# ---------- 六条基本盘 ----------
story.append(Paragraph("六条基本盘（已进 7 处长期记忆）", st_h))
rows = [
    ["1", "<b>先复述，再动手</b>", "用大白话讲「目标 / 卡点 / 怎么分步」，猜测点单独标出"],
    ["2", "<b>别小修小补</b>", "不做临时绕过；先给重构思路，砍掉冗余步骤，再动手"],
    ["3", "<b>先跑通再固化</b>", "先用最直接的步骤跑通；同一错误出现两次以上才写成规则 / 脚本"],
    ["4", "<b>词穷就让 AI 采访你</b>", "一次只问 1 个关键问题，3–5 轮内把目标、对象、卡点挖出来"],
    ["5", "<b>深挖，不要拉长</b>", "每个结论说清它依赖哪个隐藏假设；必要时给一个反直觉但有依据的洞见"],
    ["6", "<b>需求先结构化成四块</b>", "目标结果 / 边界约束 / 验收标准 / 参考样例"],
]
data = [[Paragraph(r[0], st_num), Paragraph(r[1], st_cellb), Paragraph(r[2], st_cell)] for r in rows]
t = Table(data, colWidths=[7 * mm, 41 * mm, 134 * mm], rowHeights=None)
t.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE),
    ("TOPPADDING", (0, 0), (-1, -1), 2.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
    ("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 2),
]))
story.append(t)

# ---------- 八阶段流水线 ----------
story.append(Paragraph("八阶段流水线（每步带出处）", st_h))
pipe = [
    ["① 对齐", "一行提示词：「<b>用你自己的话复述一遍，你认为我的目标是什么、要解决什么问题</b>」", "poteto 演讲"],
    ["② 给词", "<b>术语墙</b>：先把领域术语列全再提需求；不会术语就问模型；<b>translator</b> 把口语改写成专业 prompt（保留原意）", "BV15KmmzhEqG · 84min 3:11 / 41:05"],
    ["③ 给参照", "<b>参考图</b> + 「照着这张复刻」；<b>persistent mode</b>：「质量没到这个参照之前不要停」", "84min 2:22 / 5:32"],
    ["④ 要野心", "「提速 100 倍 / 不坏功能删掉一半代码 / 每个 bug 变属性测试」——逼它放弃创可贴", "poteto 演讲"],
    ["⑤ 做到小", "先玩法后画面；先要 3–5 个粗糙原型再选；自建 debug 菜单；多视角验收", "84min 25:05 / 27:54 / 72:13"],
    ["⑥ 分工", "<b>HQ 模式</b>：只排优先级、汇总进度；每 N 分钟<b>站会</b>要进度；<b>串行任务别 swarm</b>", "站会切片 · 土豆姐 26s · 84min 78:24"],
    ["⑦ 验收", "说「修好了」不算：<b>录屏、真按按钮、状态机图、可复跑测试</b>；正脸好看≠合格（看侧/背面）", "演讲 ·「巧克力不算 3D」"],
    ["⑧ 治理", "规则搬进 <b>CI / lint / 类型 / 属性测试</b> 后删原文；<b>预注册盲测</b>；定期审计 AGENTS.md", "BV1ukCvzCErt · BV1eQCRzMEeF"],
]
data = [[Paragraph(a, st_cellb), Paragraph(b, st_cell), Paragraph(c, st_small)] for a, b, c in pipe]
t = Table(data, colWidths=[13 * mm, 125 * mm, 44 * mm])
t.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("BACKGROUND", (0, 0), (0, -1), BG),
    ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE),
    ("TOPPADDING", (0, 0), (-1, -1), 2.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8),
    ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 2),
]))
story.append(t)

# ---------- 金字塔 + 治理 ----------
story.append(Paragraph("信任金字塔与治理", st_h))
box = [
    [Paragraph("<b>codebase → static analysis → verification → prose → human review</b>", st_cell),
     Paragraph("能用代码和测试约束的，不要靠写长规则；规则越多越不可靠。", st_small)],
    [Paragraph("<b>规则搬家</b>：能从 AGENTS.md 搬进 CI / lint / 类型的，一律搬走并删原文字。"
               "<b>预注册盲测</b>：三组（全量 / 仅领域 / 空白）× 各 3 次，抹组名盲打分，实验前写死「赢几分才留」。", st_cell),
     Paragraph("审计实测：398 份文档 / 3.66 MB；分类 = 可删 / 可机械化 / 要精简", st_small)],
    [Paragraph("<b>注释是负债</b>：183 个 <font face='Courier'>setTimeout</font> 被一条「看起来很有道理」的注释合法化，下一任 agent 照抄。", st_cell),
     Paragraph("能用命名 / 类型 / 错误信息表达的，别靠注释。", st_small)],
]
t = Table(box, colWidths=[125 * mm, 57 * mm])
t.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("BOX", (0, 0), (-1, -1), 0.5, ACC2),
    ("INNERGRID", (0, 0), (-1, -1), 0.3, LINE),
    ("BACKGROUND", (1, 0), (1, -1), colors.HexColor("#eef3f6")),
    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
]))
story.append(t)

# ---------- 反例 + 数字 ----------
story.append(Paragraph("反例与数字", st_h))
left = [
    Paragraph("反例（来自实录）", st_cellb),
    Paragraph("• 5 个 Claude 标签页 = 5 个「部门」：互相删村庄、抢活，追责就服软 —— <b>swarm 不是组织</b>", st_cell),
    Paragraph("• 「给我最小最安全的修改」→ 到处贴创可贴 —— 提示词要带一点「<b>妄想</b>」", st_cell),
    Paragraph("• 让两个 agent 互相评审 —— 多半是空谈白烧 token，不如实测", st_cell),
    Paragraph("• 写「给我 100 倍提速」比写「最小修改」更能逼出真正的重构", st_cell),
]
right = [
    Paragraph("数字（台上自报，未外部审计）", st_cellb),
    Paragraph("• 11,000 PR / 月 · 227 名贡献者 · 她个人 ~3,000 PR", st_cell),
    Paragraph("• 回退率 0.47% · 软体启动/打字速度比 5 月基准更快", st_cell),
    Paragraph("• 约 70% 的 token 预算花在<b>验证</b>上", st_cell),
    Paragraph("• 公司卡充值 1000 美元 · 398 份文档 / 3.66 MB · 183 个定时器", st_cell),
]
t = Table([[left, right]], colWidths=[93 * mm, 89 * mm])
t.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LINEABOVE", (0, 0), (-1, 0), 0.4, LINE),
    ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE),
    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
]))
story.append(t)

hr(ACC, 1.0, 6, 3)
story.append(Paragraph(
    "边界：素材来自 B 站搬运 / UP 转述与 ASR（base.en，beam=1），<b>非原始演讲</b>；数字为台上自报，未外部审计；时间戳 ±2 s；ASR 有错词、无说话人分离。"
    "参考笔记：poteto_AI协作方法论_20261212 · xQc_史上最强提示词_20261216 · xQc_土豆姐_十段AI协作实录_20261216 · "
    "xQc_土豆姐_Thariq_84分钟联动_20261216 · 土豆姐_AGENTS审计与3000PR_两条解读_20261216 · B站_xQc_土豆姐_Tibo_视频地图_20261216 · "
    "枣枣qkv_xQc用AI做游戏_全8集_字幕截图_20261217 · AI协作方法论总纲_20261217", st_small))

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm,
                      topMargin=12 * mm, bottomMargin=10 * mm,
                      title="AI 协作方法论 A4 速查表", author="DSH")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="p", frames=[frame])])
doc.build(story)
print("PDF:", OUT, end=" ")
import os
print(os.path.getsize(OUT), "bytes")
