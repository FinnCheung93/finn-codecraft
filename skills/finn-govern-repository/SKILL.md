---
name: finn-govern-repository
description: Establish or maintain repeatable engineering workflows in a new or existing coding repository. Use for setup and checks, worktree handoffs, evidence retention, release processes, and repository cleanup.
---

# 代码仓库治理

确认目标仓库、任务范围和本次要交付的治理结果。先读项目入口，再核对实际仓库状态、开发脚本、CI 和已有工程约定。以仓库事实为准，复用现有入口和工具。

## 代码项目开工基建

确认代码基线、接手者和已知约束。在授权范围内建立依赖准备、启动和检查入口，记录触发条件。用干净环境或独立检出走通一条代表性接手路径。缺少可执行项目或外部环境时，记录待验证条件。

## 进行中的项目治理

走查当前流程，定位重复失效的环节。把改进落到有明确触发条件和责任人的命令、检查或仓库约定，并实跑一条受影响的代表路径。新增门禁时，用已知失败和正常样本验证判定边界。

处理交接、证据留存、发布与 CI、清理或重复漏检时，按任务查阅[治理方法](references/governance-methods.md)。保留未交接的工作，执行清理前确认授权和恢复来源，生产切换、实际回退和对外发布按授权执行。

## 与其他能力协作

- `agentic-foundation` 负责项目入口、状态、历史和决策记录的结构。已有地基时，将工程入口链接到项目地图，当前阻塞与历史证据按地基约定记录。项目需要通用地基时，可调用可用的 `agentic-foundation`。仓库治理也可以沿用项目现有文档结构独立执行。
- 未知故障的根因调查和修复交给[缺陷修复](../finn-fix-bugs/SKILL.md)。重复出现的故障可带着复现条件回到治理，判断如何增加约束或检查。
- 某一候选的行为验收交给[改动验证](../finn-verify-changes/SKILL.md)。治理维护验收入口、输入来源和证据留存方式。
- 某一份改动的判断与裁决交给[代码评审](../finn-review-changes/SKILL.md)。治理提供适用的工程约定和门禁。

## 完成标准

交付查实的仓库状态、已建立或调整的入口、可复核的检查结果、待验证项和接手方式。仅盘点时交付发现、证据和处理建议。实施后按任务复验代表性接手、恢复、发布查询或检查路径，并记录实际覆盖范围。
