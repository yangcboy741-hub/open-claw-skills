---
name: edog-browser-recovery
description: Recover access to the user's real edog/current browser page when Browser Relay returns empty tabs, private/login pages fail in managed browser, or the user says edog网页识别不到/复用视频大脑工作流/当前浏览器页面/登录态页面. Use before asking the user to repeat plugin attachment. Captures the proven fallback chain for edog specifically: identify edog process/window first, recover edog Browser Relay/CDP access second, and only use local Chrome fallback after explicitly acknowledging it will not reuse edog login state.
---

# edog Browser Recovery

Use this skill when the task depends on the user's already-open edog/current browser tab, login state, private pages, or pages that failed through `web_fetch` or managed browser.

## Core rule

If the user says the error is edog/edog识别不到, the problem is edog browser access, not the target website. Do not prematurely switch to Chrome as the answer. First diagnose and recover edog itself.

Do not treat `web_fetch` failure, managed-browser 404, or `browser tabs` returning empty as proof the page is inaccessible. First assume the access method is wrong.

## Workflow

### 1. Try the real/current browser via Browser Relay once

Use the browser tool with `profile="chrome"` because Browser Relay is exposed through the Chrome-compatible relay profile.

- `browser(action="tabs", profile="chrome")`
- If tabs are visible, continue using the returned `targetId`.
- Keep the same tab for later `snapshot`/`act` calls.

### 2. If tabs are empty, treat it as an edog recovery problem

If `tabs: []` or relay not attached while the user is using edog:

- Do not keep asking the user to click the extension repeatedly.
- Do not present Chrome fallback as a fix for edog.
- Diagnose edog process/window/executable first.

On Windows PowerShell, first list visible browser windows:

```powershell
Get-Process | Where-Object { ---
name: edog-browser-recovery
description: Recover access to the user's real edog/current browser page when Browser Relay returns empty tabs, private/login pages fail in managed browser, or the user says edog网页识别不到/复用视频大脑工作流/当前浏览器页面/登录态页面. Use before asking the user to repeat plugin attachment. Captures the proven fallback chain for edog specifically: identify edog process/window first, recover edog Browser Relay/CDP access second, and only use local Chrome fallback after explicitly acknowledging it will not reuse edog login state.
---

# edog Browser Recovery

Use this skill when the task depends on the user's already-open edog/current browser tab, login state, private pages, or pages that failed through `web_fetch` or managed browser.

## Core rule

If the user says the error is edog/edog识别不到, the problem is edog browser access, not the target website. Do not prematurely switch to Chrome as the answer. First diagnose and recover edog itself.

Do not treat `web_fetch` failure, managed-browser 404, or `browser tabs` returning empty as proof the page is inaccessible. First assume the access method is wrong.

## Workflow

### 1. Try the real/current browser via Browser Relay once

Use the browser tool with `profile="chrome"` because Browser Relay is exposed through the Chrome-compatible relay profile.

- `browser(action="tabs", profile="chrome")`
- If tabs are visible, continue using the returned `targetId`.
- Keep the same tab for later `snapshot`/`act` calls.

### 2. If tabs are empty, do not loop on the same failure

If `tabs: []` or relay not attached:

- Briefly acknowledge that Relay did not see the edog tab.
- Do not keep asking the user to click the extension repeatedly.
- Move to local browser/CDP discovery.

### 3. Discover existing Chromium/edog debugging endpoints

On Windows PowerShell, inspect running browser-like processes and remote debugging ports:

```powershell
Get-CimInstance Win32_Process |
  Where-Object { $_.Name -match 'edog|chrome|msedge|browser' -or $_.CommandLine -match 'remote-debugging-port|edog|chrome|msedge' } |
  Select-Object Name,ProcessId,CommandLine
