# 用例记录工具

沿用已有测试平台或项目报告。需要为文字用例防漏项时，可用 [case_report.py](../scripts/case_report.py) 建离线 JSON 记录，也可核对本地证据文件。工具不执行用例，不打开链接。需要 Python 3.10 或更新版本，无第三方依赖。

## 输入

用一份 UTF-8 Markdown 表示本轮已选范围。可有一级总标题，每条用例独占一个二级标题，编号用英数字开头，可含点、下划线和短横线。保留原始编号和预期，不使用更深标题、代码围栏或其他二级标题。核对工具列出的数量和编号与原始范围，防止格式转换漏项。

```markdown
## TC-12 导出选中项
前置条件为三条可区分的记录。选择第一和第三条，导出后重新读取文件。
预期只有两条，身份和内容都与选择一致，原记录不变。
```

## 记录和检查

从实际被测对象、环境和本轮任务取得三个标识。模拟或回放要在 `--environment` 标明替代范围，交接时保留摘要中的这三个标识。示例在技能目录执行，其他目录请替换脚本路径。每轮新建文件，避免覆盖上轮结果。

```text
python scripts/case_report.py init cases.md run-01.json --candidate build-37 --environment local --run run-01
python scripts/case_report.py check cases.md run-01.json --candidate build-37 --environment local --run run-01
```

两条命令之间执行真实操作并按编号更新 `results`。通过或失败均填写实际观察与可复核的证据位置。下面是纯文字记录，工具只查清单与字段，证据内容另行复核。

```json
{"status":"fail","actual":"第三条缺失，实际只有第一条","evidence":"run-01/export.csv，第 2 行后文件结束"}
```

已验证的结果用 `pass` 或 `fail`。环境或授权阻塞填 `blocked` 并在 `actual` 写明缺口。未执行保留 `not_run`。没有证据时留空，不以缺失的材料判通过。复核时从当前候选独立取得标识。

## 可选的本地文件核验

在可信、已停止写入的本地目录中保存脱敏原件。需要核验文件时，采集当下为每条已通过或失败的用例选择一份原件。运行下例的第一条命令，把输出的 `evidence` 和 `sha256` 两个字段填入对应结果，具体观察写在 `actual`。第二条命令在复核时执行。

```text
python scripts/case_report.py fingerprint exports/result.csv --evidence-root run-01
python scripts/case_report.py check cases.md run-01.json --candidate build-37 --environment local --run run-01 --evidence-root run-01
```

- 从可信来源独立指定证据目录。文件使用目录内以 `/` 分隔的相对路径，不能包含跳转、链接或重解析点。工具只读原件，不能用复核时的新摘要覆盖旧值。
- 记录中有 `sha256` 时必须提供目录。指定目录后，所有 `pass`、`fail` 和其他带摘要的条目都要有可读原件和匹配的摘要。外部链接或人工记录可单独使用文字清单。
- 核验只覆盖直接指定的文件。若指向报告，报告引用的截图、下载包等仍需单独复核。摘要一致无法证明证据来源、业务语义或发布资格。

`check` 返回 0 表示本次检查通过且各项均记为通过，1 表示有失败、阻塞或未执行，2 表示输入、用例、标识或证据核验有误。文件有误时保留已记录的产品故障，分别说明证据缺口。
