# 荣耀新素材 2.0 查询套件

2026-12-17 · Windows 兼容更新 1 · 私有仓库

| 能力 | Windows 10 / 11 原生 | macOS |
|---|---|---|
| 本地 CSV 分析、筛选规则 | 支持 | 支持 |
| 普通素材导出、跨项目、编号查询 | 专用 Chrome，目标机待验 | 普通火影导出默认 HTTP，扩展查询走 Chrome |
| 视频检索和抽帧 | Chrome，抽帧需 FFmpeg | Chrome，抽帧需 FFmpeg |
| HTTP 分类 117 分页、钥匙串和短信 | 未移植 | 保留原有能力 |

仓库保留六个 Skill。Windows 默认安装前四个，跳过 macOS 专用的 HTTP 和钥匙串模块。安装不会覆盖现有目录或链接。若提示冲突，请先让 Codex 比对本机版本并保留手工改动。默认目录为用户主目录下的 `.codex/skills`。

## Windows 快速安装

使用有仓库读取权限的 GitHub 账号。准备 Git、Python 3.10+。实时查询另需 Google Chrome 和 Node.js 22+。在 PowerShell 中运行以下命令。Git 首次访问私有仓库时按提示登录。

```powershell
git clone https://github.com/WangLaoer02/rongyao-query-skills.git
if ($LASTEXITCODE -ne 0) { throw 'Clone failed' }
Set-Location .\rongyao-query-skills
.\install.ps1
```

也可以登录 GitHub 后下载 ZIP，解压并进入含 install.ps1 的目录。仅检查用 `.\install.ps1 -Check`。脚本受限时可直接运行以下 Python 命令，不需要调整系统执行策略。

```powershell
py -3 -X utf8 install.py --check
py -3 -X utf8 windows_check.py
py -3 -X utf8 install.py
```

安装后新开 Codex 对话。首次需要实时查询时，在仓库目录运行 `.\install.ps1 -Login`，在专用 Chrome 窗口本人登录。也可执行以下等价命令。

```powershell
py -3 -X utf8 "$HOME\.codex\skills\rongyao-data-stack\scripts\active_session_cli.py" backend-login
```

Chrome 不在默认目录时可设置 RONGYAO_CHROME_BIN，Node 路径可用 NODE_BIN 指定。已有 RONGYAO_WEEKLY_REPORT_CLI 或显式 --cli-path 会优先于平台默认值，请确认配置与 Windows 兼容。

## macOS 安装

```sh
git clone https://github.com/WangLaoer02/rongyao-query-skills.git && cd rongyao-query-skills
python3 install.py --check && python3 install.py
```

## 验证范围

Windows 适配经过 macOS 离线测试和模拟 Windows 安装分支检查。尚未在 Windows 真机验证 PowerShell、实际后台登录、导出与抽帧。预检通过只表示相关本地检查成功。安装后可让 Codex 读取 START_HERE_FOR_CODEX.md 核验。

## 按任务选择入口

| Skill | 用途 |
|---|---|
| rongyao-dashboard-filter-finder | 统一入口，解析项目、投放日期、产出日期、筛选和导出要求 |
| rongyao-material-performance | 兼容入口和实际执行脚本，导出 CSV、校验、归一、聚合已有数据 |
| rongyao-material-analysis | 解释消耗、ROI、回收、角色和方向，区分指标与内容证据 |
| rongyao-http-readonly | 普通火影素材 CSV 默认通道、视频列表、分类 117 和受控分页 |
| rongyao-data-stack | 跨项目、编号、额外维度的专用 Chrome 查询，视频直链、关键帧、MCP 脚本与预检 |
| rongyao-keyring | 复用目标机已授权登录，macOS 钥匙串助手源码和恢复规则 |

普通查询从统一入口开始。导出并分析同一批数据只抓取一次。视频搜索只覆盖首页。周报、月报、创意推断和 operations 属于外围用途，未收录独立上传或生成 Skill。

## 版本与范围

核心套件清单为 0.2.0-rc.4，含截至 20261029 的维护标记。钥匙包取自当前生效的 WF20261212.3。HTTP 以 1.3.4 为基础，原清单中 SKILL.md、references/fire-weekly-production.md、scripts/weekly_query.py 与本机内容有差异，采用当前文件，周报参考仍含分类和部分原表说明。根 manifest.json 记录迁移副本哈希。此快照没有与上游最新发布做比对。

内置旧打包器仅处理核心四件和可选钥匙包，迁移六件请下载完整仓库。未迁移密码、Cookie、钥匙串、浏览器配置或导出数据。保留内部协议、业务规则与通用认证辅助代码，仓库应保持私有。历史授权和验收记录不授予新设备访问权。安装不自动登录、发送短信、注册 MCP 或修改后台。
