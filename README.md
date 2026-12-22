# Blbl 个人维护版

本仓库由 skycityzy 接续维护，用于 Android 电视、平板和车机上的第三方哔哩哔哩客户端。当前自维护版本由 version.properties 管理，使用独立包名、长期签名及本仓库的 GitHub Release 更新源。维护入口是 [skycityzy/blbl](https://github.com/skycityzy/blbl)。

## 背景与历史

原项目 cat3399/blbl 已停止维护并清空源码和 Release。2026-12-22 从仍保留原始源码的 yangchaobalck/blbl 创建 Fork，保留原作者 509 个提交。原版 0.1.29 固定在 upstream-v0.1.29，提交 cd09bd903e6d0c22f5986580c2105796d8df6471，不移动此标签、不重写原作者历史。

[原作者 README](docs/upstream/README.md) 与 [原更新日志](docs/upstream/CHANGELOG.md) 保留出处、鸣谢和使用说明。原 README 的图片路径以原仓库根目录为基准，界面截图仍在 example-pic/。原版恢复来源见 [调研记录](docs/research/2026-12/source-recovery.md)。

| 身份 | 值 |
|---|---|
| 当前正式 applicationId | io.github.skycityzy.blbl |
| 正式显示名称 | Blbl 自维护 |
| 调试 applicationId | io.github.skycityzy.blbl.debug |
| Kotlin/Android namespace | blbl.cat3399，保留原结构 |
| 原版包名 | blbl.cat3399，迁移时保留原数据 |
| 最低系统 / 编译平台 | Android 5.0 / SDK 21；compileSdk 36 |
| 版本来源 | version.properties，发布必须递增版本名和 versionCode |
| 正式证书 SHA-256 | 47c84d4859a48ec435f38fb6186802b0486299c0518e4068add658854868bf9b |

## 目录结构与职责

```text
blbl/
|-- README.md / AGENTS.md / CLAUDE.md  接手与维护规则
|-- version.properties               唯一正式版本输入
|-- CHANGELOG.md                     自维护版本日志，也是 OTA 版本列表
|-- config/release.properties        公有包名和证书指纹，不含私钥
|-- app/
|   |-- src/main/java/blbl/cat3399/
|   |   |-- core/                    账号、网络、偏好、迁移与更新
|   |   |-- feature/                 点播、直播、搜索、设置和播放器
|   |   `-- ui/                      主入口与冷启动检查更新
|   |-- src/main/res/                资源、布局、主题和本地化
|   |-- src/main/proto/              协议定义
|   |-- src/test/                    JVM 回归测试
|   `-- libs/                        已跟踪的 IjkPlayer AAR
|-- scripts/                         发布预检、版本提交和资产校验
|-- .github/workflows/               CI 与签名发布
|-- gradle/wrapper/                  Gradle 8.7 Wrapper
|-- example-pic/                     原项目界面截图
`-- docs/                            架构、需求、来源、手册及归档
```

应用结构保留上游布局，避免为迁移包名批量重命名代码。Gradle 产物在 app/build/，CI 的 Release 资产暂存在 dist/。本地 output/、tmp/、keystore/ 和密钥文件均忽略 Git，不作为源码提交。

## 环境与编译

沿用 JDK 17、Gradle 8.7、AGP 8.5.2、Kotlin 1.9.24、SDK Platform 36 和 Build Tools 34.0.0。原工程保留 android.suppressUnsupportedCompileSdk=36；依赖升级应作为独立任务验证。Google Maven、Maven Central、Gradle 与 Android SDK 下载需可达。

GitHub Actions 显式安装 SDK，无需依赖 runner 预装路径；Actions 固定到已核验提交。维护者可直接推送代码触发云端测试，不必先在本机安装 Android SDK。

本地具备 JDK/SDK 时，在 PowerShell 7 中运行：

```powershell
.\gradlew.bat testDebugUnitTest assembleDebug
```

Linux/macOS 使用 ./gradlew。调试产物是 app/build/outputs/apk/debug/app-debug.apk，独立包名可与正式版并存；开发版不走应用内自动更新。

正式构建使用持久 PKCS#12 身份。自备 keystore 时设置 RELEASE_KEYSTORE_PATH、RELEASE_STORE_PASSWORD、RELEASE_KEY_ALIAS、RELEASE_KEY_PASSWORD，再运行 assembleRelease。默认本地路径为 keystore/release.p12。禁止另造一个签名来覆盖已经发布的正式版本。

## 发布与使用

CI 对 main、codex/** 分支和 PR 执行全部单元测试并编译 debug 包。发布只针对不可变的 vX.Y.Z 标签；签名工作流先测试，再构建、核对包名/版本/证书/摘要，最后上传完整资产并把草稿发布为 latest。

四项 Actions Secrets 已配置：RELEASE_KEYSTORE_BASE64、RELEASE_STORE_PASSWORD、RELEASE_KEY_ALIAS、RELEASE_KEY_PASSWORD。值不进入代码、日志或普通配置。原 R2、API19 与旧作者的发布工作流已退役。

后续发布时先把已测试的代码合入 main，保持工作区干净并与 origin/main 一致。准备外部更新说明文件，然后预览并发布递增版本：

```powershell
.\scripts\publish.ps1 -Version 0.1.31 -VersionCode 34 -NotesFile '更新说明.md'
.\scripts\publish.ps1 -Version 0.1.31 -VersionCode 34 -NotesFile '更新说明.md' -Publish
```

脚本只提交版本文件和更新日志，并原子推送 main 与新标签。流水线还会比较最新已发布 versionCode 和签名身份；已存在的 Release 不覆盖。操作步骤、故障恢复和迁移详见 [发布与迁移手册](docs/runbooks/release-and-migration.md)。

## 架构与更新链路

页面和播放器由 ui/feature 组织，账号、HTTP、偏好由 core 提供；Media3 默认直接可用，Ijk 原生库按需下载。

正式版冷启动及设置页从本仓库 latest/CHANGELOG.md 检查更新。下载对应版本 APK 时，先从同一 Release 读取 SHA256SUMS，精确匹配文件名并核对下载摘要；交给 Android 安装器前再验证包名和已安装签名。安装仍需系统确认，不绕过 Android 安装保护。

Ijk 插件固定来自同仓库 ijk-kernel-v0.1.29 的四种 ABI 资产，作为预发布依赖，不成为应用 latest。原生 ZIP 的 CRC、ELF 架构及摘要已记录，未做原生库重编译比对。自维护版关闭向旧作者上传日志的入口，保留本地导出。

## 原版迁移和安全边界

原版与自维护版使用不同包名和签名，可以并存，不能互相覆盖。迁移使用原版自己的“导出配置与登录状态”，再由自维护版导入；不 root、不读取受保护的原版私有目录、不卸载原版。

没有系统文件选择器的电视可通过 DUMP 权限保护的 ContentProvider 暂存用户导出的 JSON，再在应用内确认。接口只允许 /backup 写入，文件进入自维护应用私有目录，导入成功后删除。外部启动设置页也需要 DUMP 权限，普通应用不能调用这些管理入口。导出含 Cookie/账号状态，必须在本地加密保管，不能提交或贴到聊天。

发布私钥保存在维护者本地受限目录并有备份，密码使用 Windows CurrentUser DPAPI。换机/重装前应使用维护工作区的离线导出脚本，把同一私钥用自己记住的恢复密码另存到离线介质。GitHub Secrets 无法读回，不可把它当作唯一备份。

## 维护与归档

当前目标见 [需求](docs/requirements/current.md)，架构见 [ARCHITECTURE](docs/architecture/ARCHITECTURE.md)，完整导航见 [docs/README](docs/README.md)。研究在 docs/research/YYYY-MM/，完成事项在 docs/archive/YYYY-MM/。版本基线用 Git 标签和提交保存，不复制多份源码目录。

每次功能修改记录触发条件、改后行为和适当测试；敏感发布与迁移路径还需检查权限、签名和数据保留。家庭 IP、设备标识、账号和原始现场日志不进入公开仓库。

## 当前状态与下一步

2026-12-22：保留原版历史后，已配置独立 applicationId、长期签名、加密 Actions Secrets、CI、正式 Release 发布、自己的 APK/Ijk 更新源及受保护的电视迁移入口。97 项单元测试和 debug 构建已通过；[0.1.30 正式签名发布](https://github.com/skycityzy/blbl/releases/tag/v0.1.30)成功，APK 摘要、签名身份及 Android 14 设备后台并存安装均通过验证。

用户要求保留当前电视播放，前台账号/设置导出导入及播放验收暂缓。原版和数据保留；没有把安装成功当成账号迁移或应用内更新点击流程已验收。以当前需求中的实际完成项和发布记录为准。
