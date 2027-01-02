# 装甲工程师（ArmorCreation）模组开发文档

《装甲工程师》（ArmorCreation，简称 AC）模组作者文档，对应游戏 `0.84.0`。

在线文档：<https://biancaoawa.github.io/ArmorCreation-Modding-Docs/>

文档站采用维基百科 Vector 风格与响应式布局，主题色为 `#858177`；正文中的字段、示例与排错口径对应游戏 `0.84.0`。

覆盖 API 1 数据包、API 2 与 Lua、资源、地图、打包发布、调试与本地拆包；字段与校验以当前游戏版本为准。文档站分为“游戏更新”“模组流程”“AI Agent”“机制”“参考与排错”五个一级入口：拆包归入模组流程；AI Agent 采用文档 + 提示词形式并连接常规模组开发页面；机制页按系统 → 分类 → 细分机制组织 30 个系统、165 个细分机制条目与 14 篇机制专题，每个细分机制均有独立页面（由 `Tools/MechanismPages.json` 维护入口元数据），只说明机制结果、数值口径与模组可见效果，入口见[机制界面](docs/Mechanics.md)；AI Agent 入口见 [AI Agent 界面](docs/AgentSupport.md)。每个页面底部展示关键词索引并支持点击搜索，站内搜索按标题、关键词、章节标题与正文加权；文档站同时提供 `/llms.txt`、`/llms-full.txt`、`/search-index.json` 机器可读入口。

文档不绑定任何特定模组：示例统一使用 `example.*`、`other.*` 等通用占位包 id，`awa.armor` 只作为真实第三方模组的示例出现。目录组织、版本管理、发布与检查步骤均为作者流程建议，游戏实际校验规则以各规范页为准。

## 文档导航

文档按“游戏更新 → 模组流程（含拆包）→ AI Agent（文档 + 提示词）→ 机制（系统 / 分类 / 细分机制）→ 参考与排错”组织。

