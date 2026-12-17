$ErrorActionPreference = 'Continue'
$root = 'F:\bili-index\xqc_more2'
New-Item -ItemType Directory -Force -Path $root | Out-Null
$yt = "$env:USERPROFILE\AppData\Local\Programs\Python\Python311\Scripts\yt-dlp.exe"
$ids = Get-Content 'F:\bili-index\xqc_more2_bvids.txt' -Encoding utf8 | Where-Object { $_.Trim() -ne '' }

foreach ($id in $ids) {
  $id = $id.Trim()
  $dir = Join-Path $root $id
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  $m4a = Join-Path $dir "$id.m4a"
  if (-not (Test-Path -LiteralPath $m4a)) {
    & $yt --no-playlist -f 'ba[abr<=84]/ba' --retries 8 --fragment-retries 8 -o $m4a "https://www.bilibili.com/video/$id" 2>&1 | Select-Object -Last 1 | ForEach-Object { "$id : $_" }
  }
  $ok = Test-Path -LiteralPath $m4a
  "$id audio=$ok"
}
"ALL DOWNLOADED"
