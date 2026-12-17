# tools/

制作本仓库时用的脚本（原样归档，路径是制作机本地路径，按需修改）。

| 文件 | 作用 |
| --- | --- |
| `download_xqc_batch.ps1` / `download_xqc_more.ps1` / `download_xqc_more2.ps1` | yt-dlp 下 xQc 切片音频 |
| `download_zaozao.ps1` | 下枣枣qkv 8 集（480p 视频 + 84k 音频） |
| `transcribe_xqc_more.py` / `transcribe_xqc_more2.py` | 批量转写（faster-whisper base.en） |
| `transcribe_zaozao.py` | 8 集分块 480s、多进程转写 |
| `transcribe_long.py` / `transcribe_comp.py` / `transcribe_explain.py` | 长音频 / 合订本 / 中文解读转写 |
| `transcribe_retry_seq.py` | 低内存时的单进程重试版（beam=1） |
| `make_zaozao_sheets.py` | 每 30 秒一帧 → 4×4 联系表 |
| `make_ai_method_a4.py` | 生成 A4 速查表 PDF（reportlab） |
| `parse_season.py` | 解析 B 站合集 `ugc_season` JSON |
| `sync_*_memory.py` | 把结论同步进 7 处 AI 工具长期记忆（AGENTS.md 等） |
