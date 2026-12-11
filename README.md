# IP 视觉汇报全流程 v1.1.0

本目录备份当前 Codex 部署的 [ip-visual-report-workflow](ip-visual-report-workflow/)。从母版、封面定调、基础资产和真实原专项到原图策展、封底、验收与局部回退均从一个 Skill 入口进入。

- [部署文件 SHA-256](deployment-manifest.json)按相对路径登记 17 个本机文件，包含 7 个原始源件。
- [变更](CHANGELOG.md)与[验证](VALIDATION.md)记录版本能力及已完成的测试。
- 验收案例的设计输入、项目文稿、原图和成图保存在本地完整案例包。

## 恢复

完整复制本文同目录的 `ip-visual-report-workflow/` 到目标 Codex 的 Skills 目录。按 `deployment-manifest.json` 核对每个文件，保留 `sources/` 内容及文件名，然后在新会话检查 Skill 是否可发现。原始候选和专项源件在运行时按实际范围核验，不需要分别注册为日常入口。执行环境与用法见 [工单与恢复](ip-visual-report-workflow/references/production.md)。
