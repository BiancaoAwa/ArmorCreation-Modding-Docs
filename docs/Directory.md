# 文档目录

本页是《装甲工程师》（ArmorCreation，简称 AC）模组开发文档的总目录，对应游戏 `0.84.0`。文档按“游戏更新 → 模组流程（含拆包）→ AI Agent（文档 + 提示词）→ 机制（系统 / 分类 / 细分机制）→ 参考与排错”组织；页面左侧导航、首页索引与本页保持一致。

## 怎么使用本目录

- **第一次写模组**：从[快速开始](GettingStarted.md)进入，跟着[完整实战](Walkthrough.md)做一遍，再按需要查阅规范页。
- **已经有明确目标**：直接看下方“按任务找文档”，再进入对应页面。
- **查字段或报错**：用[条目类型与字段速查](ReferenceFields.md)、[原版 core id 速查](CoreIds.md)与[调试与常见错误](Debugging.md)。
- **查版本更新**：直接从[游戏更新日志](GameChangelog.md)查看各版本游戏内容、模组接口与迁移影响。
- **查游戏机制**：从[机制界面](Mechanics.md)按系统、分类、细分机制进入，每个细分机制都有独立条目页；**让 AI Agent 协助开发**直接从 [AI Agent 界面](AgentSupport.md)复制提示词并跳到常规模组开发页面。
- 每个页面顶部都有“本页目录”，可以跳转到该页的二、三级标题；页面底部提供上一篇、下一篇与同组条目。

## 推荐学习路径

### 路径 A：第一次制作数据包

1. [快速开始](GettingStarted.md)：确认 API 1 / API 2 区别、安装位置，跑通最小护甲模组。
2. [完整实战](Walkthrough.md)：从零做一个带配置项的装甲包。
3. [mod.json 清单](Manifest.md) 与[内容条目](Content.md)：理解清单字段、条目操作与命名空间。
4. [护甲、复合装甲与附加板](ArmorCompositePlate.md)：掌握最常用的三类数据条目。
5. [装甲与弹道结算逻辑](ArmorBallistics.md)：理解穿深、等效厚度、跳弹、复合层、磨损与材料系数如何参与结算。
6. [武器、装填与火控逻辑](WeaponFireControl.md)：理解炮族、口径倍径、弹种、装填、测距与稳定器如何决定实际射速和命中表现。
7. [动力、传动与机动逻辑](MobilityPowertrain.md)：理解发动机/多机功率、变速箱与主减速比、牵引转向、悬挂与履带接地如何决定机动表现。
8. [散热、液冷回路与热管理](CoolingThermalManagement.md)：理解发动机产热/冷却方式、芯体/风扇/泵/管与百叶风口、风量与热平衡、寒冷泥水损伤、冷却页试算及热信号。
9. [电力、蓄电池与辅助动力](ElectricalPowerSystem.md)：理解车载直流电网、蓄电池组、基础发电/附属发电机/APU、负载优先级与降级，以及旧供电模块迁移。
10. [乘员、车组与战伤救护](CrewStationsCasualtyCare.md)：理解乘员岗位与副职、姿态工效、设计期站位与武器站效率、车内伤情/失血/防护、医疗包与自救互救、休养恢复与自动换岗。
11. [生涯、科技树与经济](CareerResearchEconomy.md)：理解每日时段、经营规则、科技组与型号研发费用，以及 `research`/`economy` 条目的作用边界。
12. [生产、合同与市场经营](ProductionContractsMarket.md)：理解样车登记、工位与材料、工单、订单验收与交付结算、公开市场挂牌与竞争企业规则。
13. [试验、展会、竞赛与自主科研](TrialsExposCompetitionsResearch.md)：理解试车任务与同版本试验记录、展会与设计评选、企业竞赛、自主科研项目与经营里程碑。
14. [员工、军营与医疗](WorkforceCampMedical.md)：理解员工岗位与班次、培训与日薪、营区时段与房间、伤情疗养、永久岗位限制与退役返聘。
15. [打包格式与包体规则](PackagingRules.md)、[发布流程与模板](ReleaseWorkflow.md)、[手动拆包教程](UnpackManual.md) 与[调试与常见错误](Debugging.md)：校验、打包、安装、本地只读核验和排查。

### 路径 B：数据包进阶与跨模组协作

