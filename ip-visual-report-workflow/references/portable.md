## IP 视觉汇报 2.0.1 便携版

本版是本地 2.0.0 的独立部署变体。它沿用仓库 1.1.0 的安装目录和清单字段，不能用 1.1.0 的旧指纹校验。只注册 ip-visual-report-workflow，不需要另装同批其他五包。动态表情作为内部依赖，不产生额外全局入口。

### 新项目

在技能目录运行以下命令，项目文件用绝对路径或相对当前目录的路径。第二条把需要的专项解到一个全新的工作目录，放在技能扫描目录外。不要让不同工单覆盖同一目录。

~~~sh
python scripts/plan_design.py /project/project.json
python scripts/plan_design.py /project/project.json --unpack-to /project/work/sources-01
~~~

~~~json
{
  "edition": "current",
  "inputs": {"character-reference": "inputs/character.png", "brief": "inputs/brief.md"},
  "confirmed_cover": "inputs/approved.png",
  "scope": ["poster", "comic", "merchandise", "animation", "review"]
}
~~~

只填实际有的文件，没确认封面就去掉 confirmed_cover。按委托填 scope，省略后只准备身份和封面。海报、条漫、文创及动态表情默认从 sources/current 的 4 份 ZIP 读取，取当前工单的 extracted_entry 及相关脚本、参考。静态表情、职业等使用 sources 中原有来源，按校验通过的 path 和 entry 读取。读取并执行源码时记 source，仅实际使用了对应宿主入口时记 native。若已部署其他专项，可显式改用 --skills-root 指向含专项子目录的父目录，仅接受匹配的目录指纹，不与 --unpack-to 合用。

资料不齐或来源变化，检查各阶段的 missing_inputs、missing_sources 和 waiting_for。source-verified 仅说明专项来源校验通过。reviewed_outputs 只填真实验过的文件。多角色材料可在首张母版外，用 stage_references 逐阶段补充其他母版。未实际生成或核验不能登记成品。

### 旧工单兼容

原 1.1.0 工单若要延续旧专项和原先省略 scope 时的 16 个静态阶段，须显式加 "edition": "replay"。回放使用内置原始 7 份文件、8 条来源记录。不要把旧版生产者信息改成新版本来绕过核验。标准 15 页仅为回放模板，旧模板 ID 为 accepted-report-v1。原客户工单与完整项目成品未随包附带。

工单中的 workwear 对应标准页面 occupation。poster、comic 各自对应同前缀的 -1、-2 两页。expressions 的素材类型是 expression。identity、curation、review、animation 不是标准页 ID。自定义新项目使用清单旁的 profile.json 或 --profile 提供独立的 id、size、pages、specialists，按当前专项名称和版本填写。先用 compose_report.py plan 核对，再用 compose 导出，局部重做用 --page。详见随包 references/manifest.md。

编排安装 Pillow 可用 python -m pip install "Pillow>=10,<13"。若还需动态表情工具，使用解出的 dynamic-sticker-studio/requirements.txt 安装依赖。真实角色动画能力和外部图像工具由目标环境提供。此包不锁定生成模型。便携版修复内置动态表情示例的中文文件名，按原内容哈希核对，内层 SHA256SUMS.txt 排除其自身。
