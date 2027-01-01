# .github

[![Repo checks](https://github.com/Atelier-Official/.github/actions/workflows/repo-checks.yml/badge.svg?branch=main)](https://github.com/Atelier-Official/.github/actions/workflows/repo-checks.yml)

**Atelier-Official** 组织主页与公共配置仓库。

## 组织主页

- 主页内容：[`profile/README.md`](https://github.com/Atelier-Official/.github/blob/main/profile/README.md)
- 横幅资源：[`profile/assets/org-hero.svg`](https://github.com/Atelier-Official/.github/blob/main/profile/assets/org-hero.svg)
- 备用资源：[`assets/org-hero.svg`](assets/org-hero.svg)
- 组织主页：<https://github.com/Atelier-Official>
- 工坊官网：<https://atelier-official.github.io/>
- 工坊日志：<https://atelier-official.github.io/#journal>
- 常见问题：<https://atelier-official.github.io/#faq>
- 官网源码：<https://github.com/Atelier-Official/Atelier-Official.github.io>
- 工坊社区：<https://github.com/orgs/Atelier-Official/discussions>

## 社区默认配置

以下文件会作为组织内各仓库的默认社区配置生效：

| 文件 | 用途 |
| :--- | :--- |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | 工坊公约 |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | 贡献指南 |
| [`SECURITY.md`](SECURITY.md) | 安全策略与漏洞报告流程 |
| [`SUPPORT.md`](SUPPORT.md) | 获取帮助的渠道说明 |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE) | 默认 Issue 表单与模板选择配置 |
| [`.github/DISCUSSION_TEMPLATE/`](.github/DISCUSSION_TEMPLATE) | Discussions 分类表单（公告 / 想法 / 提问 / 分享） |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | 默认 PR 自查模板 |

## 质量检查

| 文件 | 用途 |
| :--- | :--- |
| `tools/check_repo.py` | 仓库健康检查：必需社区文件、公开联系方式、组织主页不列出 fork 项目、本地链接与图片、模板 YAML 语法、外部链接 |
| `.markdownlint.json` | Markdown 格式校验配置（关闭 `MD013`、`MD033`、`MD041`，保留组织主页横幅 HTML 与 GitHub 模板块） |
| `.github/workflows/repo-checks.yml` | 推送、PR、每周定时与手动触发：链接 / 模板检查与 Markdown 格式校验 |

- 本地校验：`python tools/check_repo.py`（需安装 `PyYAML`，例如 `python -m pip install pyyaml`）；仅做离线校验时加 `--no-external`。
- 本地 Markdown 校验：`npx --yes markdownlint-cli2@0.25.0 "**/*.md"`。
- 工作流每周一 03:27 UTC 与手动触发时检查外部链接，推送和 PR 时同样运行完整检查。

## 许可

公共文档与配置以 [MIT License](LICENSE) 发布；`Atelier-Official` 名称、赤金折扇徽记与品牌视觉不随代码许可授予商标权。