1. [内容条目](Content.md)：继承、模板、配置值替换与 `add/patch/replace/remove` 权限。
2. [常见做法](Recipes.md)：新增材料、跨包引用、跨包补丁、受配置驱动的数值。
3. [条目类型与字段速查](ReferenceFields.md) 与[原版 core id 速查](CoreIds.md)：逐字段核对类型用途、字段限制与官方基础库范围。
4. [游戏更新日志](GameChangelog.md) 与[兼容性与版本边界](Compatibility.md)：核对版本变化、弃用时间、版本规则、存档依赖与联机矩阵。

### 路径 C：地图、外观与本地内容

1. [地图与布局](MapAuthoring.md)：`map` 条目、布局 JSON、资源与本地自检。
2. [视觉、音频与本地内容](VisualsAudioLocale.md)：`theme`、`audio`、`music`、`voice`、`crew_look`、`crew_head`、`livery`。
3. [资源与模型规范](AssetsAndResources.md)：路径安全、图片/音频、glTF/GLB 限制、重定向与同步。

### 路径 D：API 2、设备与 Lua

1. [API 2 与 Lua](Api2.md)：权限、条目契约、内置组件、Lua 运行时、返回键与预算。
2. [API 2 实战配方](Api2Recipes.md)：独立导弹与发射架、旋转测距仪、事件广播。
3. [电力、蓄电池与辅助动力](ElectricalPowerSystem.md)：载具电网与 `device.power_spec`、`ctx.power` 的运行期语义。
4. [资源与模型规范](AssetsAndResources.md) 与[兼容性与版本边界](Compatibility.md)：模型检查与联机限制。

### 路径 E：发布与长期维护

1. [加载、安装与生命周期](LoadOrderAndLifecycle.md)：启动、组合、事务恢复、存档保护与联机切换。
2. [车辆蓝图与设计码](BlueprintSharing.md)：`.aev`、设计码、蓝图 PNG 的导入导出与模组依赖规则。
3. [打包格式与包体规则](PackagingRules.md)：ModKit、`.aemod`、`.aemodpack` 结构与包体强制规则。
4. [发布流程与模板](ReleaseWorkflow.md)：版本位选择、发布说明模板与发布前检查清单建议。
5. [调试与常见错误](Debugging.md)、[常见问题](Faq.md) 与[术语表](Glossary.md)。

### 路径 F：AI Agent 协作与本地研究

1. [AI Agent 界面](AgentSupport.md)：文档入口、可复制提示词与常规模组开发页面直达链接。
2. [AI Agent 约束与边界](AgentRules.md)：动手前必须遵守的规则与边界。
3. [AI Agent 工作流](AgentWorkflow.md)：模组开发闭环、任务模板与常见失败模式。
4. [机器可读入口参考](AgentExports.md)：`/llms.txt`、`/llms-full.txt`、`/search-index.json` 与 `AGENTS.md` 的结构。
5. [游戏包与脚本格式](GamePackageFormat.md)：PCK、GDC/GDSC、令牌缓冲与拆包产物结构。
6. [AI 与拆包查证](AgentUnpack.md)：为什么 AI 需要拆包、证据源对照与查证方法。
7. [手动拆包教程](UnpackManual.md)：亲手拆包、解码脚本、检索与清理步骤。

## 分组目录

### 游戏更新

游戏更新日志放在独立一级入口，首页按钮与左侧导航首位均可直达。

| 分类 | 文档 | 内容 |
| --- | --- | --- |
| 版本记录 | [游戏更新日志](GameChangelog.md) | 各版本游戏内容与 API 变化、弃用节点与模组迁移影响 |

### 模组流程

拆包与本地核验已归入本流程；从开始制作、条目规范到打包发布与排错都在同一组。

