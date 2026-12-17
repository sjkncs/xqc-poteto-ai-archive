$ErrorActionPreference = 'Continue'
$root = 'C:\bili-index\xqc_batch'
New-Item -ItemType Directory -Force -Path $root | Out-Null
$yt = "$env:USERPROFILE\AppData\Local\Programs\Python\Python311\Scripts\yt-dlp.exe"
$ff = (Get-Command ffmpeg).Source

$ids = @(
  'BV1AMyNzEExh',  # 1000 个 Blender 会话
  'BV1R1yPzPEpd',  # 虐待 Claude 三天后转 GPT 6.3 Astra
  'BV1nGyNz1E1f',  # AI 编程比吸了还爽
  'BV1haCkzYE43',  # 本世纪最伟大的提示词工程师
  'BV1mWC1ziES2',  # GPT 爱防御
  'BV1BwC1zDEZz',  # 从第一性原理发明站会
  'BV1s1Ckz9EWu',  # 巧克力不算 3D
  'BV1pMyNzEEQp',  # Codex 调音量
  'BV1a1CDzdE16',  # 土豆姐：没必要 swarm
  'BV1LJCQzYEaw'   # 问土豆姐：6.3 Astra 的视频是真的吗
)

foreach ($id in $ids) {
  $dir = Join-Path $root $id
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  $mp4 = Join-Path $dir "$id.mp4"
  $wav = Join-Path $dir 'audio.wav'
  if (-not (Test-Path -LiteralPath $mp4)) {
    & $yt --no-playlist -f 'bv*[height<=480]+ba/b[height<=480]/b' --merge-output-format mp4 -o $mp4 "https://www.bilibili.com/video/$id" 2>&1 | Select-Object -Last 1 | ForEach-Object { "  yt-dlp: $_" }
  }
  if ((Test-Path -LiteralPath $mp4) -and -not (Test-Path -LiteralPath $wav)) {
    & $ff -hide_banner -loglevel error -y -i $mp4 -ar 16000 -ac 1 $wav
  }
  if (Test-Path -LiteralPath $wav) {
    $mb = [math]::Round((Get-Item -LiteralPath $wav).Length / 1MB, 1)
    "OK $id  audio ${mb} MB"
  } else {
    "FAIL $id"
  }
}