```

Then probe likely DevTools endpoints:

```powershell
$ports = 18792,18800,9223,9222,9229,62030
foreach($p in $ports){
  try { Invoke-RestMethod "http://127.0.0.1:$p/json/list" -TimeoutSec 2 | ConvertTo-Json -Depth 5; "PORT=$p OK" }
  catch { "PORT=$p FAIL" }
}
```

If a `/json/list` endpoint returns targets, use the target URL/title to identify the right page.

### 4. Only then consider the 视频大脑 fallback

Chrome fallback is not an edog fix. Use it only when:

- the user allows a separate browser session, or
- the page is public/reproducible and does not require edog login state, or
- edog cannot expose a Relay/CDP target after diagnosis.

Always say clearly: "This fallback will not reuse edog login state."

### 5. Reuse the proven 视频大脑 fallback

If real edog cannot be attached but the task can be reproduced in a controlled browser:

1. Use bundled local AutoClaw extension before external downloads:
   - `D:\app\AutoClaw\resources\chrome-ext\autoclaw-chrome-0.0.8.crx`
   - unpacked extension often exists at `C:\Users\yangc\.openclaw\browser-relay-extension-unpacked`
2. Launch local Chrome with a dedicated profile and CDP port, e.g. `9223`.
3. Open the target URL in that browser.
4. Use CDP `/json/list` and page targets to inspect/read/control the page.

Example launch pattern:

```powershell
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
$profile = "$env:USERPROFILE\.openclaw\browser\edog-recovery-profile"
$ext = "$env:USERPROFILE\.openclaw\browser-relay-extension-unpacked"
Start-Process $chrome -ArgumentList @(
  '--remote-debugging-port=9223',
  "--user-data-dir=$profile",
  "--load-extension=$ext",
  '--no-first-run',
  '--no-default-browser-check',
  'https://example.com'
)
```

Then inspect:

```powershell
Invoke-RestMethod 'http://127.0.0.1:9223/json/list'
```

### 6. When login state is required

If the page only works in the user's already-logged-in edog session:

- Do not claim success from a fresh browser profile.
- Use fresh Chrome only for public/reproducible pages.
- For logged-in pages, either attach the existing edog tab through Relay/CDP or ask for the minimum necessary user action once.

Ask only one precise action, e.g.:

> 请在当前 edog 登录页面点一次 OpenClaw Browser Relay 图标，让它显示 ON；我不会再让你重复点。若仍失败，我会改走 CDP/本地诊断。

### 7. User communication

Be direct. If the user is frustrated, own the workflow failure and say what will change. Do not blame the browser, WeChat, or the user.

Good response:

> 你说得对，这不该每次重新摸索。我会先用 Relay，失败就直接查本机 Chromium/CDP 端口，再用视频大脑那套本地 Chrome + 扩展 + CDP 兜底。

## edog-specific decision rule

If user says “错误是edog”, answer and act as follows:

1. Acknowledge: “对，问题核心是 edog 接管，不是目标网站。”
2. Update/consult this skill.
3. Inspect edog windows/process/executable.
4. Try to attach edog via Relay/CDP.
5. Only use Chrome fallback if the user accepts losing edog login state or the target page can be logged in again.

## Known ports/paths from the successful 视频大脑 workflow

- CDP probe: `http://127.0.0.1:9223/json/list`
- Local Chrome: `C:\Program Files\Google\Chrome\Application\chrome.exe`
- Bundled Chrome CRX: `D:\app\AutoClaw\resources\chrome-ext\autoclaw-chrome-0.0.8.crx`
- Bundled Edge CRX: `D:\app\AutoClaw\resources\chrome-ext\autoclaw-edge-0.0.8.crx`
- Unpacked extension: `C:\Users\yangc\.openclaw\browser-relay-extension-unpacked`
- Dedicated browser profile pattern: `C:\Users\yangc\.openclaw\browser\<task>-relay-profile`

## Done criteria

The skill succeeds when one of these is true:

1. The real edog/current browser tab is visible to tools and can be snapshotted/acted on.
2. A CDP target for the needed logged-in page is found.
3. A controlled Chrome fallback with AutoClaw extension and CDP is running for reproducible/public pages.
4. If security/login prevents automation, the user receives one precise next action, not repeated generic plugin instructions.
.MainWindowTitle } |
  Select-Object ProcessName,Id,MainWindowTitle,Path |
  Sort-Object ProcessName
