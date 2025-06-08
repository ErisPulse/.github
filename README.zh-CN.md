[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse" />

# ErisPulse

**ErisPulse 组织级规范、复用 CI 与社区文件**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse">
</p>

</div>

---

ErisPulse 是事件驱动的模块化异步 Python 机器人框架：业务代码写一次，适配器处理平台差异。本仓库存放组织级规范与共享文件。

## 在线访问

| 页面 | 链接 |
|------|------|
| 官网与文档 | [www.erisdev.com](https://www.erisdev.com) |
| 模块市场 | [www.erisdev.com/#market](https://www.erisdev.com/#market) |
| Dashboard 演示 | [dashdemo.erisdev.com](https://dashdemo.erisdev.com) |
| Workbench | [workbench.erisdev.com](https://workbench.erisdev.com) |
| 讨论区 | [GitHub Discussions](https://github.com/ErisPulse/ErisPulse/discussions) |

## 仓库

| 仓库 | 说明 |
|------|------|
| [ErisPulse](https://github.com/ErisPulse/ErisPulse) | 框架本体 |
| [ErisPulse-Dashboard](https://github.com/ErisPulse/ErisPulse-Dashboard) | Web 管理面板 |
| [ErisPulse-ModuleRepo](https://github.com/ErisPulse/ErisPulse-ModuleRepo) | 模块与适配器注册表 |
| [ErisPulse-Workbench](https://github.com/ErisPulse/ErisPulse-Workbench) | 身份中心与创作者工作台 |
| [ErisPulse-App](https://github.com/ErisPulse/ErisPulse-App) | 桌面与安卓客户端 |

## 本仓库内容

| 路径 | 用途 |
|------|------|
| [STANDARDS.md](STANDARDS.md) | 组织仓库规范；各仓 AGENTS.md 可加严，不得放宽 |
| [AGENTS.md](AGENTS.md) | 本仓库开发规则 |
| `.github/workflows/adapter-ci.yml` | 组织复用 CI 门禁（workflow_call：lint + 离线 pytest + build） |
| `assets/badges/` | 徽章资源，被跨仓 raw URL 引用；路径与文件名保持稳定 |
| `ISSUE_TEMPLATE/`、`CODE_OF_CONDUCT.md`、`SECURITY.md` | 组织级社区文件 |
| `profile/README.md` | 组织主页；与本 README 镜像一致 |

## 参与

写了一个模块或适配器？到 [Workbench](https://workbench.erisdev.com) 自助发布，或在 [Discussions](https://github.com/ErisPulse/ErisPulse/discussions) 打个招呼。

## 许可证

[MIT License](LICENSE)