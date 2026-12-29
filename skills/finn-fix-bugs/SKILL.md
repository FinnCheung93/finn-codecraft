---
name: finn-fix-bugs
description: Diagnose unexplained software failures or regressions, establish the cause from evidence, and fix when requested. Use finn-verify-changes to validate an existing fix.
---

# 定位并修复缺陷

从现象、预期和触发条件出发。只要求调查时交付诊断结论，区分事实、假设和缺失证据。

## 区分可能原因

选择能让不同解释产生不同结果的最小对照。可以比较正常与异常版本、输入或环境，沿实际路径追到首次偏离预期的位置。用运行结果、代码或受控实验把触发条件、错误状态和现象连起来。

难以复现时，核对实际运行版本、边界收到的对象和已有记录。需要现场协助、观测可能干扰故障或常规检查漏掉症状时，查阅[现场复测与取证](references/field-diagnosis.md)。共享前移除敏感信息。证据不足时说明哪项检查能进一步区分假设。

## 修复与复测

在授权范围内修正产生错误状态或违反约定的原因。共享路径可能同因受影响时核对相关调用方，范围外问题单列。撤除本轮临时诊断，按原条件复测并检查可能受影响的正常行为。

对照原始报告说明根因依据、修复范围、仍存在或未能复现的部分。无法复测时说明已知结果及复测条件。需要更广的[改动验证](../finn-verify-changes/SKILL.md)时，沿用同一候选的有效证据。
