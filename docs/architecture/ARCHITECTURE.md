# 当前架构与维护边界

## 范围和基线

本项目是一个原生 Android 应用，包名 blbl.cat3399；保全基线为原作者 0.1.29 / cd09bd903e6d0c22f5986580c2105796d8df6471。本轮没有改动业务代码、构建依赖或设备设置。

## 主要模块

- app/src/main/java/blbl/cat3399/ui：应用主入口。
- feature：推荐、搜索、点播、直播、用户页面等功能；feature/player 包含播放器活动、交互及 engine 实现。
- core/api、core/net：平台接口、HTTP 和数据转换；core/account 管理账号，core/prefs 管理偏好。
- core/theme、core/tv、core/ui：主题、遥控器和共享界面能力。
- core/update/ApkUpdater.kt：版本信息、APK 下载和系统安装器调用。
- app/src/main/proto 与 app/src/main/res：协议定义、布局、主题、图像和本地化资源。
- app/src/test：现有 JVM 单元测试；app/libs/ijkplayer-cmake-release.aar 是已跟踪的播放器接口依赖。

## 数据流

触摸/遥控器输入 → ui/feature 页面 → core/api 与 core/net → 平台接口 → 页面数据或播放信息 → Media3 / IjkPlayer。账号和设置由 core/account 与 core/prefs 保存。

Media3 是可直接使用的默认播放器。Ijk 原生库被 release 打包规则排除，通过 feature/player/engine/IjkPlayerPlugin.kt 按需下载加载；AAR、原生插件和应用必须分别保持兼容。

## 构建与发布

Gradle Wrapper 8.7 → AGP 8.5.2 / Kotlin 1.9.24 → compileSdk 36 / targetSdk 36 / minSdk 21。JDK 使用 17。版本名和版本编号由 Gradle 属性传入，不传时回落到 0.1.0 / 1。

原有 .github/workflows 包含 debug、release、API19 release 和 Ijk 内核工作流。它们依赖各自输入、签名或可选存储配置，Fork 不携带原仓库 Secrets；本次未触发构建和发布。

## 关键边界

1. 保全标签不动，个人维护通过新增提交演进。
2. APK 更新与 Ijk 内核下载是独立外部依赖，接管更新时同时检查。
3. 保留原版数据需要先解决包名和签名兼容；新签名不能直接覆盖原版。
4. 本次电视安装使用作者下载源的原版 APK，不是从本 Fork 新编译的 APK。
5. 不把首页成功加载等同于播放、扫码、字幕、弹幕、直播或升级链路验收。
