# 用例记录工具

已有测试平台或项目报告时沿用原入口。只有自然语言用例且需要防漏项时，可用 [case_report.py](../scripts/case_report.py) 建一份离线 JSON 记录。工具只读写指定的本地文件，不执行用例，不打开证据链接。需要 Python 3.10 或更新版本，无第三方依赖。

## 输入

用一份 UTF-8 Markdown 表示本轮已选范围。可有一级总标题，每条用例独占一个二级标题，编号用英数字开头，可含点、下划线和短横线。保留原始编号和预期，不使用更深标题、代码围栏或其他二级标题。核对工具列出的数量和编号与原始范围，防止格式转换漏项。

```markdown
## TC-12 导出选中项
前置条件为三条可区分的记录。选择第一和第三条，导出后重新读取文件。
预期只有两条，身份和内容都与选择一致，原记录不变。
```

## 使用

从实际被测对象、环境和本轮任务取得三个标识。示例在技能目录执行，其他目录请替换脚本路径。每轮新建文件，避免覆盖上轮结果。

```text
python scripts/case_report.py init cases.md run-01.json --candidate build-37 --environment local --run run-01
python scripts/case_report.py check cases.md run-01.json --candidate build-37 --environment local --run run-01
```

两条命令之间执行真实操作并按编号更新 `results`。通过或失败均填写实际观察与可复核的证据位置，例如：

```json
{"status":"fail","actual":"第三条缺失，实际只有第一条","evidence":"run-01/export.csv，第 2 行后文件结束"}
```

保留模板字段，缺少证据时保留空字符串。环境或授权阻塞填 `blocked` 并在 `actual` 写明缺口。未执行保留 `not_run`。证据脱敏，复核时从当前候选独立取得标识。不要为了匹配旧结果而更改用例、指纹或标识。

`check` 退出码 0 表示清单齐全且各条均记录为通过，1 表示有失败、阻塞或未执行，2 表示输入无效、标识不符或记录缺失。它检查用例文件字节和字段，无法判断证据真伪、语义是否正确或是否足以发布。
