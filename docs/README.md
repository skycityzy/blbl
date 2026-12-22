# 文档导航

本目录承接个人维护所需的架构、需求、来源和历史记录，应用源码继续放在原有 app/。

| 入口 | 作用 |
|---|---|
| [架构](architecture/ARCHITECTURE.md) | 模块边界、播放和更新链路、构建约束 |
| [当前需求](requirements/current.md) | 已完成保全事项、待验证构建、签名与更新源迁移 |
| [来源调研](research/2026-12/source-recovery.md) | 原版提交、分叉来源、APK 校验和与验证限制 |
| [归档入口](archive/README.md) | 已完成任务及归档方式 |
| [原始 README](upstream/README.md) | 原作者功能说明、鸣谢和使用说明，按原文存档 |
| [发布与迁移](runbooks/release-and-migration.md) | 长期签名、标签发布、自动更新和受保护的电视迁移步骤 |

构建产物位于 app/build/；不含隐私的本地交付物进入 output/，临时材料进入 tmp/，均不提交。需要完整接手背景时先回到根 README.md。
