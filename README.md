# Blbl 个人维护仓库

本仓库由 skycityzy 接续保存和维护，用于 Android 电视、平板及车机上的第三方哔哩哔哩客户端。当前阶段是保全归档前源码和建立维护基线，应用业务代码仍为原作者 cat3399 的 0.1.29 版本。

维护仓库：[skycityzy/blbl](https://github.com/skycityzy/blbl)。原作者说明、鸣谢和使用边界保留在 [原始 README](docs/upstream/README.md)；原文内截图路径以旧仓库根目录为基准，截图实际位于本仓库 `example-pic/`。

## 项目来龙去脉

2026-12-22 接手时，[cat3399/blbl](https://github.com/cat3399/blbl) 已归档，当前分支只剩停止维护公告，Release 列表为空。通过仍保存完整代码的 [yangchaobalck/blbl](https://github.com/yangchaobalck/blbl) 创建本 Fork，保留原作者的 509 个提交。

| 基线 | 值 |
|---|---|
| 原版版本 | 0.1.29，原版 APK versionCode 为 32 |
| 原版提交 | `cd09bd903e6d0c22f5986580c2105796d8df6471` |
| 固定基线标签 | `upstream-v0.1.29` |
| 应用包名 | `blbl.cat3399` |
| Android 最低版本 | 5.0 / SDK 21 |
| 编译平台 | Android SDK 36 |
| 技术栈 | Kotlin、AndroidX、Media3、IjkPlayer、OkHttp、Protobuf-lite |

基线标签固定在原始提交，后续维护提交追加到自己的仓库。不要用已清空的上游 `main` 覆盖当前源码。恢复来源、安装包校验信息见 [恢复记录](docs/research/2026-12/source-recovery.md)。

## 目录层级与职责

```text
blbl/
|-- README.md                   项目入口与当前状态
|-- AGENTS.md / CLAUDE.md        维护规则，内容保持一致
|-- app/
|   |-- src/main/java/blbl/cat3399/
|   |   |-- core/               账号、接口、网络、偏好、主题、更新
|   |   |-- feature/            首页、视频、直播、搜索等功能
|   |   `-- ui/                 应用主入口
|   |-- src/main/res/           布局、主题、图片与本地化
|   |-- src/main/proto/         Protobuf 接口定义
|   |-- src/test/               JVM 单元测试
|   `-- libs/                   已跟踪的 IjkPlayer AAR
|-- gradle/wrapper/             固定 Gradle 8.7 的 Wrapper
|-- .github/workflows/          原有手动构建、发布和内核构建工作流
|-- example-pic/                原项目界面截图
`-- docs/
    |-- architecture/          模块边界、数据流与维护取舍
    |-- requirements/          当前目标与未完成维护事项
    |-- research/              恢复来源与判断依据
    |-- archive/               已完成工作和交接入口
    `-- upstream/              原作者 README 原样存档
```

代码与资源保留原有 Android 工程结构；维护资料进入 `docs/`，构建产物继续由 Gradle 写入 `app/build/`。本地最终交付物可放 `output/`，临时文件放 `tmp/`，这两个目录均忽略 Git，按需创建。

## 安装与环境准备

使用 JDK 17、Android SDK Platform 36、Android SDK Command-line Tools，以及可访问 Google Maven / Maven Central / Gradle 分发站点的网络。先用 Android Studio 的 SDK Manager 安装 Command-line Tools。优先沿用 Gradle Wrapper，不在接手阶段批量升级 AGP、Kotlin 或播放器依赖。

当前锁定 AGP 8.5.2、Kotlin 1.9.24、Gradle 8.7；`gradle.properties` 保留原项目的 `android.suppressUnsupportedCompileSdk=36`。AGP 对 SDK 36 的支持关系应作为单独升级任务验证。

PowerShell 中先设置本机环境，再准备 SDK；路径按自己的安装位置填写：

```powershell
$env:JAVA_HOME = 'C:\Program Files\Java\jdk-17'
$env:ANDROID_HOME = "$env:LOCALAPPDATA\Android\Sdk"
$env:Path = "$env:JAVA_HOME\bin;$env:ANDROID_HOME\platform-tools;$env:Path"
$sdkManager = Join-Path $env:ANDROID_HOME 'cmdline-tools\latest\bin\sdkmanager.bat'
& $sdkManager "platforms;android-36" "build-tools;34.0.0"
.\gradlew.bat --version
```

也可用 Android Studio 安装对应 SDK，并在不提交的 `local.properties` 中设置 `sdk.dir`。Linux/macOS 使用 `./gradlew`。本仓库无需 B 站账号即可构建；运行时账号功能通过应用内扫码登录，凭据不写入源码或文档。

## 使用与验证

先运行已有测试并编译调试包：

```powershell
.\gradlew.bat testDebugUnitTest assembleDebug -PversionName=0.1.30-dev -PversionCode=33
```

调试产物是 `app/build/outputs/apk/debug/app-debug.apk`。这是自行签名的调试包，与电视已安装原版的签名不同，安装前必须先确定签名与包名方案。

正式构建沿用原签名接口，需要自己安全保存的 keystore 和以下环境变量：

- `RELEASE_STORE_PASSWORD`
- `RELEASE_KEY_ALIAS`
- `RELEASE_KEY_PASSWORD`

keystore 放 `keystore/release.keystore`，目录已忽略 Git。准备好自己的签名方案后才运行：

```powershell
.\gradlew.bat assembleRelease -PversionName=0.1.30 -PversionCode=33
```

正式产物是 `app/build/outputs/apk/release/app-release.apk`。签名私钥、密码和 SDK 本地路径不能提交。原作者私钥不在 Fork 中，创建自己的签名不能继承原版的覆盖升级能力。

已有 GitHub Actions 均为手动触发。Fork 不会继承原仓库 Secrets，自动化构建启用状态和自己的签名尚未配置。发布工作流会写 Release，可选 R2 步骤会上传文件；第一次运行前先检查目标账号、版本号和配置。不要为了验证编译而触发会对外发布的工作流。

## 架构与维护边界

`ui` / `feature` 接收触摸或遥控器输入，调用 `core/api`、`core/net` 获取平台数据；`core/account`、`core/prefs` 保存登录状态和偏好；点播与直播页面调用播放器实现。

默认 Media3 可以直接播放；IjkPlayer 的原生库按需通过插件加载。APK 更新与 Ijk 内核更新属于两条独立链路，不能只迁移其中一条就认为已完成自维护。详细调用边界见 [架构说明](docs/architecture/ARCHITECTURE.md)。

## 注意事项

- 当前 `ApkUpdater.kt` 仍指向原作者 `cat3399.top`。本轮仅保存原版，没有把这些地址替换为个人更新服务。
- 电视上的原版 APK 使用作者签名。后续自编译版应选择独立包名并存，或由用户明确接受数据迁移后再切换；不能用卸载、清数据或绕过签名检查来自动“修复”覆盖失败。
- 构建不传版本参数时会回落到 versionName 0.1.0 / versionCode 1。自维护发布必须显式设置版本参数，并保持发布编号递增。
- 原有 `app/libs/ijkplayer-cmake-release.aar` 已被 Git 跟踪，保留它；`.gitignore` 的 `libs/` 规则不会移除已跟踪文件。
- 播放画质和内容取决于账号权益、接口、网络与设备能力。安装和首页启动通过不等于播放、字幕、直播或高画质已经验收。
- 截图、logcat、导出配置、账号 Cookie、电视标识和家庭网络信息不进入公开仓库。

## 维护与归档

当前维护事项在 [当前需求](docs/requirements/current.md)，文档导航在 [docs/README.md](docs/README.md)。完成的任务进入 `docs/archive/YYYY-MM/<task>/`，调研进入 `docs/research/YYYY-MM/`。每次功能修改应记录触发条件、改后行为和最小必要验证；提交只包含当前任务文件。

建议从 `codex/<topic>` 或自己的功能分支开始修改，评审通过后再合入 `main`。本机 `origin` 指向个人仓库，`archive-source` 指向保存旧源码的分叉，`upstream` 仅保留原始已清空仓库的出处。

## 当前状态与下一步

2026-12-22 已完成：创建个人 Fork、确认 509 个历史提交、建立原版基线标签、拉取当前完整源码、保存原始 README、补齐交接文档。原作者 0.1.29 release APK 在 Android 14 电视上安装并启动成功，首次协议与账号登录由用户处理；尚未验收实际播放。

本次工作没有安装 JDK / SDK，也没有重新编译应用。下一步依次是：

1. 准备 JDK 17 / SDK 36，运行已有单元测试和 debug 构建。
2. 确定自维护版本的包名、长期签名备份和原版数据迁移方案。
3. 把 APK 与 Ijk 内核更新地址迁到自己可控制的发布源，再测试完整升级流程。
4. 按实际使用问题逐项维护，保留原版标签用于差异对比和回归。
