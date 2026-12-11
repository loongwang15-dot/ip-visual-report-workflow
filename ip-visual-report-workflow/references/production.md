# 工单、源码与回放

新任务把真实项目路径写入一份 JSON。支持按本次授权制作全流程、单项、原图策展或回放。全文档见 [设计手册](design-playbook.md)，版本和源码指纹见 [能力清单](../assets/design-capabilities.json)。

```json
{
  "project_root": ".",
  "inputs": {
    "character-reference": "inputs/character.png",
    "brief": "inputs/brief.docx"
  },
  "scope": ["poster", "closing"],
  "confirmed_cover": "inputs/confirmed-cover.png",
  "stage_references": {"poster": ["inputs/character.png"]},
  "reviewed_outputs": {}
}
```

在包根目录运行：

```shell
python ip-visual-report-workflow/scripts/plan_design.py project.json
```

- `scope` 省略时包含静态全流程，动态表情需要明确加入。策展已有成品时按实际受托范围选择，阶段使用的成品与确认参考写入 `stage_references`。专用章节只接收关联的身份、基础资产、事实与文案。
- `reviewed_outputs` 由实际视觉复核后登记，键为阶段 ID，值是对应完成文件列表。已确认封面直接写入 `confirmed_cover`。计划程序只读文件、对照版本、给出适用工单和缺项。图像生产与视觉复核在相应的设计阶段完成。
- 源包固定在 `sources/`，已指明原包入口。执行源码路径时解压通过哈希检查的真实原包到项目临时区，读取适用的完整源码、相关引用和工具条款，记录实际调用路径。已有授权原稿可复用，未找到原专项只影响关联新作阶段。
- 熟悉实际验收案例用 `case-study/project-design.json`。应用固定 15 页编排时，从包根目录以 `python ip-visual-report-workflow/scripts/compose_report.py compose case-study/report.json --asset-root case-study --output-dir <空的输出路径>` 运行。案例清单以项目相对路径为主，原成图在 `case-study/outputs/`。
- 其他项目按实际资产与确认范围产生页列表，保持同一视觉语言与真原图。固定 15 页配置承载特定验收实例。

## 调度与耗时记录

在等待确认封面的同时，可查验原专项、整理素材和锁定已授权的文案与事实。已有确认封面直接复用。基础设计分工按真实依赖安排，例如三视图支撑职业装备，辅助图形和原型概念可以并行准备。已确认素材按阶段复用，避免为每张汇报重新画角色、商品或条漫。

系列各原件和策展背景依然按单图发起。宿主能独立调度、当前输入互不依赖并允许并行时，才并行发起；复用上一张回传图作参考的任务先等其结果。多张原图直接保真放置，确认只改某页时仅重跑受影响的画面或落位。每次记实际请求、回传、重试原因、首次通过数与最后一次通过，调用等待和本机编排分别统计。已登记原始输出路径即可从当前阶段恢复。
