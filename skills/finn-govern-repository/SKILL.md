---
name: finn-govern-repository
description: Set up or restore a development environment, discover and compare tools, or build and maintain automated tests, test data and CI checks. Also use for knowledge maintenance, specification drift, retrospectives, handoffs, releases and cleanup.
---

# 代码仓库治理

围绕后续任务需要持续复用的能力，核对项目现状和已有约定。只要求盘点、调查或复盘时，交付发现、依据、适用边界和建议。

## 建立工程地基

开工或反复需要人工介入时，选一项真实任务，查明从构建到验证、恢复有哪些环节能独立完成。按风险、重复频率和维护成本[补齐工程能力](references/governance-methods.md#补齐工程能力)。小项目可沿用已有命令。使用 `agentic-foundation` 时将工程入口接入项目地图，沿用其状态、历史和决策记录。

把[项目知识库](references/governance-methods.md#项目知识库)纳入地基。从现有入口连接稳定规则、架构职责、实现和验收。约定开工时查阅相关知识，行为或入口变更时主动更新受影响内容。

换机、找工具、比较替代方案或补齐执行环境时，查[按需工具箱](../../tools/README.md)。把历史故障固化为回归检查或治理不稳定测试时，查[自动化测试工程](references/test-automation.md)。只跑一轮用[改动验证](../finn-verify-changes/SKILL.md)。

## 维护已有项目

- 挖掘可复用做法、复盘协作或追踪规格变化时，按[项目知识库](references/governance-methods.md#项目知识库)核对来源和适用条件。按授权修正已查实的缺口。
- 重复漏检时，找出最早能可靠识别问题的位置。为长期检查明确触发条件和维护责任，用失败与正常样本检验判定边界。
- 交接、证据保留、发布、清理或指令审计时，按需查[治理方法](references/governance-methods.md)。保护未交接进度，清理前确认授权和恢复来源。生产切换、实际回退和对外发布按授权执行。

实施后用代表任务复查受影响的入口。需要证明能从零接手时，再用干净环境或独立副本验证。交付改动、实际结果、待验证项和接手方式。
