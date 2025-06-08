[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse" />

# ErisPulse

**Стандарты организации, переиспользуемый CI и community-файлы для репозиториев ErisPulse**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse">
</p>

</div>

---

ErisPulse — событийно-управляемый модульный асинхронный Python-фреймворк для ботов: бизнес-код пишется один раз, адаптеры берут на себя различия платформ. Этот репозиторий содержит стандарты уровня организации и общие файлы.

## Онлайн

| Страница | Ссылка |
|------|------|
| Сайт и документация | [www.erisdev.com](https://www.erisdev.com) |
| Маркетплейс модулей | [www.erisdev.com/#market](https://www.erisdev.com/#market) |
| Демо Dashboard | [dashdemo.erisdev.com](https://dashdemo.erisdev.com) |
| Workbench | [workbench.erisdev.com](https://workbench.erisdev.com) |
| Обсуждения | [GitHub Discussions](https://github.com/ErisPulse/ErisPulse/discussions) |

## Репозитории

| Репозиторий | Что это |
|------|------|
| [ErisPulse](https://github.com/ErisPulse/ErisPulse) | Фреймворк |
| [ErisPulse-Dashboard](https://github.com/ErisPulse/ErisPulse-Dashboard) | Веб-панель администрирования |
| [ErisPulse-ModuleRepo](https://github.com/ErisPulse/ErisPulse-ModuleRepo) | Реестр модулей и адаптеров |
| [ErisPulse-Workbench](https://github.com/ErisPulse/ErisPulse-Workbench) | Центр идентификации и рабочая среда автора |
| [ErisPulse-App](https://github.com/ErisPulse/ErisPulse-App) | Десктопный и Android-клиент |

## Содержимое этого репозитория

| Путь | Назначение |
|------|------|
| [STANDARDS.md](STANDARDS.md) | Стандарты репозиториев организации; AGENTS.md каждого репозитория может ужесточать, но не ослаблять |
| [AGENTS.md](AGENTS.md) | Правила разработки этого репозитория |
| `.github/workflows/adapter-ci.yml` | Переиспользуемый CI-гейт организации (workflow_call: lint + офлайн pytest + build) |
| `assets/badges/` | Ассеты бейджей, на которые ссылаются cross-repo raw URL; пути и имена файлов стабильны |
| `ISSUE_TEMPLATE/`, `CODE_OF_CONDUCT.md`, `SECURITY.md` | Community-файлы уровня организации |
| `profile/README.md` | Страница профиля организации; зеркально совпадает с этим README |

## Участие

Написали модуль или адаптер? Опубликуйте его в [Workbench](https://workbench.erisdev.com) или загляните в [Discussions](https://github.com/ErisPulse/ErisPulse/discussions).

## Лицензия

[MIT License](LICENSE)