| 一级入口 | 阶段 / 系统 / 分类 | 文档 | 内容 |
| --- | --- | --- | --- |
| 游戏更新 | 版本记录 | [游戏更新日志](docs/GameChangelog.md) | 各版本游戏内容与 API 变化、弃用节点和模组迁移影响 |
| 模组流程 | 入门与导览 | [文档目录](docs/Directory.md) | 全站分组索引、推荐学习路径、按任务找文档与文档约定 |
| 模组流程 | 入门与导览 | [快速开始](docs/GettingStarted.md) | API 1 / API 2 区别、安装目录、从零做最小护甲模组、加载顺序 |
| 模组流程 | 入门与导览 | [完整实战](docs/Walkthrough.md) | 从零做一个带配置项的装甲包：材料、复合层、附加板、文档、升级 |
| 模组流程 | 模组基础与规范 | [mod.json 清单](docs/Manifest.md) | 必填/可选字段、版本规则、依赖、加载顺序、配置项、API 2 权限 |
| 模组流程 | 模组基础与规范 | [内容条目](docs/Content.md) | `content/` 与 `patches/`、`add/patch/replace/remove`、命名空间、继承与实际作用 |
| 模组流程 | 模组基础与规范 | [条目类型与字段速查](docs/ReferenceFields.md) | 全部 `type` 按系统分类、字段类型、通用规则、关键校验与错误定位 |
| 模组流程 | 模组基础与规范 | [常见做法](docs/Recipes.md) | 新增材料、引用外部材料、超 150 mm 复合结构、附加板、跨模组补丁与配置 |
| 模组流程 | 脚本与扩展 | [API 2 与 Lua](docs/Api2.md) | 能力声明、条目契约、内置组件、Lua 运行时与脚本模板 |
| 模组流程 | 脚本与扩展 | [API 2 实战配方](docs/Api2Recipes.md) | 独立导弹与发射架、旋转测距仪、事件广播三套完整示例 |
| 模组流程 | 打包、发布与生命周期 | [打包与发布总览](docs/ToolsAndRelease.md) | ModKit 与打包发布主题入口，区分规则页与流程建议页 |
| 模组流程 | 打包、发布与生命周期 | [打包格式与包体规则](docs/PackagingRules.md) | ModKit 接口、`.aemod`/`.aemodpack` 结构、包体限制、导入行为与版本字段规则 |
| 模组流程 | 打包、发布与生命周期 | [发布流程与模板](docs/ReleaseWorkflow.md) | 目录组织、版本位选择、发布说明模板、更新流程、仓库结构与自检建议 |
| 模组流程 | 打包、发布与生命周期 | [加载、安装与生命周期](docs/LoadOrderAndLifecycle.md) | 启动加载、`profiles.json`、安装升级、事务恢复、组合、存档保护与联机切换 |
| 模组流程 | 打包、发布与生命周期 | [车辆蓝图与设计码](docs/BlueprintSharing.md) | `.aev`、设计码、蓝图 PNG 的格式、体积限制与模组依赖导入规则 |
| 模组流程 | 拆包与本地核验 | [游戏包与脚本格式](docs/GamePackageFormat.md) | PCK 独立/内嵌布局、GDC/GDSC、令牌缓冲与拆包产物布局 |
| 模组流程 | 拆包与本地核验 | [手动拆包教程](docs/UnpackManual.md) | 准备、提取、脚本解码、检索、全资源导出与手工核对步骤 |
| 模组流程 | 拆包与本地核验 | [AI 与拆包查证](docs/AgentUnpack.md) | AI 为什么需要拆包、证据源对照、查证方法与上下文控制 |
| 模组流程 | 调试与检查 | [调试与常见错误](docs/Debugging.md) | 诊断入口、报错对照、按症状排查与测试建议 |
| AI Agent | 入口与提示词 | [AI Agent 界面](docs/AgentSupport.md) | 文档入口、可复制提示词与常规模组开发页面直达链接 |
| AI Agent | 规则与工作流 | [AI Agent 约束与边界](docs/AgentRules.md) | 模组内容边界、权限约束、研究边界、版本与证据规则 |
| AI Agent | 规则与工作流 | [AI Agent 工作流](docs/AgentWorkflow.md) | 模组开发闭环、任务模板与常见失败模式 |
| AI Agent | 机器可读导出 | [机器可读入口参考](docs/AgentExports.md) | `llms.txt`、`llms-full.txt`、`search-index.json` 与 `AGENTS.md` 的结构和限制 |
| 机制 | 全部系统 / 165 条细分机制条目 | [机制界面](docs/Mechanics.md) | 30 个系统、165 个细分机制的树状入口，每项链接到独立条目页；只说明机制结果与模组可见效果 |
| 机制 | 装甲与防护 / 专题机制 | [护甲、复合装甲与附加板](docs/ArmorCompositePlate.md) | `armor`、`composite`、`plate` 字段、数值口径、示例与选型 |
| 机制 | 装甲与防护 / 专题机制 | [装甲与弹道结算逻辑](docs/ArmorBallistics.md) | 穿深预算、等效厚度、转正与跳弹、复合层路径、耐久磨损与反应装甲规则 |
| 机制 | 武器、火控与供弹 / 专题机制 | [武器、装填与火控逻辑](docs/WeaponFireControl.md) | 炮族与口径倍径、弹种表与弹药缩放、装填与自动装填、测距/稳定器、射击判定与后坐散布 |
| 机制 | 动力、传动与电力 / 专题机制 | [动力、传动与机动逻辑](docs/MobilityPowertrain.md) | 发动机配置与多机权重、散热与油耗、变速箱与主减速比、牵引转向、悬挂与履带接地 |
| 机制 | 散热与热管理 / 专题机制 | [散热、液冷回路与热管理](docs/CoolingThermalManagement.md) | 发动机产热与冷却方式、换热芯体/风扇/水泵/管路/百叶、液冷回路、风量与热平衡、寒冷泥水损伤、冷却页试算、热信号与旧散热器迁移 |
| 机制 | 动力、传动与电力 / 专题机制 | [电力、蓄电池与辅助动力](docs/ElectricalPowerSystem.md) | 车载直流电网、蓄电池组与电压转换、基础发电/附属发电机/APU/牵引降压、负载优先级与降级、旧供电迁移与 `device.power_spec` |
| 机制 | 乘员与车内系统 / 专题机制 | [乘员、车组与战伤救护](docs/CrewStationsCasualtyCare.md) | 5 个主岗位与副职、8 种姿态与工效、设计期站位/干涉/武器站效率、伤情/失血/防护、医疗包与自救互救、休养恢复与自动换岗 |
| 机制 | 生涯与企业经营 / 专题机制 | [生涯、科技树与经济](docs/CareerResearchEconomy.md) | 每日时段、企业等级、经营规则预设、科技节点与型号研发费用、`research`/`economy` 条目与奖励结算 |
| 机制 | 生涯与企业经营 / 专题机制 | [生产、合同与市场经营](docs/ProductionContractsMarket.md) | 样车与登记、工位与材料采购、工单、合同验收与交付结算、公开市场挂牌、兵工供货与同行竞争 |
| 机制 | 生涯与企业经营 / 专题机制 | [试验、展会、竞赛与自主科研](docs/TrialsExposCompetitionsResearch.md) | 试车任务与同版本试验记录、展会与设计评选、产品设计授权、6 项企业竞赛、18 个自主科研项目与 34 个经营里程碑 |
| 机制 | 营区与人员生活 / 专题机制 | [员工、军营与医疗](docs/WorkforceCampMedical.md) | 9 个员工岗位与初始编制、聘任/班次/用餐/休假/培训与日薪、营区 8 时段与 7 个房间、伤情疗养与治疗加速、永久岗位限制、退役返聘与纪念记录 |
| 机制 | 世界地图与场景 / 专题机制 | [地图与布局](docs/MapAuthoring.md) | `map` 条目、完整布局 JSON、资源要求、坐标规则、本地自检与排错 |
| 机制 | 音频与语音 / 专题机制 | [视觉、音频与本地内容](docs/VisualsAudioLocale.md) | `theme`、`audio`、`music`、`voice`、`crew_look`、`crew_head`、`livery` 与 LOCAL 配置 |
| 机制 | 资源与开发工具 / 专题机制 | [资源与模型规范](docs/AssetsAndResources.md) | 路径安全、图片/音频/模型限制、`assets_redirects` 与联机同步边界 |
| 参考与排错 | 版本与数据 | [原版 core id 速查](docs/CoreIds.md) | 护甲、机枪、发动机、悬挂、导弹、发射架、APS、装饰件、涂装与科技的原版 id、名称与可用范围 |
| 参考与排错 | 兼容与排错 | [兼容性与版本边界](docs/Compatibility.md) | `0.84.0` 支持范围、联机矩阵、存档依赖、旧版本适配 |
| 参考与排错 | 兼容与排错 | [常见问题](docs/Faq.md) | 按安装、条目、资源、API 2、联机发布与文档工具分类的问答 |
| 参考与排错 | 术语 | [术语表](docs/Glossary.md) | AC、API、条目、继承、LOCAL、capability、ctx、RHA/HHA 等术语 |

