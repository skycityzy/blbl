# Blbl 维护规则

- 先读 README.md，再读 docs/requirements/current.md 和 docs/architecture/ARCHITECTURE.md。AGENTS.md 与 CLAUDE.md 内容保持一致。
- origin 是 skycityzy/blbl；upstream-v0.1.29 固定在 cd09bd903e6d0c22f5986580c2105796d8df6471，不移动该标签、不重写原作者历史。
- 每次修改先检查 git status，仅提交当前任务文件。功能分支默认使用 codex/ 前缀。
- app/ 保留 Android 工程结构；维护资料放 docs/，最终本地产物放 output/，临时文件放 tmp/。不要堆放根目录。
- 不提交 keystore、签名密码、账号 Cookie、令牌、local.properties、电视标识、家庭网络或原始隐私日志。
- 原版包名 blbl.cat3399；新签名不能覆盖原作者签名。未确定迁移方案前，不卸载原版、不清数据、不修改设备系统或签名校验。
- 更换更新地址时同时检查 APK 与 Ijk 内核链路。首次运行发布工作流前核对版本参数、GitHub Release 和可选 R2 目标。
- 沿用 JDK 17、SDK 36、Gradle Wrapper；依赖升级单独验证，不与普通功能修复捆绑。
- 代码变更运行适当测试；纯文档变更检查链接、路径及 git diff --check 即可。没有运行的验证必须明确记录。
- 完成后更新 README 当前状态与 docs/requirements，必要时在 docs/archive 归档；保留原作者说明和署名。
