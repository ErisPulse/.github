# ErisPulse .github 开发事项

你必须遵守以下规则：

## 协议与兼容
- 1. 组织规范单一来源：STANDARDS.md 适用全部仓库，各仓 AGENTS.md 可加严不得放宽；规范变更须评估已落地仓库的同步面
- 2. `.github/workflows/adapter-ci.yml` 为组织复用门禁（workflow_call：lint（含 MIN_SDK 声明检查）+ 离线 pytest + build）：被调用方 required check 的 job 名是契约，不得改名；输入/输出变更须向后兼容全部调用仓；`check_min_sdk.py` 覆盖适配器/模块/驱动/CLI 四类入口点组（get_meta 优先于类属性），模块/驱动/CLI 仓在各自现有 lint job 内加 step 调用
- 3. `assets/badges/`（official.svg/ecosystem.svg 等）被跨仓 raw URL 引用，路径与文件名不得破坏
- 4. `profile/README.md` 为组织主页，根 README.md 与其镜像一致；ISSUE_TEMPLATE/CODE_OF_CONDUCT/SECURITY 为组织级社区文件

## 代码与测试
- 5. workflow 命名双语（English / 中文）、无 emoji、无营销语；文件名 kebab-case；required check job 名保持字节级稳定
- 6. 复用 workflow 改动须验证调用方兼容（安装来源、venv 与 setup-uv 预建环境不冲突、离线测试约束）；行为参数集中定义
- 7. 注释只写客观事实，不写设计缘由与历史叙事

## 文档与发布
- 8. 文档简洁事实式，无营销语、无 emoji；规范条目用规则句式，不写过程叙事
- 9. 用户可感知变更记净差异，不记过程；模板与规范同步更新，不留相互矛盾的旧条款

## 提交信息
- 10. 一行主题：Conventional Commits 类型前缀 + 中文概述；禁括号副标题、禁过程状态注记；细节归 CHANGELOG