# IP 视觉汇报 Skill 使用手册

这个 Skill 从已有角色母版和项目简报出发，帮助你完成角色介绍、专项物料与一套可逐页审阅的汇报。已有海报、条漫、表情包或文创图时，也可以直接编排原图。新设计需要当前 Agent 有真实图像生成和读图能力；已有素材的页面编排需要 Python 和 Pillow。整张海报的回放只需 Python 标准库。

## 安装到当前 Codex 项目

需要 Git、Python 3.10 或更新版本。下面的命令在你的目标项目根目录运行。Windows、macOS 和 Linux 使用相同的安装步骤；如果你的 Python 命令是 `py -3` 或 `python3`，替换下文的 `python`。

```sh
git -c core.autocrlf=false clone https://github.com/loongwang15-dot/ip-visual-report-workflow.git ip-report-release
python -c "import sys; print(sys.version); sys.exit(sys.version_info < (3, 10))"
python -c "import hashlib,json; from pathlib import Path; r=Path('ip-report-release'); m=json.loads((r/'deployment-manifest.json').read_text(encoding='utf-8')); f=m['files']; bad=[e['path'] for e in f if not (r/e['path']).is_file() or (r/e['path']).stat().st_size != e['bytes'] or hashlib.sha256((r/e['path']).read_bytes()).hexdigest() != e['sha256']]; print('Skill',m['version'],'files',len(f),'mismatches',bad); raise SystemExit(bool(bad) or len(f) != m['file_count'])"
```

本版应显示 `Skill 1.1.0 files 17 mismatches []`。校验通过后复制整个目录。下面的命令会在目标已存在时停止；请先核对已有版本。

```sh
python -c "from pathlib import Path; from shutil import copytree; Path('.agents/skills').mkdir(parents=True, exist_ok=True); copytree('ip-report-release/ip-visual-report-workflow','.agents/skills/ip-visual-report-workflow')"
```