```

Then search for likely edog executables/shortcuts:

```powershell
$roots = @($env:LOCALAPPDATA,$env:APPDATA,$env:PROGRAMFILES,'C:\Program Files (x86)', "$env:USERPROFILE\Desktop", "$env:APPDATA\Microsoft\Windows\Start Menu")
foreach($r in $roots){ if(Test-Path $r){ Get-ChildItem $r -Recurse -ErrorAction SilentlyContinue | Where-Object { ---
name: edog-browser-recovery
description: Recover access to the user's real edog/current browser page when Browser Relay returns empty tabs, private/login pages fail in managed browser, or the user says edog网页识别不到/复用视频大脑工作流/当前浏览器页面/登录态页面. Use before asking the user to repeat plugin attachment. Captures the proven fallback chain for edog specifically: identify edog process/window first, recover edog Browser Relay/CDP access second, and only use local Chrome fallback after explicitly acknowledging it will not reuse edog login state.
---

# edog Browser Recovery

Use this skill when the task depends on the user's already-open edog/current browser tab, login state, private pages, or pages that failed through `web_fetch` or managed browser.

## Core rule

If the user says the error is edog/edog识别不到, the problem is edog browser access, not the target website. Do not prematurely switch to Chrome as the answer. First diagnose and recover edog itself.

Do not treat `web_fetch` failure, managed-browser 404, or `browser tabs` returning empty as proof the page is inaccessible. First assume the access method is wrong.

## Workflow

### 1. Try the real/current browser via Browser Relay once

Use the browser tool with `profile="chrome"` because Browser Relay is exposed through the Chrome-compatible relay profile.

- `browser(action="tabs", profile="chrome")`
- If tabs are visible, continue using the returned `targetId`.
- Keep the same tab for later `snapshot`/`act` calls.

### 2. If tabs are empty, do not loop on the same failure

If `tabs: []` or relay not attached:

- Briefly acknowledge that Relay did not see the edog tab.
- Do not keep asking the user to click the extension repeatedly.
- Move to local browser/CDP discovery.

### 3. Discover existing Chromium/edog debugging endpoints

On Windows PowerShell, inspect running browser-like processes and remote debugging ports:

```powershell
Get-CimInstance Win32_Process |
  Where-Object { $_.Name -match 'edog|chrome|msedge|browser' -or $_.CommandLine -match 'remote-debugging-port|edog|chrome|msedge' } |
  Select-Object Name,ProcessId,CommandLine
```

Then probe likely DevTools endpoints:

```powershell
$ports = 18792,18800,9223,9222,9229,62030
foreach($p in $ports){
  try { Invoke-RestMethod "http://127.0.0.1:$p/json/list" -TimeoutSec 2 | ConvertTo-Json -Depth 5; "PORT=$p OK" }
  catch { "PORT=$p FAIL" }
}
```

If a `/json/list` endpoint returns targets, use the target URL/title to identify the right page.

### 4. Only then consider the 视频大脑 fallback

Chrome fallback is not an edog fix. Use it only when:

- the user allows a separate browser session, or
- the page is public/reproducible and does not require edog login state, or
- edog cannot expose a Relay/CDP target after diagnosis.

Always say clearly: "This fallback will not reuse edog login state."

### 5. Reuse the proven 视频大脑 fallback

If real edog cannot be attached but the task can be reproduced in a controlled browser:

1. Use bundled local AutoClaw extension before external downloads:
   - `D:\app\AutoClaw\resources\chrome-ext\autoclaw-chrome-0.0.8.crx`
   - unpacked extension often exists at `C:\Users\yangc\.openclaw\browser-relay-extension-unpacked`
2. Launch local Chrome with a dedicated profile and CDP port, e.g. `9223`.
3. Open the target URL in that browser.
4. Use CDP `/json/list` and page targets to inspect/read/control the page.

Example launch pattern:

```powershell
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
$profile = "$env:USERPROFILE\.openclaw\browser\edog-recovery-profile"
$ext = "$env:USERPROFILE\.openclaw\browser-relay-extension-unpacked"
Start-Process $chrome -ArgumentList @(
  '--remote-debugging-port=9223',
  "--user-data-dir=$profile",
  "--load-extension=$ext",
  '--no-first-run',
  '--no-default-browser-check',
  'https://example.com'
)
```

Then inspect:

```powershell
Invoke-RestMethod 'http://127.0.0.1:9223/json/list'
```

### 6. When login state is required

If the page only works in the user's already-logged-in edog session:

- Do not claim success from a fresh browser profile.
- Use fresh Chrome only for public/reproducible pages.
- For logged-in pages, either attach the existing edog tab through Relay/CDP or ask for the minimum necessary user action once.

Ask only one precise action, e.g.:

> 请在当前 edog 登录页面点一次 OpenClaw Browser Relay 图标，让它显示 ON；我不会再让你重复点。若仍失败，我会改走 CDP/本地诊断。

### 7. User communication

Be direct. If the user is frustrated, own the workflow failure and say what will change. Do not blame the browser, WeChat, or the user.

Good response:

> 你说得对，这不该每次重新摸索。我会先用 Relay，失败就直接查本机 Chromium/CDP 端口，再用视频大脑那套本地 Chrome + 扩展 + CDP 兜底。

## edog-specific decision rule

If user says “错误是edog”, answer and act as follows:

1. Acknowledge: “对，问题核心是 edog 接管，不是目标网站。”
2. Update/consult this skill.
3. Inspect edog windows/process/executable.
4. Try to attach edog via Relay/CDP.
5. Only use Chrome fallback if the user accepts losing edog login state or the target page can be logged in again.

## Known ports/paths from the successful 视频大脑 workflow

- CDP probe: `http://127.0.0.1:9223/json/list`
- Local Chrome: `C:\Program Files\Google\Chrome\Application\chrome.exe`
- Bundled Chrome CRX: `D:\app\AutoClaw\resources\chrome-ext\autoclaw-chrome-0.0.8.crx`
- Bundled Edge CRX: `D:\app\AutoClaw\resources\chrome-ext\autoclaw-edge-0.0.8.crx`
- Unpacked extension: `C:\Users\yangc\.openclaw\browser-relay-extension-unpacked`
- Dedicated browser profile pattern: `C:\Users\yangc\.openclaw\browser\<task>-relay-profile`

## Done criteria

The skill succeeds when one of these is true:

1. The real edog/current browser tab is visible to tools and can be snapshotted/acted on.
2. A CDP target for the needed logged-in page is found.
3. A controlled Chrome fallback with AutoClaw extension and CDP is running for reproducible/public pages.
4. If security/login prevents automation, the user receives one precise next action, not repeated generic plugin instructions.
.Name -match 'edog|e.?dog|浏览器|browser' } | Select-Object -First 50 FullName } }
```

If edog is visible as a normal Chromium app but has no DevTools port, either:

1. recover via Browser Relay extension on that exact edog tab, or
2. ask once for permission to relaunch edog with a debugging port.

### 3. Discover existing Chromium/edog debugging endpoints

On Windows PowerShell, inspect running browser-like processes and remote debugging ports:

```powershell
Get-CimInstance Win32_Process |
  Where-Object { $_.Name -match 'edog|chrome|msedge|browser' -or $_.CommandLine -match 'remote-debugging-port|edog|chrome|msedge' } |
  Select-Object Name,ProcessId,CommandLine
