[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse" />

# ErisPulse

**Organization-wide standards, reusable CI and community files for ErisPulse repositories**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse">
</p>

</div>

---

ErisPulse is an event-driven, modular, asynchronous Python bot framework: business code is written once, adapters handle platform differences. This repository holds the organization-level standards and shared files.

## Online

| Page | Link |
|------|------|
| Website & docs | [www.erisdev.com](https://www.erisdev.com) |
| Module market | [www.erisdev.com/#market](https://www.erisdev.com/#market) |
| Dashboard demo | [dashdemo.erisdev.com](https://dashdemo.erisdev.com) |
| Workbench | [workbench.erisdev.com](https://workbench.erisdev.com) |
| Discussions | [GitHub Discussions](https://github.com/ErisPulse/ErisPulse/discussions) |

## Repositories

| Repo | What it is |
|------|------|
| [ErisPulse](https://github.com/ErisPulse/ErisPulse) | The framework |
| [ErisPulse-Dashboard](https://github.com/ErisPulse/ErisPulse-Dashboard) | Web admin panel |
| [ErisPulse-ModuleRepo](https://github.com/ErisPulse/ErisPulse-ModuleRepo) | Module and adapter registry |
| [ErisPulse-Workbench](https://github.com/ErisPulse/ErisPulse-Workbench) | Identity center and creator workbench |
| [ErisPulse-App](https://github.com/ErisPulse/ErisPulse-App) | Desktop and Android client |

## This repository

| Path | Purpose |
|------|------|
| [STANDARDS.md](STANDARDS.md) | Organization repository standards; per-repo AGENTS.md may tighten, never relax |
| [AGENTS.md](AGENTS.md) | Development rules for this repository |
| `.github/workflows/adapter-ci.yml` | Reusable organization CI gate (workflow_call: lint + offline pytest + build) |
| `assets/badges/` | Badge assets referenced by cross-repo raw URLs; paths and filenames are stable |
| `ISSUE_TEMPLATE/`, `CODE_OF_CONDUCT.md`, `SECURITY.md` | Organization-level community files |
| `profile/README.md` | Organization profile page; mirrors this README |

## Get involved

Built a module or an adapter? Publish it on [Workbench](https://workbench.erisdev.com), or say hi in [Discussions](https://github.com/ErisPulse/ErisPulse/discussions).

## License

[MIT License](LICENSE)