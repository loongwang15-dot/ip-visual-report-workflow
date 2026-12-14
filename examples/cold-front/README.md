# Cold Front · 英文海报主视觉入门案例

![左侧 COLD FRONT 大字和右侧白猫半身](outputs/cold-front-key-visual.png)

这个案例从[白猫母版](inputs/character-reference.png)和[项目简报](inputs/brief.md)出发，完成一张英文横版主视觉。交付范围是一张海报。每次调用都请图像模型直接生成整张成图，包括文字、角色、背景和遮挡。

## 运行设计计划

在完成[项目级安装](../../docs/user-guide.md#安装到当前-codex-项目)的项目根目录执行。命令使用已安装的 Skill 和仓库里的相对路径，只需 Python 标准库。

```sh
python .agents/skills/ip-visual-report-workflow/scripts/plan_design.py ip-report-release/examples/cold-front/project-design.json
```

预期 `identity` 为 `review-recorded`，表示角色母版和简报已登记；`cover` 为 `ready-for-design`。用于汇报的横版单张主视觉走 `cover` 阶段，无需采用标准 15 页模板的竖版海报槽位。计划会同时核对随包的源文件，`source-verified` 表示文件和入口通过校验。

## 复用示例成图

可直接打开 [PNG 原图](outputs/cold-front-key-visual.png)。下面的命令校验成图并原样复制到当前项目的 `cold-front-output/`。目标目录存在时命令会停止。

```sh
python -c "import hashlib; from pathlib import Path; from shutil import copytree; r=Path('ip-report-release/examples/cold-front'); a=r/'outputs/cold-front-key-visual.png'; b=Path('cold-front-output'); assert hashlib.sha256(a.read_bytes()).hexdigest() == (r/'SHA256SUMS').read_text(encoding='utf-8').split()[0]; copytree(a.parent,b); print(b/a.name)"
```

若输出目录已存在，可换一个新的目录名再次导出。

## 从母版重新生成

1. 在 ChatGPT Images 上传 `inputs/character-reference.png`，使用[完整生成提示词](prompt.md)。也可以将同一母版、简报和提示词附给能生成并读取实图的 Agent。
2. 以高思考强度生成一张完整海报。画面应保留白猫半眯的冰蓝眼、桃色鼻与蓝针织，白猫以胸口以上的半身出现在右侧，站在英文字前。
3. 逐字核对 `COLD`、`FRONT`、`Warm at heart.`，并检查标题遮挡、角色一致性和输出格式。需要微调时只指出具体问题，再生成并复核新成图。

## 实测

2.0.1 在 Windows、Python 3.12 上用同一工单复核，身份和封面返回上述状态。ZIP 不含本案例，复现时请按手册使用 Git 获取完整仓库。

1.1.0 历史验证记录如下。公开仓库已匿名克隆到带中文和空格的 Windows 目录。Python 3.13 校验全部 17 个部署文件，Codex 项目级技能列表找到并启用了该入口。用示例工单核对输入、源文件与阶段状态。

示例成图在 ChatGPT Images 网页使用高思考强度整张生成。验收了标题和副题拼写、白猫半身位置、字与角色的前后层次、原图可读性。PNG 为 1672 × 941，接近 16:9。生成具有随机性，新生成的海报按上述条件逐张检查。 [OpenAI Images 2.6 发布说明](https://openai.com/index/introducing-images-2-6/)
