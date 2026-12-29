# 移动端测试

把运行测试的电脑、控制设备的节点、实际设备与已安装的 App 分开核对。先判断要证明的行为需要什么。普通逻辑可在本地测，系统弹窗需要真正触发系统交互，硬件特性和手感留给相应设备。

## Android

- 看项目的 Gradle 测试任务、设备配置和已有脚本。应用内测试沿用项目框架，系统界面和跨应用交互可查 [UI Automator](https://developer.android.com/training/testing/other-components/ui-automator)。
- 缺少设备桥时从 SDK 管理器或 [Platform Tools](https://developer.android.com/tools/releases/platform-tools) 获取。获准连设备后用 [adb](https://developer.android.com/tools/adb) 的 `adb devices -l` 查状态。未授权、离线或多台候选时不要猜目标。对选中设备用 `adb -s SERIAL shell dumpsys package PACKAGE` 局部核对版本，再核对实际启动入口。仅能列出设备时继续查应用是否已装、可操作。
- 用例若要求首次弹窗，在可重置的测试环境还原未决权限，触发、拒绝、观察降级功能，再验证授权后恢复。预设拒绝只能验证该状态下的行为。保留用户数据，未经授权不清空或卸载。

## iOS

- 有 Mac 执行环境时查 Xcode 工程的测试计划与 [XCUIAutomation](https://developer.apple.com/documentation/xcuiautomation)。可用 `xcodebuild -version` 与 `xcrun simctl list devices available` 核对工具和模拟器，再按[项目测试方案](https://developer.apple.com/documentation/xcode/running-tests-and-interpreting-results)验证指定目标。真机另查签名、信任、设备标识、Bundle ID 和构建号。
- 控制端与执行端可分离。使用远程 Mac 时验证节点实际选择的设备和回传证据。某些 [XCUITest 驱动支持非 Mac 主机](https://appium.github.io/appium-xcuitest-driver/latest/guides/non-macos-hosts/)，受真机、WebDriverAgent 准备和版本限制。上层框架可能仍要求 Mac。以本次实际驱动和框架支持范围为准。

## 可替换的执行方式

- 有获准的屏幕或设备控制能力时可直接探索，核对输入焦点、操作前后状态和接收方结果。保留最小复现，列出无法观察的环节。
- 需要跨端重复执行时，查已有项目运行器或 [Maestro](https://docs.maestro.dev/maestro-cli/how-to-install-maestro-cli) 的目标端条件和[默认权限](https://docs.maestro.dev/maestro-flows/flow-control-and-logic/permissions)。用同一行为要求验各端，保留平台允许的差异。
- 需要由代码控制设备会话时，可选 [Appium](https://appium.io/docs/en/latest/quickstart/install/)。核对服务、语言客户端和平台驱动各自版本。按需在隔离环境安装 [UiAutomator2](https://appium.io/docs/en/latest/quickstart/uiauto2-driver/) 或 [XCUITest](https://appium.github.io/appium-xcuitest-driver/latest/getting-started/installation/)。能构造会话请求、服务接受请求和真实 App 完成任务分别取证。多设备隔离账号、端口、数据与产物，结束后只释放本轮资源。
- 已有[私有测试框架](README.md#个人来源与私有工具)时，查是否允许目标产品接入，能否只调用设备、录制或报告组件。模型探查可与固定回归并存。未跑的指定套件单列，不借其他工具的通过记录代签。
