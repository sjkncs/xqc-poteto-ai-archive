$ErrorActionPreference = 'Continue'
$root = 'C:\bili-index\bili_zaozao'
New-Item -ItemType Directory -Force -Path $root | Out-Null
$yt = "$env:USERPROFILE\AppData\Local\Programs\Python\Python311\Scripts\yt-dlp.exe"
$ff = (Get-Command ffmpeg).Source

$eps = @(
  @('1', 'BV1ycC7zmEa7', 4400),
  @('2', 'BV1PxCEznEAT', 3259),
  @('3', 'BV1A9CdzdEXc', 3749),
  @('4', 'BV1UCyTzwEqr', 3246),
  @('5', 'BV1t1C2zgEZw', 2325),
  @('6', 'BV1u2C2z6EFk', 1744),
  @('7', 'BV1e5UAzgEfg', 4932),
  @('8', 'BV1xMU3z7EA3', 5864)
)

foreach ($e in $eps) {
  $n = $e[0]; $id = $e[1]
  $dir = Join-Path $root ("ep$n")
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  $mp4 = Join-Path $dir "$id.mp4"
  $m4a = Join-Path $dir "$id.m4a"
  if (-not (Test-Path -LiteralPath $mp4)) {
    & $yt --no-playlist -f '100023/30033/bv*[height<=480]' --retries 10 --fragment-retries 10 -o $mp4 "https://www.bilibili.com/video/$id" 2>&1 | Select-Object -Last 1 | ForEach-Object { "ep$n video: $_" }
  }
  if (-not (Test-Path -LiteralPath $m4a)) {
    & $yt --no-playlist -f '30232/30216' --retries 10 --fragment-retries 10 -o $m4a "https://www.bilibili.com/video/$id" 2>&1 | Select-Object -Last 1 | ForEach-Object { "ep$n audio: $_" }
  }
  $vok = Test-Path -LiteralPath $mp4
  $aok = Test-Path -LiteralPath $m4a
  "EP$n done video=$vok audio=$aok"
}
"ALL DOWNLOADED"
