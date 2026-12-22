# 发布、自动更新与原版迁移

## 发布身份

正式包名 io.github.skycityzy.blbl，界面显示“Blbl 自维护”；调试包为 io.github.skycityzy.blbl.debug。代码 namespace 保留 blbl.cat3399，以减少无关改动。原版包名 blbl.cat3399，继续保留用于回退。

正式签名证书 SHA-256：47c84d4859a48ec435f38fb6186802b0486299c0518e4068add658854868bf9b。config/release.properties 只记录公有身份；私钥和密码在维护者本地工作区私有目录，以及 GitHub Actions 加密 Secrets 中。不能重新生成身份来“修复”构建失败。

## 发布步骤

先完成代码修改、CI 和评审，把已确认的改动合入 main。更新日志应说明用户可感知行为和验证结果，不放设备账号或家庭网络信息。

在 PowerShell 中先预览下一版本，参数按当前 version.properties 递增：

```powershell
.\scripts\publish.ps1 -Version 0.1.31 -VersionCode 34 -NotesFile '外部更新说明文件.md'
# 确认预览后实际提交版本和推送标签：
.\scripts\publish.ps1 -Version 0.1.31 -VersionCode 34 -NotesFile '外部更新说明文件.md' -Publish
```

脚本要求 main 干净且与 origin/main 一致，只提交 version.properties 与 CHANGELOG.md，并原子推送 main 和新标签。不要移动已发布标签，不覆盖旧 Release 资产。第一次 0.1.30 初始化由接手任务建立，后续才使用递增脚本。

Signed release 工作流会执行已有单元测试，使用 JDK 17 / SDK 36 / Build Tools 34.0.0 构建，解码长期 PKCS#12 到 runner 临时目录，用后删除。构建后核对包名、版本和证书，生成摘要及 release-metadata.json；发布前比较上一版 versionCode 和身份，然后先创建草稿、上传完整资产，最后发布为 latest。构建失败不会发布半成品。

四项 Secrets：RELEASE_KEYSTORE_BASE64、RELEASE_STORE_PASSWORD、RELEASE_KEY_ALIAS、RELEASE_KEY_PASSWORD。Fork 不继承原作者签名；本仓库已经使用自己的长期身份。旧 R2/API19 发布工作流已经退役。

## 自动更新约定

Release 的稳定资产名是 blbl-latest-release.apk、CHANGELOG.md、SHA256SUMS、release-metadata.json；同时保留带版本号的 blbl-VERSION-release.apk。

正式版冷启动检查自己的 latest/CHANGELOG.md；自动检查开关默认开启，也能在设置页检查。选择版本后从自己的对应标签下载，核对 SHA256SUMS 中的精确文件名，再校验安装包包名与当前签名。安装调用 Android 系统安装器，仍需在电视确认；不 root、不静默绕过系统安装规则。

调试版不走自动更新。Ijk 插件固定使用同仓库 ijk-kernel-v0.1.29 依赖 Release，四种 ABI 的 ZIP、ELF 架构和摘要已核对；它标记为预发布，不成为应用 latest。原生库未做重编译二进制比对，来源和摘要随资产提供。

## 这台电视的迁移路径

电视没有 ACTION_OPEN_DOCUMENT 系统文件选择器。原版导出会回退到自身外部文件目录 exports，可用 ADB 拉取用户主动导出的文件。自维护版增加 DUMP 权限保护的写入接口，只暂存文件，不自动读取原版私有目录、不自动应用账号。

1. 允许短暂停播后，在原版“设置 → 导出/入配置”选择“导出配置与登录状态”。
2. 本地工作区运行 blbl_migrate.py。它拉取最新原版导出，校验格式，立即用 Windows CurrentUser DPAPI 加密本地备份，再通过 ADB content write 暂存到自维护版。
3. 自维护版 SettingsActivity 仅允许自身或持有 DUMP 权限的维护进程从外部启动；脚本打开设置，选择“导入原版迁移文件”，阅读覆盖说明并确认。
4. 导入仍调用原有 AppConfigBackup 格式和逻辑；成功后删除暂存文件并重启。检查账号、主题、自动更新开关和播放，再清理原版本次导出的临时明文。
5. 保留原版与其数据；遇到问题退回原版。没有用户进一步要求，不卸载原版、不清数据。

迁移导出的 JSON 包含 Cookie/登录状态，不能打印或提交。ContentProvider 的读写权限均为 Android DUMP，且只支持 /backup 写入；普通应用没有该权限，也不能使用接口读取备份。暂存文件位于自维护应用私有目录，导入需应用内确认。

2026-12-22 用户随后明确要求“先保留播放，稍后再切换”。因此前台导出/导入和新版本播放验收暂缓，保留原版播放；构建、发布与不切换前台的并存安装可以继续。

## 备份与故障处理

本地私钥是加密 PKCS#12；密码使用 DPAPI CurrentUser 保护。维护者应在当前 Windows 账户仍可使用时运行工作区 export_signing_backup.py，输入新的离线恢复密码，把同一私钥重新加密导出到离线介质。不要在终端或聊天打印密码。

升级失败先记录当前包版本、下载摘要和错误。签名不符、包名不符或校验失败都应停止安装；保留现有应用和数据，修复发布源或构建输入。发布 job 是只增不覆写的流程，失败后先查看草稿/标签状态，不自动重发或 force push。