```

Then probe likely DevTools endpoints:

```powershell
$ports = 18792,18800,9223,9222,9229,62030
foreach($p in $ports){
  try { Invoke-RestMethod "http://127.0.0.1:$p/json/list" -TimeoutSec 2 | ConvertTo-Json -Depth 5; "PORT=$p OK" }
  catch { "PORT=$p FAIL" }
}
```

If a `/json/list` endpoint returns targets, use the target URL/title to identify the right page.

### 4. Only then consider the 视频大脑 fallback

Chrome fallback is not an edog fix. Use it only when:

- the user allows a separate browser session, or
- the page is public/reproducible and does not require edog login state, or
- edog cannot expose a Relay/CDP target after diagnosis.

Always say clearly: "This fallback will not reuse edog login state."

### 5. Reuse the proven 视频大脑 fallback

If real edog cannot be attached but the task can be reproduced in a controlled browser:

1. Use bundled local AutoClaw extension before external downloads:
   - `D:\app\AutoClaw\resources\chrome-ext\autoclaw-chrome-0.0.8.crx`
   - unpacked extension often exists at `C:\Users\yangc\.openclaw\browser-relay-extension-unpacked`
2. Launch local Chrome with a dedicated profile and CDP port, e.g. `9223`.
3. Open the target URL in that browser.
4. Use CDP `/json/list` and page targets to inspect/read/control the page.

Example launch pattern:

```powershell
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
$profile = "$env:USERPROFILE\.openclaw\browser\edog-recovery-profile"
$ext = "$env:USERPROFILE\.openclaw\browser-relay-extension-unpacked"
Start-Process $chrome -ArgumentList @(
  '--remote-debugging-port=9223',
  "--user-data-dir=$profile",
  "--load-extension=$ext",
  '--no-first-run',
  '--no-default-browser-check',
  'https://example.com'
)
```

Then inspect:

```powershell
Invoke-RestMethod 'http://127.0.0.1:9223/json/list'
```

### 6. When login state is required

If the page only works in the user's already-logged-in edog session:

- Do not claim success from a fresh browser profile.
- Use fresh Chrome only for public/reproducible pages.
- For logged-in pages, either attach the existing edog tab through Relay/CDP or ask for the minimum necessary user action once.

Ask only one precise action, e.g.:

> 请在当前 edog 登录页面点一次 OpenClaw Browser Relay 图标，让它显示 ON；我不会再让你重复点。若仍失败，我会改走 CDP/本地诊断。

### 7. User communication

Be direct. If the user is frustrated, own the workflow failure and say what will change. Do not blame the browser, WeChat, or the user.

Good response:

> 你说得对，这不该每次重新摸索。我会先用 Relay，失败就直接查本机 Chromium/CDP 端口，再用视频大脑那套本地 Chrome + 扩展 + CDP 兜底。

## edog-specific decision rule

If user says “错误是edog”, answer and act as follows:

1. Acknowledge: “对，问题核心是 edog 接管，不是目标网站。”
2. Update/consult this skill.
3. Inspect edog windows/process/executable.
4. Try to attach edog via Relay/CDP.
5. Only use Chrome fallback if the user accepts losing edog login state or the target page can be logged in again.

## Known ports/paths from the successful 视频大脑 workflow

- CDP probe: `http://127.0.0.1:9223/json/list`
- Local Chrome: `C:\Program Files\Google\Chrome\Application\chrome.exe`
- Bundled Chrome CRX: `D:\app\AutoClaw\resources\chrome-ext\autoclaw-chrome-0.0.8.crx`
- Bundled Edge CRX: `D:\app\AutoClaw\resources\chrome-ext\autoclaw-edge-0.0.8.crx`
- Unpacked extension: `C:\Users\yangc\.openclaw\browser-relay-extension-unpacked`
- Dedicated browser profile pattern: `C:\Users\yangc\.openclaw\browser\<task>-relay-profile`

## Done criteria

The skill succeeds when one of these is true:

1. The real edog/current browser tab is visible to tools and can be snapshotted/acted on.
2. A CDP target for the needed logged-in page is found.
3. A controlled Chrome fallback with AutoClaw extension and CDP is running for reproducible/public pages.
4. If security/login prevents automation, the user receives one precise next action, not repeated generic plugin instructions.

