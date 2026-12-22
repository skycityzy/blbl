# 当前架构与发布边界

## 应用基线

原版 0.1.29 在 upstream-v0.1.29 保全。当前正式 applicationId 为 io.github.skycityzy.blbl，调试包附加 .debug；namespace 保留 blbl.cat3399，不批量重命名模块。

## 模块与数据流

ui/feature 接收遥控器和触摸输入，core/api、core/net 获取平台数据，core/account 与 core/prefs 保存账号及偏好。feature/player 和直播页使用 Media3 或 IjkPlayer；app/src/main/proto、res 分别管理协议和界面资源。

core/update/ReleaseAssets 定义自己的 Release 地址和 SHA256SUMS 解析，ApkUpdater 负责下载、摘要核对、包名/签名核对与系统安装器调用，ApkUpdateFlow 提供进度和确认界面。正式版由 MainActivity 冷启动检查更新，开发版禁止此更新通道。

## 迁移边界

原版只通过自身导出功能提供 JSON，不访问其受保护目录。原有 AppConfigBackup schema 2 支持配置和登录状态，导入时恢复当前自维护包的数据。MigrationImportProvider 的读写权限均为 Android DUMP，只接收固定 /backup 写入，不提供读取。暂存位于当前应用私有文件目录，应用内确认后才应用，成功后删除。

SettingsActivity 对外启动也由 DUMP 权限保护，供 ADB 维护使用；应用内部导航不受影响。没有根权限、共享 UID、放宽系统保护或签名替换。

## 构建和发布

version.properties → JDK 17 / Gradle 8.7 / AGP 8.5.2 / Kotlin 1.9.24 / SDK 36 → 单元测试 → 持久 PKCS#12 签名 → APK 公有身份校验 → 完整 Release 草稿 → 发布 latest。

config/release.properties 固定包名和证书指纹。GitHub Actions Secrets 只在签名步骤注入，keystore 位于 runner 临时目录并清理。发布 job 具有 contents:write，构建/测试 job 仅 read。版本标签不可变，既有 Release 不覆盖，版本编号和证书身份须与上一版一致演进。

正式 APK 更新和 Ijk 插件分离；插件固定使用 ijk-kernel-v0.1.29 依赖 Release，不能覆盖应用的 latest。旧作者日志上传入口已禁用，普通诊断仅本地导出。

## 现场验证边界

CI 和包身份校验不等于播放、账号或设备更新界面已经验收。原版保留供回退；电视忙碌时不切换前台，账号迁移和实际更新安装按用户允许的窗口执行。
