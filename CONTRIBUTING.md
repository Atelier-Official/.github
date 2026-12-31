# 贡献指南

感谢你愿意为 **Atelier-Official（异世界工坊）** 出一份力。无论是报告问题、提出想法、补充文档还是提交代码，都欢迎。

## 先讨论，再动手

- 不确定是不是 Bug？先去 [工坊 Discussions](https://github.com/orgs/Atelier-Official/discussions) 的 Q&A 或 Ideas 分区聊一聊。
- 提交 Issue 前，请先搜索是否已有相同问题。
- 较大的改动建议先开 Discussion 或 Issue 对齐方向，再开始写代码。

## 报告问题

- 请使用仓库的 Issue 表单，填写复现步骤、运行环境、日志或截图。
- 涉及安全问题时，**不要公开提交 Issue**，请按 [安全策略](https://github.com/Atelier-Official/.github/blob/main/SECURITY.md) 私下报告。

## 提交 Pull Request

1. Fork 仓库并从默认分支创建分支，分支名建议使用 `feat/短描述`、`fix/短描述`、`docs/短描述`。
2. 提交信息尽量清晰，推荐 Conventional Commits：`feat: ...`、`fix: ...`、`docs: ...`、`chore: ...`。
3. PR 描述请写明变更内容、关联 Issue（如 `Closes #123`）以及测试情况。
4. 涉及界面或游戏内表现改动时，请附截图或录屏。
5. 提交前确认没有包含密钥、构建产物、日志文件或本地配置。

## 代码与文档风格

- Minecraft 服务端项目以 Java 21 为主，使用 Gradle 构建，目标平台为 Paper / Spigot 1.21.11+。
- 保持与现有代码风格一致，避免无关的大范围重构。
- 新增或修改行为时，请同步更新相关文档与配置说明。
- 文档使用清晰的标题和示例，方便玩家与其他开发者查阅。

## 行为规范

参与贡献即表示你同意遵守 [工坊公约](https://github.com/Atelier-Official/.github/blob/main/CODE_OF_CONDUCT.md)。请尊重每一位参与者，对事不对人。

## 许可证

除非仓库另有说明，贡献的代码与文档默认随对应仓库的许可证发布。
