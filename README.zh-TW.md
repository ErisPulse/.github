[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse" />

# ErisPulse

**ErisPulse 組織級規範、復用 CI 與社區文件**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse">
</p>

</div>

---

ErisPulse 是事件驅動的模組化異步 Python 機器人框架：業務代碼寫一次，適配器處理平台差異。本倉庫存放組織級規範與共享文件。

## 在線訪問

| 頁面 | 鏈接 |
|------|------|
| 官網與文檔 | [www.erisdev.com](https://www.erisdev.com) |
| 模組市場 | [www.erisdev.com/#market](https://www.erisdev.com/#market) |
| Dashboard 演示 | [dashdemo.erisdev.com](https://dashdemo.erisdev.com) |
| Workbench | [workbench.erisdev.com](https://workbench.erisdev.com) |
| 討論區 | [GitHub Discussions](https://github.com/ErisPulse/ErisPulse/discussions) |

## 倉庫

| 倉庫 | 說明 |
|------|------|
| [ErisPulse](https://github.com/ErisPulse/ErisPulse) | 框架本體 |
| [ErisPulse-Dashboard](https://github.com/ErisPulse/ErisPulse-Dashboard) | Web 管理面板 |
| [ErisPulse-ModuleRepo](https://github.com/ErisPulse/ErisPulse-ModuleRepo) | 模組與適配器註冊表 |
| [ErisPulse-Workbench](https://github.com/ErisPulse/ErisPulse-Workbench) | 身份中心與創作者工作台 |
| [ErisPulse-App](https://github.com/ErisPulse/ErisPulse-App) | 桌面與安卓客戶端 |

## 本倉庫內容

| 路徑 | 用途 |
|------|------|
| [STANDARDS.md](STANDARDS.md) | 組織倉庫規範；各倉 AGENTS.md 可加嚴，不得放寬 |
| [AGENTS.md](AGENTS.md) | 本倉庫開發規則 |
| `.github/workflows/adapter-ci.yml` | 組織復用 CI 門禁（workflow_call：lint + 離線 pytest + build） |
| `assets/badges/` | 徽章資源，被跨倉 raw URL 引用；路徑與文件名保持穩定 |
| `ISSUE_TEMPLATE/`、`CODE_OF_CONDUCT.md`、`SECURITY.md` | 組織級社區文件 |
| `profile/README.md` | 組織主頁；與本 README 鏡像一致 |

## 參與

寫了一個模組或適配器？到 [Workbench](https://workbench.erisdev.com) 自助發佈，或在 [Discussions](https://github.com/ErisPulse/ErisPulse/discussions) 打個招呼。

## 許可證

[MIT License](LICENSE)