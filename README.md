<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse" />

# ErisPulse

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse">
</p>

</div>

---

ErisPulse 是事件驱动、模块化、异步的 Python 机器人框架：业务代码只写一次，平台差异由适配器处理。本仓存放组织级规范与共享文件。

ErisPulse is an event-driven, modular, asynchronous Python bot framework: business code is written once, adapters handle platform differences. This repository holds the organization-level standards and shared files.

## 在线入口 / Online

| 页面 / Page | 链接 / Link |
|------|------|
| 官网与文档 / Website & docs | [www.erisdev.com](https://www.erisdev.com) |
| 模块市场 / Module market | [www.erisdev.com/#market](https://www.erisdev.com/#market) |
| 控制台演示 / Dashboard demo | [dashdemo.erisdev.com](https://dashdemo.erisdev.com) |
| 创作者工作台 / Workbench | [workbench.erisdev.com](https://workbench.erisdev.com) |
| 社区讨论 / Discussions | [GitHub Discussions](https://github.com/ErisPulse/ErisPulse/discussions) |

## 仓库 / Repositories

| 仓库 / Repo | 说明 / What it is |
|------|------|
| [ErisPulse](https://github.com/ErisPulse/ErisPulse) | 框架 / The framework |
| [ErisPulse-Dashboard](https://github.com/ErisPulse/ErisPulse-Dashboard) | Web 管理面板 / Web admin panel |
| [ErisPulse-ModuleRepo](https://github.com/ErisPulse/ErisPulse-ModuleRepo) | 模块与适配器索引 / Module and adapter registry |
| [ErisPulse-Workbench](https://github.com/ErisPulse/ErisPulse-Workbench) | 身份中心与创作者工作台 / Identity center and creator workbench |
| [ErisPulse-App](https://github.com/ErisPulse/ErisPulse-App) | 桌面与 Android 客户端 / Desktop and Android client |

## 本仓内容 / This repository

| 路径 / Path | 用途 / Purpose |
|------|------|
| [STANDARDS.md](STANDARDS.md) | 组织仓库规范；各仓 AGENTS.md 可加严不得放宽 / Organization repository standards; per-repo AGENTS.md may tighten, never relax |
| [AGENTS.md](AGENTS.md) | 本仓开发规范 / Development rules for this repository |
| `.github/workflows/adapter-ci.yml` | 组织复用 CI 门禁（workflow_call：lint + 离线 pytest + build） / Reusable organization CI gate |
| `assets/badges/` | 被跨仓 raw URL 引用的徽章资产，路径与文件名稳定 / Badge assets referenced by cross-repo raw URLs; paths and filenames are stable |
| `ISSUE_TEMPLATE/`, `CODE_OF_CONDUCT.md`, `SECURITY.md` | 组织级社区文件 / Organization-level community files |
| `profile/README.md` | 组织主页，与本 README 互为镜像 / Organization profile page; mirrors this README |

## 参与 / Get involved

写了模块或适配器？到 [Workbench](https://workbench.erisdev.com) 发布，或来 [Discussions](https://github.com/ErisPulse/ErisPulse/discussions) 聊聊。

Built a module or an adapter? Publish it on Workbench, or say hi in Discussions.

## 许可证 / License

[MIT License](LICENSE)
