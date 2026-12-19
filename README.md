# xQc × poteto × Thariq · AI 协作素材归档

> 2026-12-12 ～ 17 在 B 站抓取、转写、整理的 AI 协作素材：xQc 用 AI 做游戏的全过程、Grok 负责人 poteto（Lauren Tan）的 6 张提示词卡与演讲、OpenAI Thariq（Tibo）的现场联动。

**一句话**：别当保姆——先把需求说清（复述 + 四块）、把领域词给足（术语墙）、把验收交给实测证据（录屏 / 状态机 / 盲测）；能搬进 CI / lint / 测试的规则，别留在文字里。

## 直接看什么

| 目的 | 打开 |
| --- | --- |
| 一页看完方法论（PDF） | [AI协作方法论_A4速查表_20261217.pdf](assets/AI协作方法论_A4速查表_20261217.pdf) |
| 方法论全文（含出处） | [docs/00_总纲_AI协作方法论_20261217.md](docs/00_总纲_AI协作方法论_20261217.md) |
| poteto 的 6 张提示词卡（原图） | [screenshots/poteto/](screenshots/poteto/) |
| poteto 六条方法论文本 | [docs/01_poteto_AI协作方法论_20261212.md](docs/01_poteto_AI协作方法论_20261212.md) |
| 84 分钟直播联动（poteto + Thariq 教 xQc） | [docs/04_xQc_土豆姐_Thariq_84分钟联动_20261216.md](docs/04_xQc_土豆姐_Thariq_84分钟联动_20261216.md) |
| B 站视频地图（6 个 UP） | [docs/06_B站_xQc_土豆姐_Tibo_视频地图_20261216.md](docs/06_B站_xQc_土豆姐_Tibo_视频地图_20261216.md) |
| 80 段 xQc AI 切片目录 | [docs/CATALOG.md](docs/CATALOG.md) |
| 所有字幕 | [transcripts/](transcripts/) |
| 全部 118 集合集目录 | [data/season_full_all.json](data/season_full_all.json) · [data/catalog.csv](data/catalog.csv) |
| 复现脚本 | [tools/](tools/) |

## 目录结构

```
.
├─ README.md
├─ docs/                     11 篇整理笔记 + CATALOG.md
│  ├─ 00_总纲_AI协作方法论_20261217.md
│  ├─ 01_poteto_AI协作方法论_20261212.md
│  ├─ 02_xQc_史上最强提示词_20261216.md
│  ├─ 03_xQc_土豆姐_十段AI协作实录_20261216.md
│  ├─ 04_xQc_土豆姐_Thariq_84分钟联动_20261216.md
│  ├─ 05_土豆姐_AGENTS审计与3000PR_两条解读_20261216.md
│  ├─ 06_B站_xQc_土豆姐_Tibo_视频地图_20261216.md
│  ├─ 07_枣枣qkv_xQc用AI做游戏_全8集_20261217.md
│  ├─ 08_xQc_AI切片_剩余29段_字幕补齐_20261217.md
│  ├─ 09_xQc_AI切片_第二批39段_全118集补齐_20261217.md
│  ├─ 10_AI协作提示词索引.md
│  └─ CATALOG.md
├─ transcripts/
│  ├─ xqc/
│  │  ├─ slices-batch1-10/   10 段 xQc AI 切片（前 10 段）
│  │  ├─ slices-batch2-29/   29 段（第二批）
│  │  ├─ slices-batch3-39/   39 段（第三批，全 118 集补齐）
│  │  └─ long-form/          4 条：84min 联动 / 25min 合订本 / 术语墙 / skydive
│  ├─ explainers/            2 条中文解读（AGENTS 审计 + 3000 PR 演讲）
│  └─ zaozao/                枣枣qkv《xQc 用 AI 做游戏》8 集
├─ screenshots/
│  ├─ xqc-prompt/            术语墙截图 + 烧录字幕条
│  ├─ poteto/                6 张提示词卡 + 金字塔 + PR 图表
│  └─ zaozao/                62 张 4×4 截图联系表（每 30 秒一帧）
├─ data/                     118 集目录、80 条 AI 命中、catalog.csv、stats.json
├─ assets/                   A4 速查表 PDF + 预览图
├─ research/gpt-6.3-astra/   GPT-6.3 Astra 能力拆解（2026-12-18 新增）
└─ tools/                    下载 / 转写 / 抽帧 / 生成脚本
```

## 内容统计

| 类别 | 文件 | 逐句段数 |
| --- | --- | --- |
| xQc AI 切片字幕（batch1 10 + batch2 29 + batch3 39） | 78 | 2822 |
| xQc 长视频（84min 1714 段 · 25min 合订本 464 段 · 术语墙 · skydive） | 4 | 2214 |
| 中文解读（2 条） | 2 | 469 |
| 枣枣qkv 全 8 集 | 8 | 7674 |
| 截图 | 76（62 联系表 + 14 其他） | — |
| 笔记 | 11 篇 | — |
| 数据 | 118 集目录 · 80 条 AI 命中 | — |

## 这批素材讲了什么（30 秒版）

**六条基本盘**（poteto）：① 先复述再动手 ② 别小修小补 ③ 先跑通再固化 ④ 词穷时让 AI 反采访你 ⑤ 深挖不拉长 ⑥ 需求结构化成四块（目标 / 边界 / 验收 / 参考样例）。

