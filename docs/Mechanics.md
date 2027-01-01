# 机制界面

本页是《装甲工程师》（ArmorCreation，简称 AC）游戏机制文档的统一入口，对应游戏 `0.81.1`。全部机制页按**系统 → 分类 → 子分类**聚合，每个子分类直接对应一篇机制文档。

机制页解释游戏规则与运行逻辑；具体字段、默认值和校验限制查[条目类型与字段速查](ReferenceFields.md)；模组制作步骤、打包与拆包回到[文档目录](Directory.md)的“模组流程”。AI Agent 文档与提示词见 [AI Agent 界面](AgentSupport.md)。

## 快速切换

- [装甲与武器系统](#system-armor)
- [载具与动力系统](#system-vehicle)
- [乘员与车内系统](#system-crew)
- [生涯与经营系统](#system-career)
- [场景与表现系统](#system-scene)

## 装甲与武器系统 {: #system-armor }

| 分类 | 子分类 | 文档 | 内容 |
| --- | --- | --- | --- |
| 防护 | 装甲结构与材料 | [护甲、复合装甲与附加板](ArmorCompositePlate.md) | `armor`、`composite`、`plate` 的字段、数值口径、选型与示例 |
| 防护 | 穿深与弹道结算 | [装甲与弹道结算逻辑](ArmorBallistics.md) | 穿深预算、等效厚度、转正与跳弹、复合层路径、耐久磨损与反应装甲 |
| 火力 | 武器与火控 | [武器、装填与火控逻辑](WeaponFireControl.md) | 炮族与口径倍径、弹种与弹药缩放、装填与自动装填、测距/稳定器、射击判定与后坐散布 |

## 载具与动力系统 {: #system-vehicle }

| 分类 | 子分类 | 文档 | 内容 |
| --- | --- | --- | --- |
| 行走与传动 | 动力与机动 | [动力、传动与机动逻辑](MobilityPowertrain.md) | 发动机与多机功率、变速箱与主减速比、牵引转向、悬挂与履带接地、油耗与续航 |
| 热管理 | 散热与液冷 | [散热、液冷回路与热管理](CoolingThermalManagement.md) | 发动机产热与冷却方式、芯体/风扇/水泵/管路/百叶、液冷回路、风量与热平衡、环境与战损、热信号 |
| 车载电力 | 电网与蓄电池 | [电力、蓄电池与辅助动力](ElectricalPowerSystem.md) | 车载直流电网、蓄电池与转换器、发电/APU、负载优先级与降级、`device.power_spec` 与旧供电迁移 |

## 乘员与车内系统 {: #system-crew }

| 分类 | 子分类 | 文档 | 内容 |
| --- | --- | --- | --- |
| 车组 | 乘员工位与战伤 | [乘员、车组与战伤救护](CrewStationsCasualtyCare.md) | 乘员岗位与副职、姿态工效、站位与武器站效率、伤情与失血、急救包、互救与换岗 |

## 生涯与经营系统 {: #system-career }

| 分类 | 子分类 | 文档 | 内容 |
| --- | --- | --- | --- |
| 科技与经济 | 生涯与研发 | [生涯、科技树与经济](CareerResearchEconomy.md) | 每日时段、企业等级、经营预设、科技树与型号研发费用、`research`/`economy` 边界 |
| 生产与市场 | 生产与合同 | [生产、合同与市场经营](ProductionContractsMarket.md) | 样车登记、工位与材料采购、工单、合同验收与交付、公开市场、兵工供货与同行竞争 |
| 试验与科研 | 试验与竞赛 | [试验、展会、竞赛与自主科研](TrialsExposCompetitionsResearch.md) | 试车任务与试验记录、展会与设计评选、企业竞赛、自主科研项目与经营里程碑 |
| 人力与医疗 | 员工与医疗 | [员工、军营与医疗](WorkforceCampMedical.md) | 员工岗位与班次、聘任/培训/日薪、营区时段与房间、伤情疗养与永久岗位限制、退役返聘 |

## 场景与表现系统 {: #system-scene }

| 分类 | 子分类 | 文档 | 内容 |
| --- | --- | --- | --- |
| 地图 | 地图与布局 | [地图与布局](MapAuthoring.md) | `map` 条目、布局 JSON、资源要求、坐标规则与排错 |
| 视听与本地化 | 视觉与音频 | [视觉、音频与本地内容](VisualsAudioLocale.md) | `theme`、`audio`、`music`、`voice`、`crew_look`、`crew_head`、`livery` 与 LOCAL |
| 资源管线 | 资源与模型 | [资源与模型规范](AssetsAndResources.md) | 路径安全、图片/音频、glTF/GLB 限制、`assets_redirects` 与同步边界 |

## 按字段与数值反查机制

- 条目类型、字段限制与关键校验：[条目类型与字段速查](ReferenceFields.md)
- 原版 `core:` id 与可用范围：[原版 core id 速查](CoreIds.md)
- 版本差异、弃用与迁移：[游戏更新日志](GameChangelog.md)、[兼容性与版本边界](Compatibility.md)
- 报错与症状排查：[调试与常见错误](Debugging.md)
