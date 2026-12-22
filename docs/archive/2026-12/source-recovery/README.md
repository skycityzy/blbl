# 原版恢复与个人维护交接

2026-12-22，用户要求恢复 cat3399/blbl 归档前版本、给海信电视安装，并复刻源码到自己的账号。

已建立 [skycityzy/blbl](https://github.com/skycityzy/blbl)，源码来自 yangchaobalck/blbl 保留的原始提交 cd09bd903e6d0c22f5986580c2105796d8df6471；509 个提交保留，upstream-v0.1.29 固定此基线。业务源码和构建依赖没有修改；个人维护文档单独新增，原始 README 仍在 docs/upstream/。

原作者 0.1.29 release APK 已在 Android 14 电视安装、启动并加载首页。首次协议、登录与播放验收未代用户完成。安装包和源码完整性记录见 [来源调研](../../../research/2026-12/source-recovery.md)。

本次仅完成源码保全和原版安装，不表示本 Fork 已构建或具备自己的发布签名。下一步按 [当前需求](../../../requirements/current.md) 准备构建环境、签名/包名方案和更新源迁移。
