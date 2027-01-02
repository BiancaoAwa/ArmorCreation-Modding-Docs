# 平台兼容

> 所属机制：界面与平台 › 主题、皮肤与平台 · [返回机制界面](Mechanics.md#system-25)

## 规则与数值

当前主力平台为 Windows 与 Android，桌面/移动共用逻辑但 UI 与渲染策略分层：Android 启动全屏/沉浸、处理安全区与返回键、自动识别 ABI（arm64-v8a/armeabi-v7a/x86_64/x86）与 Vulkan 特性、在自动推荐/Mobile Vulkan/Compatibility 间选择并支持诊断回退；低内存设备采用更小的蓝图缓存（低于 6 GiB 约 4/16 项，否则 8/32 项），桌面 ≥8 GiB 用 16/72 项、否则 8/32 项。Windows 维护渲染器配置与恢复锁，支持 Forward+、Mobile 或 Compatibility 三种后端并在启动/崩溃后记录或回退，检测上次异常退出弹安全模式/恢复选择；窗口模式支持窗口、全屏、无边框全屏与分辨率/VSYNC/DPI 适配。0.84.0 起 AMD RDNA1 显卡在 Forward+ Vulkan 下自动启用稳定保护，禁用体积雾、屏幕空间反射与时域抗锯齿/FSR 2 并改用分层雾、天空反射与 MSAA，提示可切 Direct3D 12；非 Forward+ 后端也不启用体积雾、SSR 与 TAA。无头模式跳过转场动画与 UI（并按约定关闭声音），移动端处理休眠/恢复、音频焦点、触控与横屏切换；启动阶段、渲染后端、内存/线程与设备能力写入诊断。

## 关联条目

- 同分类机制：[主题与皮肤](MechThemesSkins.md)
- 参考：[条目类型与字段速查](ReferenceFields.md) · [兼容性与版本边界](Compatibility.md) · [游戏更新日志](GameChangelog.md)
