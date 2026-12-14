---
name: ip-visual-report-workflow
description: 用户明确要做 IP 视觉汇报、作品集编排、以已确认封面续做内页或复刻验收模板时使用。单独制作海报、条漫、文创及普通 PPT 不启动整套汇报。
metadata:
  version: "2.0.1"
---

# IP 视觉汇报 v2.0.1

看角色原始母版、文稿、已确认封面与真实专项作品。先判断汇报对象最需要看到什么，再安排章节、数量和画幅。让每页有一个明确展示目的。图多时按内容拆页，避免换标题重复排同一构图。单项续改只处理相关页。

- **封面**　已有批准封面直接复用原文件，并按其视觉语言继续，无需逐页询问。没有封面且需要先定调时做真实样稿。尊重用户对先看样、直接推进或只做内页的要求。
- **新作**　新项目使用[项目工单](references/production.md)中的 current 模式。按本次范围把 scope 交给 [plan_design.py](scripts/plan_design.py)，先核验专项。新项目默认从本包 sources/current 取已校验的专项 ZIP，按工单使用 --unpack-to 解到技能目录外的新工作目录，读取 extracted_entry 和相关文件。显式指定 --skills-root 时才使用该处已安装的专项。用相应技能的当前入口，缺档或版本不同只影响相关新作，不默默回退到旧版。已有成品策展可以直接使用审核过的原图。具体章节可查[设计手册](references/design-playbook.md)对应节。
- **编排**　按实际页序和原作比例设计版面，优先完整呈现角色、对白、印花和细节。保留真实素材，不让模型重新绘制已确认成品。16:9 独立汇报图按[清单说明](references/manifest.md)准备项目 profile，使用 [compose_report.py](scripts/compose_report.py) 先 plan 再 compose。其他指定载体按目标工具制作。只在明确复刻时使用 replay 和[原 15 页模板](assets/accepted-report-v1.json)。
- **验收**　实际打开每页并并排看整套，逐页核角色、原稿、专业内容、裁切、遮挡、分辨率和章节节奏。技术检查不代替验图。问题页单独修复并核对相关页。按约定交付独立成图、专项或可编辑文件，区分预览、待补项和正式成果。

[便携部署与旧工单兼容说明](references/portable.md)
