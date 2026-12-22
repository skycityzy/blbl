# Blbl 维护规则

- 先读 README.md、docs/requirements/current.md、docs/runbooks/release-and-migration.md 和架构说明。AGENTS.md 与 CLAUDE.md 保持一致。
- origin 是 skycityzy/blbl；upstream-v0.1.29 固定原版 cd09bd903e6d0c22f5986580c2105796d8df6471，不改标签、不重写作者历史。
- 正式包 io.github.skycityzy.blbl，debug 后缀 .debug，代码 namespace 仍为 blbl.cat3399。原版 blbl.cat3399 保留供迁移/回退。
- 每次修改先查 git status，仅提交本任务文件；功能分支默认 codex/ 前缀。version.properties 是正式版本输入，版本名和编号必须递增。
- 不重新生成已有发布身份。证书指纹固定在 config/release.properties；私钥、密码、Cookie、令牌、local.properties、家庭网络、设备标识不打印、不提交。
- 发布使用现有加密 Secrets，经测试、包名/版本/证书/摘要验证后，从自己的仓库发布完整正式 Release；禁止覆盖旧 Release 或 force push 标签。
- 自动更新仅使用 skycityzy/blbl 的正式 APK、CHANGELOG、SHA256SUMS，保持安装前摘要和包名/签名检查；开发版不走 OTA。
- Ijk 依赖固定在独立预发布版本，不取代应用 latest；更换原生库时核对 ABI、来源、摘要与接口兼容。
- 原版迁移只使用其主动导出。DUMP 保护的自维护 Provider 只暂存，仍需应用内确认；不要绕过原版私有数据隔离、签名或 root。
- 电视有人使用或用户暂缓切换时，不启动新前台、不关闭原版播放。并存安装与云端任务可以继续；未验收项写清。
- app/ 保留 Android 工程布局，docs/ 放维护资料；产物进 app/build、dist/output，临时文件进 tmp，敏感材料只在独立本地私有工作区。
- 沿用 JDK 17、SDK 36 和 Gradle Wrapper。代码变更运行适当测试；敏感发布/迁移路径额外核对权限和数据保留。
- 完成后更新 README、当前需求与归档，区分编译/安装/账号迁移/播放/更新界面各自的验证结果。
