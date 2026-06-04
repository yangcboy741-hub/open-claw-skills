param(
  [Parameter(Mandatory=$true)][string]$Project,
  [string]$OutZip = 'worker-salary-miniapp-clean.zip'
)
$ErrorActionPreference = 'Stop'
if (!(Test-Path $Project)) { throw "Project not found: $Project" }
$required = @('app.json','app.js','project.config.json','sitemap.json','pages\index\index.js','pages\index\index.wxml','pages\index\index.wxss')
foreach ($r in $required) {
  $p = Join-Path $Project $r
  if (!(Test-Path $p)) { throw "Missing required file: $r" }
}
node --check (Join-Path $Project 'pages\index\index.js')
node -e "const fs=require('fs'); for (const f of ['app.json','project.config.json','sitemap.json','pages/index/index.json']) JSON.parse(fs.readFileSync(process.argv[1]+'/'+f,'utf8')); console.log('json ok')" $Project
if (Test-Path $OutZip) { Remove-Item $OutZip -Force }
Compress-Archive -Path (Join-Path $Project '*') -DestinationPath $OutZip -Force
Get-Item $OutZip | Select-Object FullName,Length,LastWriteTime
