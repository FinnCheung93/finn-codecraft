---
name: finn-define-acceptance
description: Draft, refine, or review acceptance criteria for software. Determine required outcomes, flag unsupported constraints and find cases the criteria misclassify. Use finn-verify-changes for running checks on an implementation.
---

# 验收标准设计与审查

从目标、有效约定和已确认的变更独立还原要求。即使逐条满足仍可能错过目标时，指出具体场景。缺少正式规格时沿用调用者明确的要求，将冲突或缺失且影响判断的部分单列。

## 写出可判定的行为

说明对象、触发条件和可观察的结果，包括禁止发生的副作用。保留有依据的例外、时限、数量和测量条件。能独立失败的结果分别判定。

区分明确要求、必然推论和可选做法。若相反结果仍符合全部已知约束，保留选择空间。现有实现、示例或测试可帮助发现疑点，不能自行补成硬性要求。

## 审查条款

从需求查遗漏，从条款反查依据。用反例检查关键判断：

- **漏放**。只满足部分要求能否通过？例如导出数量正确但丢失了要求保留的时间信息。
- **误拒**。其他符合约定的实现会否因额外限制被拒绝？
- **无法判定**。同一观察结果能否得到一致判断？缺哪个条件或尺度？

起草时交付可追溯的条款和待决项。只评审时给出问题位置、依据、反例及最小修改建议。修订后复查原反例和受影响的引用。条款审查结论仅适用于标准本身。
