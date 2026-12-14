# 工单、源码与回放

新任务把真实项目路径写入一份 JSON。支持按本次授权制作全流程、单项、原图策展或回放。全文档见 [设计手册](design-playbook.md)，版本和源码指纹见 [能力清单](../assets/design-capabilities.json)。

```json
{
  "project_root": ".",
  "edition": "current",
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

在技能目录运行 python scripts/plan_design.py <项目工单.json>。新作默认读取随包 sources/current。执行 python scripts/plan_design.py project.json --unpack-to <新的工作目录>，按 sources 里返回的 extracted_entry 打开所需源件。解包位置应在技能扫描目录外。已有单独安装时可改用 --skills-root <独立技能父目录> 显式指定外部来源，不匹配时只报告该项，不暗中切换。

- 新项目默认 current。按委托填写 scope。省略时只准备角色和封面，不自动展开全部章节。已确认封面填 confirmed_cover。reviewed_outputs 只登记已实际验过的文件列表。
- 海报、条漫、文创、动态表情按[独立版本](../assets/current-sources.json)校验便携包或显式指定的外部目录。其余专项按内置来源核对。对应作品已验收时可复用原件。版本缺失或指纹漂移时不冒称已运行，不擅自换旧版。对变更重新核验、确认兼容后再更新版本和整个目录指纹。
- 历史回放使用 edition 为 replay，按[原版记录](workflow.md)校验随包来源，配 accepted-report-v1。需原项目工单及实际资产，包内不含整套成品。
- 计划程序只核查文件和登记状态。新增作品用对应专项，按章节验图后再写入清单。
