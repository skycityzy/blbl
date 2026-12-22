# 归档前 Blbl 源码与 APK 恢复

核验日期：2026-12-22。

## 问题

原项目已归档，能否取得归档前版本供电视安装，并保存在用户账号持续维护？

## 来源

- [原项目公告](https://github.com/cat3399/blbl)：当前 README 表示源码、安装包及文档已经下架。
- [原 Release 列表](https://github.com/cat3399/blbl/releases)：实测列表为空。
- [保留源码的分叉提交](https://github.com/yangchaobalck/blbl/commit/cd09bd903e6d0c22f5986580c2105796d8df6471)：作者为 cat3399，提交信息为 update CHANGELOG。
- [该提交的 CHANGELOG](https://github.com/yangchaobalck/blbl/blob/cd09bd903e6d0c22f5986580c2105796d8df6471/CHANGELOG.md)：顶层版本为 0.1.29。
- [原 APK 更新代码](https://github.com/yangchaobalck/blbl/blob/cd09bd903e6d0c22f5986580c2105796d8df6471/app/src/main/java/blbl/cat3399/core/update/ApkUpdater.kt)：给出作者版本化 APK 下载地址。
- [作者 0.1.29 release APK](https://cat3399.top/blbl/blbl-0.1.29-release.apk)：2026-12-22 实测 HTTP 200，并下载验证。
- [个人维护仓库](https://github.com/skycityzy/blbl)：由保留源码的分叉创建，属于原项目 Fork 网络。

## 检索与实测

先用 Grok MCP 搜索；当时主服务不可用，返回标记为 degraded 的 Tavily 真实检索结果。随后使用其他网页检索及 GitHub 插件、公开/已登录官方 API，交叉核对原 Release 索引与当前分叉提交；关键结论以 API、Git、源码和 APK 实测为准。

原版 0.1.29 对应提交 cd09bd903e6d0c22f5986580c2105796d8df6471。创建的 Fork 保留 509 个提交；本地不是浅克隆，使用 blob:none 按需获取历史文件，当前检出源码完整，原始版本另有完整 ZIP 备份。固定标签 upstream-v0.1.29 指向原始提交。

APK 信息：

| 项目 | 值 |
|---|---|
| 下载文件大小 | 5,237,828 bytes |
| SHA-256 | 2c93ff4b4a9a885e2b15075c45e21fc0d4dbb264b91fbd53fc586360ea159bc6 |
| 包名 | blbl.cat3399 |
| versionName / versionCode | 0.1.29 / 32 |
| minSdk / targetSdk | 21 / 36 |
| debuggable | false |
| 签名格式元数据 | APK v1、v2 |
| 证书 SHA-256 | 66c43a0aa790f472d581778a6f8b60b671e2aa0a3d4624a51a1ebb65af6bf179 |

APK ZIP CRC 校验通过。电视 Android 安装器返回 Success，启动 Activity 正常，应用进程仍在，首页内容加载。首次协议未代用户接受，账号未登录，未测试实际播放。

原始源码 ZIP SHA-256 为 913e915e4928ada8e118a4830af5ae68bbd2a434eae90988c1d40192447bfc6b，大小 26,046,324 bytes；ZIP comment 为完整原始提交 SHA。build.gradle.kts、ApkUpdater.kt、CHANGELOG.md 的 Git blob ID 与 API 返回一致。

## 方案与决策

直接 Fork 已清空的原仓库会失去期望的源码入口，因此从同一 Fork 网络中仍保存精确原版提交的分叉恢复，并在个人仓库中固定标签。安装使用源码指向的作者下载端点取得的 release APK，无需重新签名或采用其他维护者的改版。

## 限制与推断

原 GitHub Release 和资产摘要已删除，无法独立比对当年 Release 的资产摘要；本次记录的证书指纹不能单独证明原 GitHub 资产身份。下载源来自该版本原始代码，版本化地址、服务器修改时间、包版本和安装结果相符，来源判断基于这些证据。尚未从本 Fork 重建 APK，也未作可复现二进制比对。

## 后续

完成本地构建验证，确定自己的签名和包名方案，再迁移 APK 与 Ijk 内核更新链路。继续使用原版时，由用户自行确认首次协议和登录。
