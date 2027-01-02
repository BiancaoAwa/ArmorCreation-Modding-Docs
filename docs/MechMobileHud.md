# 移动 HUD

> 所属机制：界面与平台 › 战斗 HUD 与仪表 · [返回机制界面](Mechanics.md#system-25)

## 规则与数值

移动端采用横屏全屏与安全区布局，默认隐藏系统栏并拦截返回键避免误退；提供虚拟摇杆、开火/瞄准/视角/制动/烟幕等可重排触控键、双指平移/缩放镜头、自动/手动观察与紧凑仪表，适配小屏/刘海/圆角/不同 DPI 与 UI 缩放。Android 渲染器可选自动推荐、Mobile Vulkan 或 Compatibility，自动依据设备能力与 Vulkan 版本推荐，失败时回退；支持三指/长按手势、触控提示与无鼠标流程，性能低时降分辨率/阴影/粒子但保留关键 HUD。移动端与桌面共用 HUD 数据模型和键位语义，提供触控诊断与一键导出诊断报告、横竖屏切换提示、稳定帧率模式和休眠/恢复处理。

## 关联条目

- 同分类机制：[HUD 组件](MechHudComponents.md) · [桌面 HUD](MechDesktopHud.md)
- 参考：[条目类型与字段速查](ReferenceFields.md) · [兼容性与版本边界](Compatibility.md) · [游戏更新日志](GameChangelog.md)
