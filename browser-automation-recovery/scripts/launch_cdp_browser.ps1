param(
  [string]$Url = 'about:blank',
  [int]$Port = 9224,
  [string]$ProfileName = 'wechat-mp-relay-profile',
  [string]$Browser = 'edge'
)
$ErrorActionPreference = 'Stop'
if ($Browser -eq 'edge') {
  $exe = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
  if (!(Test-Path $exe)) { $exe = 'C:\Program Files\Microsoft\Edge\Application\msedge.exe' }
} else {
  $exe = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
}
$profile = Join-Path $env:USERPROFILE ".openclaw\browser\$ProfileName"
$args = @(
  "--remote-debugging-port=$Port",
  "--user-data-dir=$profile",
  '--no-first-run',
  '--no-default-browser-check',
  $Url
)
Start-Process $exe -ArgumentList $args
Start-Sleep -Seconds 3
Invoke-RestMethod "http://127.0.0.1:$Port/json/list" | Select-Object title,url,type,id,webSocketDebuggerUrl | ConvertTo-Json -Depth 5
