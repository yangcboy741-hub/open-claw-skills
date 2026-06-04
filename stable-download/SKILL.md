---
name: stable-download
description: 在任何任务/进程出现下载需求时使用的稳定下载工作流，尤其面向国内网络环境、容易中断的大文件、GitHub/模型/安装包/媒体/文档下载。优先使用可断点续传、重试、校验、镜像源、官方 API 或已登录浏览器会话，避免临时用浏览器/单次 curl 导致下载被打断。
---

# Stable Download

## 什么时候必须使用

只要任务中出现以下任一情况，就先使用本 Skill 规划下载，不要直接裸 `curl`、浏览器随手下载或临时点链接：

- 下载文件、安装包、压缩包、模型、数据集、视频、图片、PDF、文档、浏览器插件、GitHub Release、npm/pip/conda 包等
- 用户说“下载”“拉取”“获取文件”“安装需要下载”“保存到本地”
- 之前下载中断、超时、速度极慢、网络不稳定
- 文件较大（经验上 >20MB）或下载后会被后续任务依赖
- 国内访问可能不稳定的源：GitHub、Hugging Face、Google、国外 CDN、Release assets 等

## 核心原则

1. **先选稳定通道**：优先官方 API / 平台工具 / 已登录浏览器会话；其次支持断点续传的 CLI；最后才用普通浏览器下载。
2. **必须可恢复**：大文件默认使用断点续传和重试，不用一次性下载。
3. **必须校验**：能拿到 sha256/md5/文件大小时，下载后校验；拿不到时至少检查文件大小和格式。
4. **国内优化**：能用国内镜像/加速源时优先用；但不得使用不可信来源替代官方文件，除非用户明确同意风险。
5. **少问多做**：能自动判断就自动判断；只有涉及非官方镜像、登录私有资源、付费/版权内容时才询问。
6. **失败要换路**：一次失败不代表不可下载，要换工具/镜像/浏览器登录态/API。

## 推荐下载顺序

### 1. 平台一等工具优先

- 飞书消息里的图片/文件：用 `feishu_im_bot_image` 或 `feishu_im_user_fetch_resource`，不要用云空间下载工具混用。
- 飞书云空间文件：用 `feishu_drive_file` 的 download。
- 网页正文/小文件：可先用 `web_fetch` 只读内容；真正下载附件仍走稳定下载。
- 私有页面、登录态页面、分享页：优先使用用户真实浏览器 / Browser Relay / 当前标签页，不要过早判定 404 或无权限。

### 2. CLI 稳定下载优先级

检查工具可用性：

```powershell
Get-Command aria2c,curl,wget,python,node -ErrorAction SilentlyContinue
```

优先级：

1. `aria2c`：首选，支持断点续传、多连接、重试。
2. `curl`：使用 `-L -C - --retry ...`。
3. PowerShell `Start-BitsTransfer`：适合 Windows 后台下载，但某些 HTTPS/CDN 兼容性一般。
4. Python/Node 脚本：需要自定义 headers/cookies、复杂鉴权或进度控制时使用。
5. 浏览器下载：仅用于登录态强绑定、反爬或无法直接拿 URL 的情况。

### 3. aria2c 推荐模板

```powershell
aria2c `
  --continue=true `
  --max-tries=20 `
  --retry-wait=10 `
  --timeout=60 `
  --connect-timeout=30 `
  --split=8 `
  --max-connection-per-server=8 `
  --min-split-size=1M `
  --auto-file-renaming=false `
  --allow-overwrite=true `
  --dir "<download_dir>" `
  --out "<filename>" `
  "<url>"
```

若服务器限制多连接，降级为：

```powershell
aria2c --continue=true --max-tries=20 --retry-wait=10 --split=1 --max-connection-per-server=1 --dir "<download_dir>" --out "<filename>" "<url>"
```

### 4. curl 推荐模板

```powershell
curl.exe -L `
  --fail `
  --retry 20 `
  --retry-delay 10 `
  --retry-all-errors `
  -C - `
  -o "<output_path>" `
  "<url>"
```

### 5. 校验

如果官方提供 SHA256：

```powershell
Get-FileHash "<file>" -Algorithm SHA256
```

如果没有 hash：

```powershell
Get-Item "<file>" | Select-Object FullName, Length
```

必要时用文件头/解压测试：

```powershell
# zip 测试
python -m zipfile -t "<file.zip>"
```

## 国内环境常见策略

### GitHub Release / raw 文件

1. 先试官方 URL + aria2c/curl 断点续传。
2. 如果失败，搜索或询问是否允许使用镜像/代理加速。
3. 使用镜像时必须说明：非官方中转，有供应链风险；优先校验官方 hash 或 release 签名。

### Python / pip

优先配置临时镜像，不永久改全局配置，除非用户要求：

```powershell
python -m pip install <package> -i https://pypi.tuna.tsinghua.edu.cn/simple --trusted-host pypi.tuna.tsinghua.edu.cn
```

### npm / npx

优先临时 registry：

```powershell
npm --registry=https://registry.npmmirror.com install <package>
```

### Conda

优先临时或项目级配置，不随意全局污染环境。需要改全局源时先确认。

### Hugging Face / 模型文件

优先官方工具的 resume 能力；国内加速源/镜像必须确认来源可信，并尽量校验 hash。

## 下载前检查清单

- [ ] 这个下载是否有平台专用工具？
- [ ] URL 是否需要登录态/cookie/header？
- [ ] 文件预计多大？是否要断点续传？
- [ ] 保存路径是否在 workspace 或用户指定目录？
- [ ] 是否有官方 hash/签名/文件大小？
- [ ] 国内是否可能访问不稳定？是否需要镜像？
- [ ] 下载后是否会被安装/执行？如果会，必须更重视来源校验。

## 失败处理

失败时不要立刻结束，按顺序尝试：

1. 断点续传重试。
2. 降低并发连接数。
3. 更换工具：aria2c → curl → BITS → 浏览器/登录态。
4. 查找官方备用源或国内镜像。
5. 校验已有部分文件是否可继续。
6. 向用户汇报：失败原因、已尝试方法、下一步是否使用非官方镜像。

## 对用户的汇报格式

简洁汇报即可：

- 下载源：官方 / 平台 API / 镜像
- 下载方式：aria2c/curl/平台工具/浏览器
- 是否支持断点续传：是/否
- 校验结果：hash/大小/格式测试
- 保存位置：只在用户需要时给出，不在公共群泄露本机路径