**八阶段流水线**：对齐 → 给词（术语墙 / translator）→ 给参照（参考图 + persistent mode）→ 要野心（100×）→ 做到小（先玩法、先原型、debug 菜单）→ 分工（HQ + 站会；串行任务别 swarm）→ 验收（录屏 / 状态机 / 可复跑测试）→ 治理（规则搬进 CI/lint / 预注册盲测 / 审计 AGENTS.md）。

**信任金字塔**：codebase → static analysis → verification → prose → human review。

**反例**：183 个 `setTimeout` 被注释「合法化」；5 个 Claude 标签页当 5 个部门互相删村庄；「最小最安全的修改」教 AI 贴创可贴。

详细出处与时间戳：见 [docs/00_总纲_AI协作方法论_20261217.md](docs/00_总纲_AI协作方法论_20261217.md)。

## 延伸研究：GPT-6.3 Astra 能力拆解（2026-12-18）

| 内容 | 位置 |
| --- | --- |
| 骰子 / 高楼楼层 / 风机定位 / 手机密码 / 马赛克 / 轮盘 / 微表情 7 条视频的推理拆解 | [research/gpt-6.3-astra/README.md](research/gpt-6.3-astra/README.md) |
| 7 条逐句字幕 + 49 张 1fps 联系表 | `research/gpt-6.3-astra/transcripts/`、`screenshots/` |
| 图文版拆解（4 页 PDF，59 张关键帧） | [research/gpt-6.3-astra/steps/](research/gpt-6.3-astra/steps/) |
| **男生写提示词像 xQc 的正确方式**（14 行对照表，玩梗） | [research/xqc-prompt-parody/README.md](research/xqc-prompt-parody/README.md) |

> 结论：原生音视频 + 写代码/联网工具 + 大量候选自校验（best-of-N）；**不是 RSI**，swarm 只是放大器；很多「恐怖」来自口径与筛选。

## 来源

| 来源 | 内容 | 集数 |
| --- | --- | --- |
| B 站 UP **一摩尔炸鸡翅**《xqc 哥布林》合集 | xQc 切片（AI 相关 80 集，按标题关键词筛） | 118 集全目 → `data/season_full_all.json` |
| B 站 UP **枣枣qkv**《【全流程】xQc用AI做游戏》 | 8 集 8 小时 12 分（30–98 分钟/集） | `transcripts/zaozao/` |
| B 站 UP **Moody_bili** BV1TnCXzQE5G | 84 分钟联动：Lauren Tan + Thariq 进 xQc 直播 | `transcripts/xqc/long-form/` |
| B 站 UP **沄昼** BV1TsUgz2ER4 | 25 分钟合订本（原 YouTube cDvkGrQkSs4） | 同上 |
| B 站 UP **L 调查** BV1eQCRzMEeF | poteto「All Code Is Slop (Except Mine)」解读 | `transcripts/explainers/` |
| B 站 UP **AI随风随风** BV1ukCvzCErt | 拆解土豆姐的 AGENTS 审计提示词 | 同上 |

字幕来源：本地 faster-whisper `base.en` 对音频的英文 ASR（不是 UP 的中文字幕）。

## 证据与边界（请先读）

- **字幕是 ASR**：英文、多数 `beam=5`（内存紧张时 `beam=1` 贪心）；口语、脏话、多人同时说话处有错词；**无说话人分离**——引号只保证「场上某人说的」。
- **不是画面里的中文字幕**：UP 的「渣翻」中文字幕没有 OCR（实测裁剪字幕带 12 s/帧，全量约 49 小时，放弃）。
- **截图是 30 秒一帧**的联系表（4×4，852×480），可能错过短瞬画面。
- **数字是台上自报**：11,000 PR/月、0.47% 回退、~70% token 在验证、398 份文档 / 3.66 MB、1000 美元公司卡——均未外部审计。
- **AI 相关 80 集是按标题关键词筛的**（`AI|提示词|Astra|Claude|Codex|GPT|token|模型|agent|编程|Vibe|Grok|Tibo|…`），不是逐条内容判定；未命中的 38 集没逐条核。
- 合集真实规模 **118 集**（2026-12-17 重新拉接口确认；早期缓存只有 60 集、后来一度误记为 100 集）。

## 复现管线

1. `yt-dlp` 下音频（`ba[abr<=84]`）或 480p 视频（`100023/30033`）
2. `ffmpeg` → 16k 单声道 wav → 按 480 s 切块
3. `faster-whisper`（`models/whisper-base-en`，CPU int8，`language=en`）→ `[start → end] text` 逐句
4. 截图：`ffmpeg -vf fps=1/30` 抽帧 → `make_zaozao_sheets.py` 拼 4×4 联系表
5. 笔记：`docs/` 下 Markdown（frontmatter 类型 / tags / 日期）

脚本见 `tools/`（路径里的 `C:\bili-index` / `F:\bili-index` 是制作机上的本地路径，按需改）。

## 许可与版权

- **第三方素材**（视频原文、UP 的中文字幕翻译、截图）版权归原作者与各 UP 主所有，本仓库仅做**个人学习/研究归档**，不用于商业用途；如侵权请联系删除。
- 本仓库的**整理笔记与脚本**：笔记 CC BY 4.0、脚本 MIT，见 `LICENSE`、`NOTICE.md`。
