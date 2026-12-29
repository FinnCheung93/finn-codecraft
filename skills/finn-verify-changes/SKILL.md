---
name: finn-verify-changes
description: Run regression suites, follow natural-language cases, explore an application for defects or verify a specific build, fix or deployment. Report observed behavior and evidence gaps. Use finn-govern-repository to build a reusable test suite.
---

# 改动验证

明确被测对象、适用条件和要证明的结果。按项目入口查已有指南和检查。没有正式版本或测试体系时，标明实际文件或运行对象，用可重复的小样本、直接调用或独立对照验证。

从已确认的目标和约定取得预期。候选同时改了断言或门禁时，用独立基准核对变更依据。条件有歧义时列出待决项，继续可独立判断的检查。

## 取得证据

选择能直接证明结果的最小检查。只准备前置条件，让被测动作产生结果。沿同一次操作核对关键输入、输出和副作用。按风险补查失败、恢复及相关旧行为。验证修复时复用有效的原条件复测证据，缺失时补跑。

对象或条件变化时补验受影响的部分。使用模拟或回放时标明替代环节和未实测部分。旧实现也通过新检查或要证明事件未发生时，查[检查的辨别力](references/verification-methods.md#检查的辨别力)。涉及现场数据、分段联调、交互、性能、迁移、部署、遥测、人工验收或历史证据时，按需查[专项验收方法](references/verification-methods.md)。

按用例实测、探索应用或交给人复验时，查[自动化与接管](references/verification-methods.md#自动化与接管)。用例和工具不扩大操作权限。没有现成报告且需要逐条核对时，可用[用例记录工具](references/case-report.md)。

## 给出结论

记录关键操作、输入、环境、预期、实际结果及证据位置。区分行为失败、环境阻塞和其他未验证项。保留间歇失败，重试遵循项目约定，无法取得新证据时说明限制。只要求验证时报告失败及复现条件，获准修复后复跑受影响的检查。

必需项失败则验收失败，缺证据的项目保留待验证并说明复跑条件。全部必需项有通过证据时，才在相应范围给出通过结论。
