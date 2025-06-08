[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse" />

# ErisPulse

**ErisPulse 組織全体の規範、再利用可能な CI、コミュニティファイル**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse">
</p>

</div>

---

ErisPulse はイベント駆動・モジュール式・非同期の Python ボットフレームワークです。ビジネスコードは一度書けばよく、アダプターがプラットフォームの違いを処理します。本リポジトリは組織レベルの規範と共有ファイルを格納します。

## オンライン

| ページ | リンク |
|------|------|
| 公式サイトとドキュメント | [www.erisdev.com](https://www.erisdev.com) |
| モジュールマーケット | [www.erisdev.com/#market](https://www.erisdev.com/#market) |
| Dashboard デモ | [dashdemo.erisdev.com](https://dashdemo.erisdev.com) |
| Workbench | [workbench.erisdev.com](https://workbench.erisdev.com) |
| ディスカッション | [GitHub Discussions](https://github.com/ErisPulse/ErisPulse/discussions) |

## リポジトリ

| リポジトリ | 説明 |
|------|------|
| [ErisPulse](https://github.com/ErisPulse/ErisPulse) | フレームワーク本体 |
| [ErisPulse-Dashboard](https://github.com/ErisPulse/ErisPulse-Dashboard) | Web 管理パネル |
| [ErisPulse-ModuleRepo](https://github.com/ErisPulse/ErisPulse-ModuleRepo) | モジュールとアダプターのレジストリ |
| [ErisPulse-Workbench](https://github.com/ErisPulse/ErisPulse-Workbench) | アイデンティティセンターとクリエイターワークベンチ |
| [ErisPulse-App](https://github.com/ErisPulse/ErisPulse-App) | デスクトップと Android クライアント |

## 本リポジトリの内容

| パス | 用途 |
|------|------|
| [STANDARDS.md](STANDARDS.md) | 組織リポジトリ規範。各リポジトリの AGENTS.md は厳格化のみ可能で、緩和は不可 |
| [AGENTS.md](AGENTS.md) | 本リポジトリの開発ルール |
| `.github/workflows/adapter-ci.yml` | 組織再利用 CI ゲート（workflow_call：lint + オフライン pytest + build） |
| `assets/badges/` | バッジアセット。リポジトリ横断の raw URL で参照されるため、パスとファイル名は安定 |
| `ISSUE_TEMPLATE/`、`CODE_OF_CONDUCT.md`、`SECURITY.md` | 組織レベルのコミュニティファイル |
| `profile/README.md` | 組織プロフィールページ。本 README とミラー一致 |

## 参加

モジュールやアダプターを作りましたか？ [Workbench](https://workbench.erisdev.com) でセルフ公開するか、[Discussions](https://github.com/ErisPulse/ErisPulse/discussions) で挨拶してください。

## ライセンス

[MIT License](LICENSE)