| 阶段 | 文档 | 内容 |
| --- | --- | --- |
| 入门与导览 | [文档目录](Directory.md) | 全站分组索引、学习路径与按任务找文档 |
| 入门与导览 | [快速开始](GettingStarted.md) | API 1 / API 2 区别、安装目录、最小护甲模组、加载顺序 |
| 入门与导览 | [完整实战](Walkthrough.md) | 从零做一个带配置项的装甲包：材料、复合层、附加板、文档、升级 |
| 模组基础与规范 | [mod.json 清单](Manifest.md) | 必填与可选字段、版本规则、依赖、加载顺序、配置项、API 2 权限 |
| 模组基础与规范 | [内容条目](Content.md) | `content/` 与 `patches/`、操作语义、命名空间、继承、实际作用与缺省回退 |
| 模组基础与规范 | [条目类型与字段速查](ReferenceFields.md) | 全部 `type`、字段类型、按系统分类、通用规则、关键校验与错误定位 |
| 模组基础与规范 | [常见做法](Recipes.md) | 新增材料、引用外部材料、150 mm 上限复合结构、附加板、跨包补丁、模板与可调配置 |
| 脚本与扩展 | [API 2 与 Lua](Api2.md) | 能力声明、条目契约、内置组件、Lua 运行时、返回键与预算 |
| 脚本与扩展 | [API 2 实战配方](Api2Recipes.md) | 独立导弹与发射架、旋转测距仪、事件广播三套完整示例 |
| 打包、发布与生命周期 | [打包与发布总览](ToolsAndRelease.md) | 打包发布主题入口，区分客观规则页与流程建议页 |
| 打包、发布与生命周期 | [打包格式与包体规则](PackagingRules.md) | ModKit 接口、`.aemod`、`.aemodpack`、包体限制、导入行为与版本字段规则 |
| 打包、发布与生命周期 | [发布流程与模板](ReleaseWorkflow.md) | 目录组织、版本位选择、发布说明模板、更新流程、仓库结构与自检建议 |
| 打包、发布与生命周期 | [加载、安装与生命周期](LoadOrderAndLifecycle.md) | 启动加载、`profiles.json`、升级恢复、组合、存档保护与联机切换 |
| 打包、发布与生命周期 | [车辆蓝图与设计码](BlueprintSharing.md) | 分享 `.aev`、设计码、蓝图 PNG；体积限制、来源署名与模组依赖导入规则 |
| 拆包与本地核验 | [游戏包与脚本格式](GamePackageFormat.md) | PCK 独立/内嵌布局、GDC/GDSC、令牌缓冲与拆包产物布局 |
| 拆包与本地核验 | [手动拆包教程](UnpackManual.md) | 准备、提取、脚本解码、检索、全资源导出与手工核对 |
| 拆包与本地核验 | [AI 与拆包查证](AgentUnpack.md) | 为什么 AI 需要拆包、证据源对照、查证方法与上下文控制 |
| 调试与检查 | [调试与常见错误](Debugging.md) | 诊断入口、报错对照、按症状排查与测试建议 |

### AI Agent

这一界面采用“文档 + 提示词”的形式，并直接连接常规模组开发页面；拆包文档已移入“模组流程”。

| 栏目 | 文档 | 内容 |
| --- | --- | --- |
| 入口与提示词 | [AI Agent 界面](AgentSupport.md) | 文档入口、8 组可复制提示词与常规模组开发页面直达链接 |
| 规则与工作流 | [AI Agent 约束与边界](AgentRules.md) | 模组内容边界、权限约束、本地研究边界、版本与证据规则 |
| 规则与工作流 | [AI Agent 工作流](AgentWorkflow.md) | 模组开发闭环、任务模板与常见失败模式 |
| 机器可读导出 | [机器可读入口参考](AgentExports.md) | `llms.txt`、`llms-full.txt`、`search-index.json` 与 `AGENTS.md` 的结构和限制 |

### 机制

机制按**系统 → 分类 → 细分机制**组织在[机制界面](Mechanics.md)：当前共 30 个系统、165 个细分机制条目与 14 篇机制专题。每个细分机制都有独立页面（如[装甲板与材料](MechArmorModules.md)、[反应装甲组件](MechReactiveArmorModules.md)、[APS 目录与系统](MechApsSystems.md)），页面之间按同分类机制与专题互相链接。公开页面只说明机制结果、数值口径与模组可见效果，不列出反编译源码、内部函数或逐脚本条目。

