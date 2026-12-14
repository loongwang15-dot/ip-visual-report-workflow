# 新项目

给新项目指定独立 template ID，在清单旁放同 ID 的 profile.json，或使用 --profile。只列本次所需的 pages，编排器只检查这些页。size 为实际 16:9 画布的像素。完整成图使用对应 kind 和 source，原封面按下方约定处理。
需要摆放多件专项时，在 profile 的 specialists 中填写[当前版本](../assets/current-sources.json)的 name、version，并填写与本次实际制作一致的 mode 和 ratio 数组。清单 producer 与之对应。历史模板的数量、2:3 和 3:2 比例不继承。
最小项目页序示例
```json
{"id":"my-project","size":[1920,1080],"pages":[{"id":"opening","kind":"base","filename":"01.png"}]}
```
使用 template 为 my-project 的清单，以 pages.opening.source 绑定已完成的真实页面。原版回放才用 accepted-report-v1。

## 编排命令与原版回放示例

运行环境为 Python 3.10+ 和 Pillow。在用户工作目录记录实际文件位置，计算 SHA-256；部署时可将技能子目录原样放进项目的 .agents/skills/ 供宿主发现。

```sh
python scripts/compose_report.py plan /path/to/report.json --asset-root /path/to/project
python scripts/compose_report.py compose /path/to/report.json --asset-root /path/to/project --output-dir /path/to/current-report
```

单页回退可附 `--page merchandise`，只输出需要重做的页。其他项目可用 `--profile <项目页序配置>` 提供自己的 ID、16:9 输出尺寸、页面顺序、文件名及已设计好的图位。复制标准配置后只保留实际要执行的页及适用的图位，清单的 template 与配置 id 对应。项目明确要策展既有原作时，可在自定义页定义写 `"reuse_originals": true` 并给源件标记 `origin: approved-original` 和 `review: approved`。验收案例的默认配置继续要求本轮新专项和白底方形表情。

路径相对于素材根目录，普通素材为 PNG。确认封面可为静态 PNG、WebP 或 JPEG，程序检测实际编码，保存原字节并使用对应后缀。默认素材根目录为清单所在目录。请用独立导出目录保存当前版本。如果保留目录中的旧文件，受阻或省略的页会在回执注明已有文件仍留存。同一版可重新输出，不需要修改原图库。

最小片段（省略的标准章节在实际运行中会逐页列为缺项）：

```json
{
  "template": "accepted-report-v1",
  "assets": {
    "approved": {
      "kind": "confirmed-cover",
      "path": "masters/cover.png",
      "sha256": "<actual hexadecimal SHA-256>",
      "review": "approved"
    }
  },
  "pages": {
    "cover": {"source": "approved"}
  },
  "omissions": {}
}
```

用配置文件里的页 ID 和 kind 完成其他页。全页交付使用 `{"source": "asset-id"}`。除原封面可用已批准的近似 16:9 原生尺寸外，完整页应事先准备成 1664×936。既有确认封面原字节复制。策展页使用 `{"background":"backdrop-id", "placements":["asset-id"]}`，绑定数量与模板页面所列位置数一致，背景为 16:9 成图。可用 `boxes` 提供同数量的 `[x,y,w,h]` 区域，素材按比例在盒内居中，不拉伸，不裁切内容。区域不得越界、重叠。

- 海报、条漫、文创 kind 分别为 poster、comic、merchandise。origin 为 new-specialist，producer 提供 name、version、mode、execution。前三个字段须符合配置。execution 用 native 或 source。review 用 pass 或 approved；文创另外接受 concept-review。海报和条漫使用原比例 2:3，当前文创效果图使用 3:2。
- 海报和条漫须有 text_qa 为 pass 的实际检查。条漫还在 dialogue 里记录实际逐字验收的非空对白。脚本验证资料齐全，原生对白、风格和 PPE 的正确性依赖专项验收。
- 表情用 expression、supplied-original。文件应为 1:1 不透明白底原图。程序核对尺寸、不透明度与四角底色。页面区域保持正方形。
- 从原稿或背景重复使用的情形由清单明确。将旧稿参考和测试证据分别记为 reference-only 和 validation-only。它们不能成为正式页或正式策展素材。相同图片不能重复占用两个策展位置。
- 用户已明确缩减的页写入 omissions，键为页 ID，值为具体原因。仅缺输入的页会报 blocked，其他 ready 页继续。退出码 0 表示当前适用页检查完毕，2 表示存在局部缺项，1 表示清单或执行环境错误。终端 JSON 返回实际顺序、受影响页、原图 SHA-256、放置区域及成图 SHA-256。
