# 目标电脑 Codex 安装说明

先读 README.md。只执行本次授权的安装和离线验证。历史文档内的设备授权、定时任务、写表与上传操作不随包迁移。

Windows 请按 README 的 Windows 步骤执行，安装四件并使用专用 Chrome，不调用 macOS 原生组件。以下命令适用于 macOS。

1. 在仓库根目录运行 python3 install.py --check，再运行 python3 install.py。已有同名目录或链接时先列出差异，保留手工修改，勿强制覆盖。
2. 安装后执行以下检查。第二条仅生成本周示例查询计划。
```sh
python3 ~/.codex/skills/rongyao-data-stack/scripts/preflight.py
python3 ~/.codex/skills/rongyao-material-performance/scripts/material_performance.py export --period this-week --gid 193 --dry-run
```
3. 分开报告本地分析、Chrome 环境和实际登录验证结果。Chrome 进程缺失不能判断 HTTP 登录是否有效。实时查询需要目标机网络、权限和本机认证。先读 rongyao-keyring/SKILL.md，保留当地接码方式。新机器未配置时勿照搬源机授权，勿在聊天中索要密码。非 macOS 不承诺原生钥匙串或短信功能可用。
4. 新开 Codex 对话后可用“用荣耀新素材2.0检查本周火影素材的查询条件，只生成计划，不访问后台”验证入口。实际查数按另行授权执行。