- [1. 军械库与枪械工坊](Mechanics.md#system-1)：分类：枪械设计与装配、供弹与枪管工具、展示与试射
- [2. 装甲与防护](Mechanics.md#system-2)：分类：装甲材料与结构、反应装甲、主动防护系统；专题：[护甲、复合装甲与附加板](ArmorCompositePlate.md)、[装甲与弹道结算逻辑](ArmorBallistics.md)
- [3. 车体结构、模型与附件](Mechanics.md#system-3)：分类：结构与装配、外部附件与装饰、外观与内部、模型与资源
- [4. 武器、火控与供弹](Mechanics.md#system-4)：分类：主炮与炮塔、自动炮与机枪、供弹系统、弹药与发射、火控与观瞄；专题：[武器、装填与火控逻辑](WeaponFireControl.md)
- [5. 动力、传动与电力](Mechanics.md#system-5)：分类：动力总成、传动系统、车载电网、照明与信号；专题：[动力、传动与机动逻辑](MobilityPowertrain.md)、[电力、蓄电池与辅助动力](ElectricalPowerSystem.md)
- [6. 行走与悬挂](Mechanics.md#system-6)：分类：车架与悬挂、履带与车轮、行驶与接地
- [7. 散热与热管理](Mechanics.md#system-7)：分类：热网络与求解、热系统硬件、热系统控制；专题：[散热、液冷回路与热管理](CoolingThermalManagement.md)
- [8. 乘员与车内系统](Mechanics.md#system-8)：分类：车组管理、驾驶舱、车内安全与救护；专题：[乘员、车组与战伤救护](CrewStationsCasualtyCare.md)
- [9. 载具模拟、损伤与平衡](Mechanics.md#system-9)：分类：综合模拟、损伤系统
- [10. 载具设计工作台](Mechanics.md#system-10)：分类：编辑框架与部件库、载具结构与防护表单、武器与供弹表单、动力行走与热控表单、乘员内饰与外观表单
- [11. 工程分析与 Pro 建模](Mechanics.md#system-11)：分类：工程分析、Pro 建模
- [12. 蓝图分享与工坊仓储](Mechanics.md#system-12)：分类：蓝图分享、工坊仓储与恢复
- [13. 航空系统](Mechanics.md#system-13)：分类：飞行控制与仪表、机体结构与动力、挂载与武器、航空工坊与试验
- [14. 舰船与港口](Mechanics.md#system-14)：分类：舰船设计、港口与海域
- [15. 战斗与战术](Mechanics.md#system-15)：分类：战术 AI 与指挥、遭遇战与部署、战斗界面与记录
- [16. 试验场与测试设备](Mechanics.md#system-16)：分类：靶场与训练、试验与诊断、驾驶与观察设备
- [17. 天气、气候与植被](Mechanics.md#system-17)：分类：气候系统、地表与植被
- [18. 战斗特效与弹道表现](Mechanics.md#system-18)：分类：弹道与抛射、烟尘与火焰、反馈与资源
- [19. 世界地图与场景](Mechanics.md#system-19)：分类：地图框架与路网、区域地图；专题：[地图与布局](MapAuthoring.md)
- [20. 生涯与企业经营](Mechanics.md#system-20)：分类：企业治理、研发与产业、生产与经营；专题：[生涯、科技树与经济](CareerResearchEconomy.md)、[生产、合同与市场经营](ProductionContractsMarket.md)、[试验、展会、竞赛与自主科研](TrialsExposCompetitionsResearch.md)
- [21. 营区与人员生活](Mechanics.md#system-21)：分类：营区日常、人员外观与工坊；专题：[员工、军营与医疗](WorkforceCampMedical.md)
- [22. 乘员装备与野战](Mechanics.md#system-22)：分类：乘员管理与装备、野战与医疗
- [23. 展会与展示空间](Mechanics.md#system-23)：分类：展会运行、军械展厅、展示与整备空间
- [24. 音频与语音](Mechanics.md#system-24)：分类：载具与战斗音频、乘员语音、环境音频；专题：[视觉、音频与本地内容](VisualsAudioLocale.md)
- [25. 界面与平台](Mechanics.md#system-25)：分类：战斗 HUD 与仪表、菜单与流程界面、主题、皮肤与平台
- [26. 网络与联机](Mechanics.md#system-26)：分类：发现与目录、协议与传输、大厅与对战
- [27. 模组与数据扩展](Mechanics.md#system-27)：分类：模组包与契约、模组运行时、模组战场与模板
- [28. 性能优化](Mechanics.md#system-28)：分类：预算与追踪、批处理作业
- [29. 资源与开发工具](Mechanics.md#system-29)：分类：资源数据、开发工具；专题：[资源与模型规范](AssetsAndResources.md)
- [30. 游戏入口与主控](Mechanics.md#system-30)：分类：启动入口

### 参考与排错

| 分类 | 文档 | 内容 |
| --- | --- | --- |
| 版本与数据 | [原版 core id 速查](CoreIds.md) | 护甲、机枪、发动机、悬挂、导弹、发射架、APS、装饰件、涂装与科技的原版 id、名称与可用范围 |
| 兼容与排错 | [兼容性与版本边界](Compatibility.md) | `0.84.0` 支持范围、联机矩阵、存档依赖、迁移速查 |
| 兼容与排错 | [常见问题](Faq.md) | 按安装、条目、资源、API 2、联机发布与文档工具分类的问答 |
| 术语 | [术语表](Glossary.md) | AC、API、条目、继承、LOCAL、capability、ctx、RHA/HHA 等术语 |

## 按任务找文档

| 我想…… | 先读 | 再查 |
| --- | --- | --- |
| 做一个最小模组 | [快速开始](GettingStarted.md) | [Manifest](Manifest.md)、[Content](Content.md) |
| 新增装甲材料或复合装甲 | [护甲、复合装甲与附加板](ArmorCompositePlate.md) | [装甲与弹道结算逻辑](ArmorBallistics.md)、[Recipes](Recipes.md)、[CoreIds](CoreIds.md) |
| 调装甲数值或解释击穿、跳弹、磨损现象 | [装甲与弹道结算逻辑](ArmorBallistics.md) | [护甲、复合装甲与附加板](ArmorCompositePlate.md)、[Recipes](Recipes.md) |
| 调火炮口径/倍径或解释穿深、射速、后坐、测距与稳定器 | [武器、装填与火控逻辑](WeaponFireControl.md) | [装甲与弹道结算逻辑](ArmorBallistics.md)、[条目类型与字段速查](ReferenceFields.md)、[内容条目](Content.md) |
| 调发动机、变速箱、履带或解释车跑不动、油耗与爬坡 | [动力、传动与机动逻辑](MobilityPowertrain.md) | [散热、液冷回路与热管理](CoolingThermalManagement.md)、[内容条目](Content.md)、[条目类型与字段速查](ReferenceFields.md)、[车辆蓝图与设计码](BlueprintSharing.md) |
| 解释过热、水温高、风扇/水泵不转、百叶/风口堵塞、漏液或散热器迁移 | [散热、液冷回路与热管理](CoolingThermalManagement.md) | [动力、传动与机动逻辑](MobilityPowertrain.md)、[电力、蓄电池与辅助动力](ElectricalPowerSystem.md)、[兼容性与版本边界](Compatibility.md) |
| 调蓄电池、APU、供电限载、设备供电或旧供电模块迁移 | [电力、蓄电池与辅助动力](ElectricalPowerSystem.md) | [动力、传动与机动逻辑](MobilityPowertrain.md)、[散热、液冷回路与热管理](CoolingThermalManagement.md)、[兼容性与版本边界](Compatibility.md)、[API 2 与 Lua](Api2.md) |
| 查科技树节点、研发费用、经营预设或经济倍率 | [生涯、科技树与经济](CareerResearchEconomy.md) | [原版 core id 速查](CoreIds.md)、[条目类型与字段速查](ReferenceFields.md)、[内容条目](Content.md) |
| 查样车收费、工厂排产与材料、合同验收/交付、公开市场或兵工供货 | [生产、合同与市场经营](ProductionContractsMarket.md) | [生涯、科技树与经济](CareerResearchEconomy.md)、[常见问题](Faq.md) |
| 查试车任务、试验记录、展会与设计评选、企业竞赛、自主科研或里程碑 | [试验、展会、竞赛与自主科研](TrialsExposCompetitionsResearch.md) | [生涯、科技树与经济](CareerResearchEconomy.md)、[生产、合同与市场经营](ProductionContractsMarket.md) |
| 查员工岗位/班次/培训/日薪、营区房间与时段、疗养治疗或退役返聘 | [员工、军营与医疗](WorkforceCampMedical.md) | [生产、合同与市场经营](ProductionContractsMarket.md)、[视觉、音频与本地内容](VisualsAudioLocale.md) |
| 查乘员席位岗位/姿态工效、炮位效率、车内受伤失血、急救包与自救互救或换岗 | [乘员、车组与战伤救护](CrewStationsCasualtyCare.md) | [武器、装填与火控逻辑](WeaponFireControl.md)、[员工、军营与医疗](WorkforceCampMedical.md) |
| 让数值随配置项变化 | [Manifest](Manifest.md) 的 `settings` | [Content](Content.md) 的配置值替换、[Recipes](Recipes.md) |
| 跨模组引用或修改条目 | [Content](Content.md) 的跨包权限 | [Recipes](Recipes.md)、[LoadOrderAndLifecycle](LoadOrderAndLifecycle.md) |
| 替换原版贴图或音效 | [Manifest](Manifest.md) 的 `assets_redirects` | [AssetsAndResources](AssetsAndResources.md)、[VisualsAudioLocale](VisualsAudioLocale.md) |
| 制作地图 | [地图与布局](MapAuthoring.md) | [AssetsAndResources](AssetsAndResources.md) |
| 添加自定义语音、涂装、乘员外观 | [视觉、音频与本地内容](VisualsAudioLocale.md) | [AssetsAndResources](AssetsAndResources.md) |
| 分享带模组的车辆或跨平台转移蓝图 | [车辆蓝图与设计码](BlueprintSharing.md) | [兼容性与版本边界](Compatibility.md)、[加载、安装与生命周期](LoadOrderAndLifecycle.md) |
| 编写设备、组件、事件或 Lua | [API 2 与 Lua](Api2.md) | [API 2 实战配方](Api2Recipes.md)、[Compatibility](Compatibility.md) |
| 打包、升级与发布 | [打包格式与包体规则](PackagingRules.md) | [发布流程与模板](ReleaseWorkflow.md)、[加载、安装与生命周期](LoadOrderAndLifecycle.md) |
| 用 AI Agent 辅助写模组与验证 | [AI Agent 约束与边界](AgentRules.md) | [AI Agent 工作流](AgentWorkflow.md)、[ReferenceFields](ReferenceFields.md) |
| 给 AI Agent 接文档上下文 | [机器可读入口参考](AgentExports.md) | [AI Agent 工作流](AgentWorkflow.md) |
| 人工手动拆包或查拆包格式 | [手动拆包教程](UnpackManual.md) | [游戏包与脚本格式](GamePackageFormat.md) |
| 让 AI 查本地字段、默认值、报错或资源路径 | [AI 与拆包查证](AgentUnpack.md) | [ReferenceFields](ReferenceFields.md)、[CoreIds](CoreIds.md)、[AssetsAndResources](AssetsAndResources.md) |
| 排查报错或联机问题 | [调试与常见错误](Debugging.md) | [常见问题](Faq.md)、[兼容性与版本边界](Compatibility.md) |
| 查某个字段或原版 id | [条目类型与字段速查](ReferenceFields.md) | [原版 core id 速查](CoreIds.md)、[术语表](Glossary.md) |
| 查某类模组的用途、字段限制或弃用情况 | [条目类型与字段速查](ReferenceFields.md) | [内容条目](Content.md)、[兼容性与版本边界](Compatibility.md)、[游戏更新日志](GameChangelog.md) |

## 文档约定

- **版本基线**：所有校验与运行期规则对应游戏 `0.84.0`；旧版本差异见[兼容性与版本边界](Compatibility.md)。
- **通用占位**：示例统一使用 `example.*`、`other.*` 作为包 id，`awa.armor` 只作为真实第三方模组示例，文档不绑定任何特定模组。
- **规则与建议**：游戏校验规则以各规范页与源码口径为准；目录组织、版本号选择、发布流程与更新步骤属于作者建议，可以按项目需要调整。规则页与流程/教程页已尽量分开，典型拆分见[打包格式与包体规则](PackagingRules.md)与[发布流程与模板](ReleaseWorkflow.md)，以及 [AI Agent 约束与边界](AgentRules.md)与[AI Agent 工作流](AgentWorkflow.md)。
- **文件命名**：文档页、示例内容文件与仓库内文本文件统一使用 PascalCase；游戏固定文件名（`mod.json`、`profiles.json` 等）与固定目录（`content/`、`patches/`、`scripts/`）保持原样。
- **路径与标识**：模组 `id` 使用 `作者.包名`；新增条目 id 使用 `包id:条目名`；原版条目使用 `core:` 前缀。
- **AI Agent 入口**：文档与提示词见 [AI Agent 界面](AgentSupport.md)；规则见[约束与边界](AgentRules.md)，工作流见[工作流](AgentWorkflow.md)；拆包在“模组流程”中见[手动拆包教程](UnpackManual.md)；机器可读输出为 `/llms.txt`、`/llms-full.txt`、`/search-index.json`；文档仓库维护约定见仓库根目录 `AGENTS.md`。
