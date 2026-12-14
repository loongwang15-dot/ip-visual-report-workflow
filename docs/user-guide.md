# IP 视觉汇报 2.0.1 使用手册

用已确认的角色母版和项目简报制作独立物料与汇报，或直接编排已有原图。下列安装和规划命令从目标项目根目录执行。仅安装汇报入口即可。

## 安装到当前 Codex 项目

1. 从[发布页](https://github.com/loongwang15-dot/ip-visual-report-workflow/releases/tag/v2.0.1)下载 `ip-visual-report-workflow-2.0.1-portable.zip`，解压到项目下的 `ip-report-release` 目录。确保该目录直接包含 `install.py`、`deployment-manifest.json`、`部署说明.md` 和技能目录。需要案例文件时用下面的 Git 方式替代下载。
2. 若用 Git 获取固定版本，执行下面的命令。两种来源选其一。

```sh
git -c core.autocrlf=false clone --depth 1 --branch v2.0.1 https://github.com/loongwang15-dot/ip-visual-report-workflow.git ip-report-release
```

3. 用 Python 3.10+ 校验并复制。在 Windows 可将 python 换成 py -3 或 python3.12，在 macOS 或 Linux 上按环境改用 python3。

```sh
python ip-report-release/install.py
python ip-report-release/install.py --project .
```

第一条仅校验 25 个文件，预期 `OK ip-visual-report-workflow 2.0.1 files 25 mismatches []`。第二条将完整目录装到 `.agents/skills/ip-visual-report-workflow/`。用户级安装可单独运行 `python ip-report-release/install.py --user`，目标为用户主目录的 `.agents/skills/`。避免在不同搜索目录同时安装同名技能。安装器不会覆盖现有目标。

4. 新开以目标项目为工作目录的 Codex 会话，输入 `$ip-visual-report-workflow` 并核对来源路径。项目之外的宿主请先确认它能发现技能、读取源件及运行所需工具。

## 升级与回退

先运行旧版的校验或保留旧目录指纹。把原有的整个同名技能文件夹备份到所有技能搜索目录之外，核对文件后移出原安装路径。再用上述命令装到原层级，核对 `VERSION`、入口及真实项目计划。回退时先保留新版与新版工单，移出新版，原位恢复已核实的备份，重开会话。不要把两个版本的文件混合。旧发布代码也可从 [v1.1.0 快照](https://github.com/loongwang15-dot/ip-visual-report-workflow/tree/v1.1.0) 获取，使用该版本的手册及 17 文件校验清单。

## 运行环境

安装、哈希核对、准备工单和专项解包只用 Python 标准库。编排程序需要 Pillow。动态表情的本地处理还需要 NumPy 等，按解出的 requirements.txt 安装。建议在独立虚拟环境中执行。

```sh
python -m pip install "Pillow>=10,<13"
```

仅在已解包动态表情且需要运行其工具时执行 `python -m pip install -r work/sources-01/dynamic-sticker-studio/requirements.txt`。部分媒体输入还需 FFmpeg。真实生图、审图和动态角色生成取决于宿主工具，不随 ZIP 提供。

## 从新工单到独立专项

将下例保存为 `project.json`。把角色母版与简报放在对应路径，已有封面时另填 `confirmed_cover`。用实际任务范围修改 `scope`。

```json
{
  "edition": "current",
  "inputs": {
    "character-reference": "inputs/character.png",
    "brief": "inputs/brief.md"
  },
  "scope": ["poster", "comic", "merchandise", "animation", "review"]
}
```

```sh
python .agents/skills/ip-visual-report-workflow/scripts/plan_design.py project.json
python .agents/skills/ip-visual-report-workflow/scripts/plan_design.py project.json --unpack-to work/sources-01
```

第二条把本次需要的便携专项解包到一个全新的工作目录。不要解包到技能搜索目录。按返回的 `extracted_entry` 读取源件与其引用。每次重跑请指定新目录。要用已核验的独立安装，可改用 `--skills-root` 指向它们共同的父目录，不与 `--unpack-to` 并用。外部包指纹不符时不会静默换版本。`source-verified` 说明文件可核验，是否可以开始制作还要看前置阶段和实际素材。

## 历史项目与新项目

- 新项目默认 `current`。按委托填写 `scope`，省略后只准备 `identity` 和 `cover`。已确认封面直接复用，按本次作品准备自定义 `profile.json`。新建页序的 `id` 必须与汇报清单的 `template` 一致。`specialists` 指向实际采用的版本。详见[当前专项清单](../ip-visual-report-workflow/assets/current-sources.json)。
- 旧工单需显式设 `"edition": "replay"` 才沿用 1.1.0 的来源与默认 16 个静态阶段。回放使用 7 个归档源件的 8 条记录。标准 15 页编排另用 `"template": "accepted-report-v1"`。阶段与页面分别计数。不要给旧作品换上新版本号。回放需要原始项目素材，发布包不包含客户原稿。
- 完整编排示例命令如下。项目的 `profile.json` 默认紧邻 `report.json`，也可用 `--profile` 指定。只重做一页时使用 `--page` 加实际页 ID。

```sh
python .agents/skills/ip-visual-report-workflow/scripts/compose_report.py plan report.json
python .agents/skills/ip-visual-report-workflow/scripts/compose_report.py compose report.json --output-dir report-output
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
| 专项来源 | 新作按 `assets/current-sources.json` 和 `sources/current/` 取海报、条漫、文创及动态表情。旧版回放及其他原始来源见 `assets/design-capabilities.json`。 |
| 源码执行、原生入口 | `source` 指校验原包后读取并按完整源码及引用执行。 `native` 指宿主已安装并实际调用匹配的专业 Skill。 |
| 候选、候选协同 | `sources/` 中已有的汇报、专项协同参考源件。日常使用时调用主 Skill 即可。 |
| 原图策展 | 把已完成的独立设计图按比例放入汇报页，保留全图。 |
| 宿主、QA | 宿主指运行 Skill 的 Agent 或应用。QA 指核对实图和交付规格，包括文字、角色、尺寸与文件格式。 |
| PPE、HEX、Alpha、Mockup | 分别指个人防护装备、十六进制色值、图像透明度通道、产品效果展示图。 |

| 项目工单字段 | 写法与用途 |
| --- | --- |
| `project_root` | 相对于工单所在目录，默认 `.`。工单内的文件路径以此为基准。 |
| `inputs.character-reference`、`inputs.brief` | 一张角色母版图和一份项目文稿的路径。 |
| `scope` | 要执行的阶段 ID 列表。新作省略时只准备身份和封面。回放省略时使用静态全流程。动态表情需明确加入。 |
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
| [项目工单](../ip-visual-report-workflow/references/production.md) · [历史回放](../ip-visual-report-workflow/references/workflow.md) | 任务参数、阶段与原包调用方法 |
| [设计手册](../ip-visual-report-workflow/references/design-playbook.md) · [编排清单协议](../ip-visual-report-workflow/references/manifest.md) | 专项设计与汇报编排规则 |
| [阶段与原包版本](../ip-visual-report-workflow/assets/design-capabilities.json) · [标准页序](../ip-visual-report-workflow/assets/accepted-report-v1.json) | 程序读取的 ID、版本和页序 |

- **校验错或提示 `source-hash-mismatch`**。确认完整复制了 `sources/`，并用 `git -c core.autocrlf=false clone` 重新检出到另一个目录比较字节。
- **命令报 `No module named 'PIL'`**。用执行编排的同一个 Python 安装 Pillow。
- **看不到 Skill**。确认项目目录与 `SKILL.md` 路径，另开新会话并核对技能来源。
- **`Unknown stage IDs` 或编排提示未知页**。先区分正在修改工单还是编排清单，再查上面的映射。文件名、目录名及大小写应与仓库一致。
- **已安装但生不了图**。检查当前宿主是否有真实的图像生成和读图工具。可以先回放随附的素材。计划成功、编排成功和新图通过专项验收分别记录。
