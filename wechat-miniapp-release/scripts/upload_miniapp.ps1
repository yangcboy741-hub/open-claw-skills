param(
  [Parameter(Mandatory=$true)][string]$Project,
  [Parameter(Mandatory=$true)][string]$Version,
  [Parameter(Mandatory=$true)][string]$Desc,
  [int]$Port = 9420
)
$ErrorActionPreference = 'Stop'
$cli = 'C:\Program Files (x86)\Tencent\微信web开发者工具\cli.bat'
if (!(Test-Path $cli)) { throw "WeChat DevTools CLI not found: $cli" }
& $cli upload --project $Project -v $Version -d $Desc --port $Port --lang zh
