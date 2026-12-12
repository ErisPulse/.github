# ErisPulse 组织仓库规范

适用：ErisPulse 组织全部仓库。各仓 AGENTS.md 可加严，不得放宽。

## 结构

- 适配器包名 = 项目名去 `ErisPulse-` 前缀；骨架 `<Platform>Adapter/{__init__.py, Core.py, Converter.py}`。
- 模块骨架 `<Name>/{__init__.py, Core.py}`，`BaseModule` 子类。
- 适配器 entry-point 组 `erispulse.adapter`，模块 `erispulse.module`，驱动后端 `erispulse.driver.<类目>`（旧组 `erispulse.storage.backends` 兼容），CLI 命令 `erispulse.cli.commands`。
- 注册名（平台标识）与包名解耦；改包名保留旧名 re-export 垫片一个过渡版本。
- 唯一测试目录 `tests/`；真机/手工脚本入 `tests/manual/`（conftest `collect_ignore`）。

## 能力声明

- 能用标准信号推断的不加标记：文件模型支持以 OB12 `10002` 为信号，适配器实现则用其实现，返回 10002 则框架默认后端兜底。
- 必须声明时用公共属性或嵌套声明类（参照 `ConfigClass`/`services()`），不用私有下划线标记。
- 扩展字段定义（名称/类型/语义/必填条件/不支持行为）写入 `platform-features.md`。
- 驱动 = I/O 实现后端；业务能力是模块。scope/ownership/governance/lifecycle 语义不可替换。

## README

- 居中 logo + 标题 + 一句话价值主张；for-the-badge 徽章（PyPI/Python/License/Stars/Downloads/Powered_by-ErisPulse）；居中 Related 页脚。
- 分语言文件：`README.md`（英）+ `README.zh-CN.md`（中）+ 其它语言；顶部语言链接栏。
- 用法示例只走 sdk 门面（`sdk.module.get`/`sdk.X`/`adapter.Api`/`sdk.storage`），不展示直接 import 后端类。
- 核心文档 `docs/zh-CN` 唯一维护源，其它语言 CI 生成。

## 许可证

- 每仓须有标准 SPDX `LICENSE`，默认 MIT。
- 含第三方代码：MIT `LICENSE` + `NOTICE`。
- 资源类可用 CC BY-NC，明确标注。

## 测试与门禁

- 测试离线：禁真实网络、禁读用户 config、禁硬编码真实群号/用户 ID/凭据。
- 修 bug 先有红测试；异常路径与正常路径同等对待。
- 每个活跃仓库须有 lint + test + build 门禁；适配器复用 `.github/workflows/adapter-ci.yml`（含 MIN_SDK 声明检查）；模块/驱动/CLI 在各自现有 CI lint job 内加 step 调用 `.github/scripts/check_min_sdk.py`（覆盖四类入口点组，job 名不得改）。
- 核心门禁：ruff、basedpyright（0 error）、pytest 矩阵、导入分层/循环检查、裸参数/静默 except 棘轮、i18n 键一致、文档死链、存储三后端真机验证。
- 默认分支 CI 须绿且阻断：branch protection 要求门禁必过、禁直推。

## 依赖

- 运行依赖显式声明；适配器/模块/CLI 框架为软依赖：`dependencies` 不声明 ErisPulse，运行时检测版本；驱动包硬依赖 ErisPulse（后端由框架加载，框架必在）。
- 四类组件（适配器/模块/驱动/CLI 命令）须声明 `min_sdk_version`（PEP 440 字符串字面量）：模块在 `get_meta()` 返回值（`ModuleMeta`/dict），适配器/驱动/CLI 命令在类属性；`get_meta()` 优先于类属性（与运行时 resolver 口径一致）；地板值按实际使用的 SDK API 推断，不得高于运行环境 ErisPulse 版本。
- `pyproject [tool.erispulse].min_sdk` 为市场侧镜像（可选）；存在时须与组件声明一致。
- 核心提交 `uv.lock`，CI 用 `uv sync --locked`。
- 依赖更新由维护者裁定后手动提交。
- 行为参数集中定义（核心进 `Core/constants.py`），不散落硬编码。

## 分支与发布

- `Develop/v2` 开发主线；`main` 发布镜像；release 分支短生命周期；`docs-generated` 产物分支加保护。
- 版本号三处一致：`pyproject.toml` / 包内 `__version__` / `CHANGELOG`。
- 发布走 GitHub Release 触发 PyPI；tag → Release notes 从 CHANGELOG 抽取。
- 维护 core 2.x ↔ adapter 4.x 兼容矩阵。

## 提交信息

- 一行主题：Conventional Commits 类型前缀 + 中文概述。
- 禁括号副标题、禁过程状态注记。
- 只说提交了什么；细节归 CHANGELOG。
- CHANGELOG 记净差异，同主题更新既有条目为最终形态。

## 每仓 AGENTS.md

- 每仓须有 AGENTS.md，覆盖：协议与兼容、代码与测试、文档与发布、提交信息。
- 核心框架另有 `docs/zh-CN/styleguide/engineering.md` 工程纪律。