新开一个以目标项目为工作目录的 Codex 会话，输入 `$ip-visual-report-workflow`，或在技能选择器中搜索该名称。看到同名 Skill 时，核对项目级路径是否为 `.agents/skills/ip-visual-report-workflow/SKILL.md`。需要跨项目使用时，Codex 也支持用户级 `~/.agents/skills/`。其他 Agent 请按其官方文档确认目录、脚本执行与生图支持。 [Codex Skills 官方文档](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

仅运行设计计划用 Python 标准库即可。运行编排程序，请在你的 Python 环境中安装 Pillow。

```sh
python -m pip install Pillow
```

## 开始自己的项目

1. 把已确认的角色母版、项目简报和授权使用的视觉参考放到项目里。简报写清受众、用途、必须逐字保留的文案、交付范围及尺寸。已有确认封面时附上原文件。
2. 在新会话调用 `$ip-visual-report-workflow`，说明要新设计哪些物料、要复用哪几张原图。举例：「用 `inputs/character.png` 和 `inputs/brief.md` 做一张竖版海报和一页海报汇报，沿用 `inputs/cover.png`。保留角色的颜色和识别特征，逐字核对标题，交付独立海报和汇报图。」
3. 计划脚本检查输入、专项源包和前置阶段。生成或复用成品后，逐件看图核对角色、文字、构图和物料规格，再登记审阅结果。
4. 按实际范围准备页序配置和编排清单，先用 `compose_report.py plan` 检查，再用 `compose` 导出到独立目录。保留独立物料和汇报页，方便逐件返修。

[Cold Front 入门案例](../examples/cold-front/README.md)提供角色母版、工单、提示词和独立海报，兼顾从母版重新生成与复用示例成图。

## 术语和字段映射

| 文档里的说法 | 具体操作 |
| --- | --- |
| IP 母版、身份锁定 | 用已确认的角色标准图核对造型、比例、颜色和标志性部件。动作和场景可随用途调整。 |
| 工单 | 描述项目输入、设计阶段和已复核产物的 JSON，交给 `plan_design.py`。 |
| 原专项 | 对应物料的原始设计 Skill。例如海报用 `sources/Universal_Poster_Design_Skill_v1.1.0.zip`，入口见能力清单。 |
| 源码执行、原生入口 | `source` 指校验原包后读取并按完整源码及引用执行。 `native` 指宿主已安装并实际调用匹配的专业 Skill。 |
| 候选、候选协同 | `sources/` 中已有的汇报、专项协同参考源件。日常使用时调用主 Skill 即可。 |
| 原图策展 | 把已完成的独立设计图按比例放入汇报页，保留全图。 |
| 宿主、QA | 宿主指运行 Skill 的 Agent 或应用。QA 指核对实图和交付规格，包括文字、角色、尺寸与文件格式。 |
| PPE、HEX、Alpha、Mockup | 分别指个人防护装备、十六进制色值、图像透明度通道、产品效果展示图。 |

| 项目工单字段 | 写法与用途 |
| --- | --- |
| `project_root` | 相对于工单所在目录，默认 `.`。工单内的文件路径以此为基准。 |
| `inputs.character-reference`、`inputs.brief` | 一张角色母版图和一份项目文稿的路径。 |
| `scope` | 要执行的阶段 ID 列表。省略时使用静态全流程；动态表情 `animation` 需明确加入。 |
| `confirmed_cover` | 已确认封面的文件路径。编排清单另有 `kind: "confirmed-cover"`，两处可指向同一个文件。 |
| `stage_references` | 阶段 ID → 该阶段要看的参考路径列表。 |
| `reviewed_outputs` | 阶段 ID → 实际看图复核后的成品路径列表。计划中的 `review-recorded` 代表找到了登记文件，内容验收由实际审图负责。 |

### 阶段 ID 与标准报告页 ID

工单用 [阶段 ID](../ip-visual-report-workflow/assets/design-capabilities.json)。标准 15 页编排清单的 `pages` 用 [页面 ID](../ip-visual-report-workflow/assets/accepted-report-v1.json)。自定义页 ID 由自己的 `profile.json` 定义；自定义页 ID 无需和阶段 ID 相同。

| 内容 | 工单阶段 ID | 标准编排页 ID |
| --- | --- | --- |
| 封面、角色页及基础资产 | `cover`、`character`、`turnaround`、`palette`、`actions`、`companion`、`graphics` | 各自同名 |
| 职业应用 | `workwear` | `occupation` |
| 海报 | `poster` | `poster-1`、`poster-2` |
| 条漫 | `comic` | `comic-1`、`comic-2` |
| 静态表情 | `expressions` | `expressions`（素材 `kind` 为 `expression`） |
| 文创与封底 | `merchandise`、`closing` | 各自同名 |
| 项目核对、编排、复核与动态表情 | `identity`、`curation`、`review`、`animation` | 依任务使用。标准页序无同名页。 |

### 编排清单

`report.json` 中的 `template` 对应页序配置的 `id`。 `assets` 登记素材 ID、相对于 `--asset-root` 的路径、类型与 SHA-256。 `pages` 用页 ID 绑定素材。完整页用 `source`；把独立作品放进报告时，用 `background` 绑定已设计的页面底图，用 `placements` 按顺序绑定原图。 `omissions` 记录已确认省略的页及原因。

## 目录和排查

| 位置 | 用途 |
| --- | --- |
| [Skill 入口](../ip-visual-report-workflow/SKILL.md) | 任务入口和交付要求 |
| [项目工单](../ip-visual-report-workflow/references/production.md) · [执行与恢复](../ip-visual-report-workflow/references/workflow.md) | 任务参数、阶段与原包调用方法 |
| [设计手册](../ip-visual-report-workflow/references/design-playbook.md) · [编排清单协议](../ip-visual-report-workflow/references/manifest.md) | 专项设计与汇报编排规则 |
| [阶段与原包版本](../ip-visual-report-workflow/assets/design-capabilities.json) · [标准页序](../ip-visual-report-workflow/assets/accepted-report-v1.json) | 程序读取的 ID、版本和页序 |

- **校验错或提示 `source-hash-mismatch`**。确认完整复制了 `sources/`，并用 `git -c core.autocrlf=false clone` 重新检出到另一个目录比较字节。
- **命令报 `No module named 'PIL'`**。用执行编排的同一个 Python 安装 Pillow。
- **看不到 Skill**。确认项目目录与 `SKILL.md` 路径，另开新会话并核对技能来源。
- **`Unknown stage IDs` 或编排提示未知页**。先区分正在修改工单还是编排清单，再查上面的映射。文件名、目录名及大小写应与仓库一致。
- **已安装但生不了图**。检查当前宿主是否有真实的图像生成和读图工具。可以先回放随附的素材。计划成功、编排成功和新图通过专项验收分别记录。
