param(
  [int[]]$Ports = @(9224,9223,9222,18792,18800,62030,9229)
)
$ErrorActionPreference = 'SilentlyContinue'
foreach ($p in $Ports) {
  try {
    $list = Invoke-RestMethod "http://127.0.0.1:$p/json/list" -TimeoutSec 2
    Write-Output "PORT=$p OK"
    $list | Select-Object title,url,type,id,webSocketDebuggerUrl | ConvertTo-Json -Depth 5
  } catch {
    Write-Output "PORT=$p FAIL $($_.Exception.Message)"
  }
}
