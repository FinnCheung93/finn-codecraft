---
name: finn-review-changes
description: Review implemented changes for actionable defects, scope drift, maintainability and regression risks. Give a scoped verdict on the code. Use finn-plan-changes for proposals and finn-verify-changes for acceptance runs.
---

# 代码评审

确定评审范围、对照依据和当前实现。按实际材料检查差异，包括相关新增内容。改动涉及评判自身的规则时，核对独立基准或已确认的变更依据。

按风险选择能改变结论的问题。局部修改沿受影响路径查行为和回归即可。

- **职责与范围**。追到实际决策、持有状态和产生副作用的位置。检查是否偏离目标、重复建设或遗漏旧入口。建议简化时说明如何保持兼容和容错。
- **可靠性**。用反例检查边界、失败和恢复行为。核对测试能否识别偏差，必要时在授权内运行有区分力的检查。
- **维护与交接**。高影响变更可从实现还原流程，对照维护资料检查能否定位改动及复测范围。

涉及共享抽象、访问条件、遥测、迁移、集成或交付时，按需查[专项评审方法](references/review-methods.md)。项目有正式门禁时遵守其条件。独立复核使用同一候选和原始依据，候选变化后重审受影响的部分。

## 评审结论

按影响列出已确认问题，给出可定位的依据、触发条件和后果。风险、已有问题和建议单列。只评审时止于报告，获准修复后复审受影响范围。

分别说明代码结论和运行证据。可在静态评审范围内给出通过或需整改，并注明未执行的检查。若缺失证据直接影响判断，将对应问题标为待验证。完整验收或项目门禁是否通过另据其要求判定。
