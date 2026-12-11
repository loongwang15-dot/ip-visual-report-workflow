# IP 视觉汇报全流程 Skill

**展示版本：v1.1.0**

从已确认的 IP 形象、项目文案和用途出发，组织角色基础资产、专业专项制作与最终视觉提案。这里是该 Skill 的独立展示仓库；开发、调试和版本迭代仍以 [IP Design OS 源仓库](https://github.com/loongwang15-dot/ip-design-os) 为准。

**[进入完整作品展示页](docs/showcase/README.md)** · [查看 Skill 主文件](ip-visual-report-workflow/SKILL.md) · [版本说明](CHANGELOG.md) · [部署验证](VALIDATION.md) · [文件校验清单](deployment-manifest.json)

## 案例预览

| 火花与补丁｜双 IP 潮玩提案 | 宁安安｜工伤预防 IP 提案 |
| :---: | :---: |
| [![火花与补丁](docs/showcase/fire-and-patch/cover.webp)](docs/showcase/fire-and-patch/README.md) | [![宁安安](docs/showcase/ning-anan/cover.webp)](docs/showcase/ning-anan/README.md) |
| 双角色关系、系列海报、静态表情与文创 | 三视图、辅助图形、主题海报、条漫与文创 |

## 独立专项成品

本仓库同时保留海报、条漫、文创、静态表情和动态表情的原始展示页面与图像文件。

- [海报与条漫、文创、静态表情作品](docs/showcase/README.md#三独立专项作品)
- [赣州中秋系列海报](docs/showcase/ganzhou-midautumn/README.md)
- [青铜峡 16 张动态表情](docs/showcase/qingtongxia-stickers/README.md)

## 仓库内容

| 路径 | 用途 |
| --- | --- |
| `ip-visual-report-workflow/` | v1.1.0 Skill 正式部署目录，包含 SKILL.md、assets、references、scripts、sources |
| `docs/showcase/` | 工作流实际案例、提案页面、独立专项作品及原始图片/GIF |
| `CHANGELOG.md` | 版本变更记录 |
| `VALIDATION.md` | 已完成的部署和回归验证记录 |
| `deployment-manifest.json` | 17 个部署文件的 SHA-256 与 Git Blob 校验信息 |

## 版本与职责

- **展示仓库：** 本仓库，仅用于展示 Skill、案例页面与可获取的部署文件。
- **开发仓库：** [loongwang15-dot/ip-design-os](https://github.com/loongwang15-dot/ip-design-os)，作为唯一开发源，负责后续修改、调试、版本管理与历史归档。
- 本仓库内容为从开发仓库复制的展示副本，不替代开发源，也不反向修改开发源。

## 安装

从 [Skill 主文件](ip-visual-report-workflow/SKILL.md) 开始，安装时应完整复制 `ip-visual-report-workflow/` 目录，并保留其中的原始 `sources/`、`references/`、`assets/` 和 `scripts/`。部署后按照 [deployment-manifest.json](deployment-manifest.json) 核验文件。
