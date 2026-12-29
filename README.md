# Finn Codecraft 能力索引

在 Codex 对话中点名 `@Finn Codecraft`，说明当前任务以及你想先看建议还是直接执行。已明确要用哪项能力时，可以直接选择对应技能。

## 从 GitHub 安装

在提供插件命令的 Codex CLI 中添加[插件市场](.agents/plugins/marketplace.json)并安装。

```text
codex plugin marketplace add FinnCheung93/finn-codecraft
codex plugin add finn-codecraft@finn-codecraft-github
```

仓库根目录就是插件。安装后可在 Codex 中选择 Finn Codecraft。已经使用本地开发副本时，选用一个来源即可，避免两个同名入口。

## 按任务选择

| 下一步需要什么 | 技能 | 交付结果 |
|---|---|---|
| 设计、拆分或评审方案，编写功能，开发中调整实现 | [工程设计与实施](skills/finn-plan-changes/SKILL.md) | 按请求交付方案、计划、评审意见或改动与检查结果 |
| 把需求写成可判定的标准，或检查标准的遗漏和误判 | [验收标准设计与审查](skills/finn-define-acceptance/SKILL.md) | 验收条款、反例、待决条件或修订建议 |
| 查明报错、错误结果或偶发故障的原因，并按要求修复 | [定位并修复缺陷](skills/finn-fix-bugs/SKILL.md) | 根因、证据、修复及复测结果 |
| 对当前版本跑回归、执行文字用例、探索应用或交给人复验 | [改动验证](skills/finn-verify-changes/SKILL.md) | 区分产品表现、执行范围和证据交付，可选[核验本地证据文件](skills/finn-verify-changes/references/case-report.md) |
| 判断已实现的改动有哪些问题、风险和需要整改的地方 | [代码评审](skills/finn-review-changes/SKILL.md) | 可定位的问题、范围内的评审结论和运行证据状态 |
| 建工程地基、[建设或维护自动化测试](skills/finn-govern-repository/references/test-automation.md)，维护知识、交接、发布与清理流程 | [代码仓库治理](skills/finn-govern-repository/SKILL.md) | 可复跑的检查与反例、项目入口或治理结果 |

按当前要交付的结果选用技能，表格顺序不规定执行流程。组合使用时沿用同一对象和条件下的有效证据，按变化补查。只想听建议时可以说「从 Finn Codecraft 里推荐一个技能，说明理由，先别执行」。

## 自动化测试

- 换机或选工具时可以说「看看这个项目和我已有的工具能做什么，调研缺口，用一个代表任务验证接入效果」。见[按需工具箱](tools/README.md)、[移动端](tools/mobile.md)和[网页、桌面、接口与文件](tools/checks.md)。
- 建立测试能力时可以说「沿用这个项目的工具，把最容易出错的用户流程做成可重复运行的回归检查，用一个反例证明它能发现问题」。
- 实测时可以说「按这些用例测试当前版本。遇到提交超时先核对是否已生效，分别告诉我发现的问题、没跑完的部分和证据位置」。

可使用已有框架、设备工具或获准的 Agent 操作能力，按任务获取缺件。安装本插件不会下载驱动、连接设备或访问团队服务。可选的本机探查与用例记录脚本需要 Python 3.10 或更新版本，均无第三方依赖。私人来源可登记在用户主目录的 `.finn-codecraft/tools.md`，换机时按需从私人备份恢复。
