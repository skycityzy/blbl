# 自维护版发布交接

2026-12-22，按用户要求接管编译、长期签名、发布及自动更新，保留原版的导出/导入格式和回退。正式包名 io.github.skycityzy.blbl，namespace 保留 blbl.cat3399。

[0.1.30 / versionCode 33](https://github.com/skycityzy/blbl/releases/tag/v0.1.30) 已通过 [签名发布流水线](https://github.com/skycityzy/blbl/actions/runs/51050567369)。97 项单元测试通过，APK、GitHub 资产摘要、SHA256SUMS 与 release-metadata.json 一致，证书与 config/release.properties 一致。Android 14 设备后台并存安装成功，原版播放器前台未变。

用户明确暂缓切换前台。账号/设置导出导入、视频播放和实际 OTA 安装界面尚未验收；原版保留，没有卸载或清数据。后续按 [发布与迁移手册](../../../runbooks/release-and-migration.md) 接续，不能把后台安装当作迁移完成。

私钥由维护者在独立本地私有工作区保管并备份，仓库只持有公有指纹及加密 Actions Secrets。后续发布使用 scripts/publish.ps1，版本和编号递增，不移动标签、不覆写旧 Release、不重新生成签名身份。