## 示例包

`examples/ExampleArmorPack/` 是一个可直接校验的 API 1 示例：

```text
examples\ExampleArmorPack\
└─ mod\
   ├─ mod.json
   └─ content\
      ├─ Armor.json       # 新增护甲材料
      ├─ Composites.json  # 三层复合装甲
      └─ Plates.json      # 30 mm 附加板
```

`examples/ExampleConfigArmorPack/` 对应[完整实战](docs/Walkthrough.md)，额外演示 `settings` 配置项与 150 mm 复合装甲：

```text
python modkit.py check examples\ExampleArmorPack\mod
python modkit.py check examples\ExampleConfigArmorPack\mod
```

## 快速规则

- 第三方模组 `id` 采用 `作者.包名`，例如 `example.pack` 或 `other.armor`；安装目录名必须与 `id` 相同。
- 数据包声明 `"api_version": 1, "schema_version": 1`；需要脚本或 API 2 条目时两者都填 `2`。
- 新增条目只能使用本包的命名空间：`example.pack:条目名`。
- 跨包修改或引用只允许 `core:`、自己或 `dependencies` 中声明的包；`optional_dependencies` 不算修改授权。
- `game_version` 只写下界，例如 `>=0.71.0`，不写上界。
- 复合装甲 `composite` 作为车间方案时同样受 `150 mm` 总厚上限约束（`2×shell_mm + Σ层厚`）；附加板 `plate` 单板厚度上限 `150 mm`。更厚的整体结构防护用基础结构装甲（`8~300 mm`）或模块化装甲。
- 改包、换包或切换启用组合后，必须完全退出并重启游戏。

## 作者

- 作者：[Biancao Awa](https://afdian.com/a/bc_awa)

## 许可

文档内容采用 [CC BY-SA 4.0](LICENSE)。
