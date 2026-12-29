# 操作与取证

按风险选观察点。同一次操作的输入与结果应能对应。安装前核对项目依赖，以下命令在选定的隔离环境中按需使用。

| 目标 | 已有能力或获取方式 | 最小实测与常见误判 |
|---|---|---|
| Web 交互 | 探索可用宿主浏览器。稳定回归沿用项目脚本、[Playwright](https://playwright.dev/docs/intro) 或 [Selenium](https://www.selenium.dev/documentation/)。[Python 示例](https://playwright.dev/python/docs/intro)可在虚拟环境中用 `python -m pip install playwright`，再用同一解释器执行 `python -m playwright install chromium` | 确认实际载入待测构建，保存后重新打开，下载后读文件。浏览器包和可启动的浏览器要分别核对。窄屏不能证明真机行为。 |
| 原生桌面与内嵌网页 | 查当前会话能否控制目标窗口、读取辅助功能树或使用项目调试入口。宿主缺少权限时可用应用已有测试接口或交接给人 | 确认焦点、窗口和文档，在测试副本中执行操作，关闭重开验证。只操作网页内容时标明未经过原生菜单、文件对话框或系统权限。 |
| API 与后台 | 用现有客户端、语言标准库、[curl](https://curl.se/download.html) 或项目测试运行器。Python 回归可用 [pytest](https://docs.pytest.org/en/stable/getting-started.html) | 对照受控输入、拒绝条件和接收端最终状态。超时先按请求标识查回执，避免重复写入。检查测试收集数量，空集不能代表覆盖。 |
| 动画、音视频与图像 | 视觉能力可用于找异常时段。按时间或帧复查可从 [FFmpeg](https://ffmpeg.org/download.html) 获取 ffprobe、ffmpeg。检查样本可用 `ffprobe -v error -show_streams -show_format -of json sample.mp4` | 绑定操作时间与关键帧，比较过渡中和结束后状态。解码或元数据正常仍可能有白闪、错序或缺帧。 |
| 文件和导出物 | 能用标准库读回时无需新依赖。需核对留存原件时用[用例记录工具](../skills/finn-verify-changes/references/case-report.md) | 用可区分的输入检查文件清单、内容与顺序，试一次缺项反例。文件摘要只证明所查字节一致。 |

验证保存时，用同一套动作跑正常样本和「显示成功但未写入」的受控反例，重新打开后核对内容。验证下载时，加入布局变化和缺少一项的文件，检查方法能否容忍外观变化并抓住内容缺失。宿主或浏览器升级后用相同判据比较。

需要复用团队运行器时查[测试框架的发现与接入](frameworks.md)。需要人接管或操作中断时沿用[自动化与接管](../skills/finn-verify-changes/references/verification-methods.md#自动化与接管)。
