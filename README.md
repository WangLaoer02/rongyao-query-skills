# 荣耀新素材 2.0 查询套件

2026-12-17 · 本机 Codex 生效版本快照 · 仅供授权设备私有迁移

## 在另一台电脑安装

在已登录对应 GitHub 账号的电脑下载仓库 ZIP 并解压，或运行以下命令。进入包含 README 的目录后，也可以直接让 Codex 读取 START_HERE_FOR_CODEX.md。

```sh
gh repo clone WangLaoer02/rongyao-query-skills
cd rongyao-query-skills
python3 install.py --check
python3 install.py
```

使用 Python 3.10+，默认安装至 ~/.codex/skills。发现任一同名目录或链接会在复制前停止。已有安装请先比对本机修改，保留原链接和认证方式。完成后新开 Codex 对话。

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

核心套件清单为 0.2.0-rc.4，含截至 20261029 的维护标记。钥匙包取自当前生效的 WF20261212.3。HTTP 以 1.3.4 为基础，原清单中 SKILL.md、references/fire-weekly-production.md、scripts/weekly_query.py 与本机内容有差异，采用当前文件，周报文档仅保留查询相关内容。根 manifest.json 记录迁移副本哈希。此快照没有与上游最新发布做比对。

内置旧打包器仅处理核心四件和可选钥匙包，迁移六件请下载完整仓库。未迁移密码、Cookie、钥匙串、浏览器配置或导出数据。保留内部协议、业务规则与通用认证辅助代码，仓库应保持私有。历史授权和验收记录不授予新设备访问权。安装不自动登录、发送短信、注册 MCP 或修改后台。
