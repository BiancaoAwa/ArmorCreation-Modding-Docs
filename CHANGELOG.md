# 更新日志

## 2027-01-03

- 03:20 按 `0.84.0` 反编译结果扩写“武器、火控与供弹”系统 10 个独立机制条目：[炮塔与炮盾](docs/MechTurretGunShield.md)（9 种座圈/8 类吊篮/7 种方向机/6 种炮盾参数表）、[炮膛与炮管](docs/MechBreechBarrel.md)（5 种线膛母胚与滑膛/榴弹炮固定母胚、炮管公式、循环卡滞与 0.84.0 显示合批）、[自动炮](docs/MechAutocannon.md)（布局/口径/弹种/发射间隔/过热与供弹公式）、[机枪](docs/MechMachineGun.md)（4 种安装/7 款枪型/120 发弹盒/过热与受损）、[供弹机构](docs/MechFeedMechanism.md)（6 种自动装填机表、布局与速度公式、供电/对准、泄压板 3×3 喷口与 72%/85% 覆盖、旧版自动装弹机弃用）、[弹药与战斗部](docs/MechAmmunitionWarhead.md)（10 个弹种模板表、口径缩放/装药/飞行寿命、炮族可用弹种规则、弹药架与三类战斗部）、[抛壳系统](docs/MechCasingEjection.md)（32 口上限、18 款时代型号、5 种动画风格、弹壳物理与烟团预算）、[火控与瞄具](docs/MechFireControlSights.md)（稳定器公式、光学/激光测距表、12 款瞄具倍率表与瞄准解算）、[制导武器](docs/MechGuidedWeapons.md)（M01–M23 导弹表、L01–L18 发射架、控制模式与火炮兼容）、[烟幕释放](docs/MechSmokeDischargers.md)（6 布局/4 排列/4 编组/6 模式、60 s/6.4 m 烟云、4 填充与 3 调校系数）；顺手清理[反应装甲组件](docs/MechReactiveArmorModules.md)中的脚本路径表述。构建 208 页通过，站内链接 0 失效。
- 03:05 将 165 个细分机制拆为独立条目页：新增 `docs/Mech*.md` 页面与 `Tools/MechanismPages.json` 注册表，机制界面保留“系统 → 分类 → 细分机制”树与简短引导句，每项链接到独立条目；构建脚本把机制条目纳入全站页面、搜索索引与 `llms*.txt`，侧栏在条目页高亮“机制界面”，首页统计同步显示 165 条独立机制条目。首批按 `0.84.0` 反编译结果扩写装甲与防护 4 项：[装甲板与材料](docs/MechArmorModules.md)（12 种模块化母胚表、复合层公式与材料密度、15 种侧裙外形与尺寸上限）、[碰撞与磨损](docs/MechArmorCollisionWear.md)（装甲命中/磨损几何、接触凸包预算、炮管护卫包络）、[反应装甲组件](docs/MechReactiveArmorModules.md)（7 种型号减伤表、5 种布局、背衬/触发/状态链）、[APS 目录与系统](docs/MechApsSystems.md)（3 套系统部件与参数、状态优先级、拦截与耗电规则）；其余条目先保留现有机制结果并完成独立成页，后续按系统继续扩写。同步更新 `README.md`、`AGENTS.md`、[文档目录](docs/Directory.md)与 `Tools/BuildSite.py`。

- 更新文档基线到游戏 `0.84.0`：读取 `ArmorCreation-0.84.0-Windows-Release.zip`，解包并对比 `0.81.1` 的全部 655 个脚本，确认 102 个修改脚本、4 个新增脚本（战术点图、边境小镇可破坏道具、主机 AI 代管、实时性能监控）与 3 处数据文件变化（新增 `pz3_j` 预设、预设索引、重写边境小镇布局），未发现删除脚本。
- 更新[游戏更新日志](docs/GameChangelog.md)：新增 `0.84.0` 游戏内容与模组接口变化（统一气候与快捷气象/时刻、7 项自定义战斗规模与 4v4/5v5、战术点图与 AI 重写、边境小镇 580×520 m 重做与可破坏道具、部署大厅与战斗时间线/再来一局、三级车辆模拟分级、画质档/五场景覆盖/FSR2/TAA/MSAA 8×、实时性能监控、异步编译与热端口/传动 3D 编辑、Pro 摇摆炮塔/三轴拖拽、轮位贴合与履带松弛、炮塔泄压板、样例预设 `pz3_j`）；确认 `fields.json` 字节级一致、模组接口/API 1/2 未改、设计存档结构版本仍为 `37`、联机三类内容签名全部更新。版本速览新增 `0.84.0` 行。
- 更新[机制界面](docs/Mechanics.md)：同步 0.84.0 的 30 个系统、165 条机制摘要，其中首轮 38 条按实际改动重写或补充（S2-2、S3-8、S4-5、S6-1、S6-3、S9-1、S10-1、S10-7、S10-8、S10-9、S11-1、S11-3、S11-5、S12-4、S15-1、S15-2、S15-3、S15-4、S15-6、S15-7、S17-1、S17-2、S18-6、S19-1、S19-3、S19-5、S19-6、S24-1、S25-1、S25-2、S25-5、S25-7、S26-2、S26-4、S26-5、S28-1、S28-2、S30-1）；本地归档 `0.81.1` 摘要到 `versions/0811/MechanismDigest.json`，更新版本矩阵与回推报告到 `0.84.0`（五版本回推、`0.81.1 → 0.84.0` 差异 38 条），报告修订时间精确到时分。
- 更新[兼容性与版本边界](docs/Compatibility.md)：改写当前基线与 0.84.0 变化入口，新增 `0.81.1 → 0.84.0` 迁移速查与旧包升级步骤（模组字段/API 不变、设计存档仍为 37、边境小镇布局与 `pz3_j` 预设变化、`PARTS`/`MAPS`/`RULES` 三类签名更新、联机不互通、旧版弃用内容状态改按 0.84.0）；同步更新[游戏包与脚本格式](docs/GamePackageFormat.md)、[手动拆包教程](docs/UnpackManual.md)、[AI Agent 约束与边界](docs/AgentRules.md)、[AI Agent 入口](docs/AgentSupport.md)、[AI 与拆包查证](docs/AgentUnpack.md)、[游戏包脚本格式](docs/GamePackageFormat.md)等页面的当前基线。
- 更新主题页： [动力、传动与机动逻辑](docs/MobilityPowertrain.md)补充传动页 3D 拖动设备/支承点、成对负重轮镜像与轮位贴合车体装甲、履带松弛联动履板数与基线；[散热、液冷回路与热管理](docs/CoolingThermalManagement.md)补充统一气候环境温度/扬尘接入、热/冷端口 3D 标记与实时重算、`thermal_port_ver=2` 旧端口翻转迁移与联机签名；[武器、装填与火控逻辑](docs/WeaponFireControl.md)补充炮塔泄压板须启用选项且有弹药机构节点、3×3 喷口通道检查与覆盖折减；[车辆蓝图与设计码](docs/BlueprintSharing.md)补充设计存档仍为 37、`thermal_port_ver` 与摇摆炮塔塔壳数据；[术语表](docs/Glossary.md)新增统一气候、战术点图、车辆模拟分级术语并更新当前状态。
- 全站当前基线由 `0.81.1` 更新为 `0.84.0`（历史 `0.81.1 起` 说明保留），未修改各页原有机制数值与 API 1/2 字段口径；同步更新 `README.md`、`AGENTS.md` 当前基线，并修正发布构建脚本模板中的当前游戏版本。构建与检查通过后推送。
- 01:56 逐脚本深读复核 `0.84.0` 机制：修正边境小镇可破坏道具为 10 类 77 件并改写碎裂/倒伏、撞击分桶、弹丸/爆炸半径（`max(3.2, 爆炸半径×1.15)`）与碎块规则，删除无依据的 3.6 m 固定水深/通航、3.2 m 上限与 100 kg 上限；战术点图改为 10~32 m 自适应格距并补全离线七动作、五级 AI 参数、受击压力、灭火/维修/偷袭与 3~5 人小队调度；区分快速遭遇战 4 个规模预设与自定义战斗 7 种模式；补全气候公式、旧天气/时段阈值与冬季林地/干晴温度边界；修正桌面画质菜单顺序（不含自适应）、AA 可用范围与自适应比例/帧率阈值；性能监控改为约 0.45 秒刷新并移除不存在的长按导出，改为设置页“性能与异常诊断”导出与离开工坊自动快照；补充宿主装甲合批、炮管批次、炮管护卫盒、热端口第 2 版迁移与受击镜头姿态缓存。同步更新[游戏更新日志](docs/GameChangelog.md)、[机制界面](docs/Mechanics.md)、[术语表](docs/Glossary.md)与本地回推报告；`0.81.1 → 0.84.0` 差异由 38 条增至 42 条（新增 S3-7、S4-2、S7-1、S18-5），回推报告最后修订 `2027-01-03 01:56`。


## 2027-01-02

- 将[游戏更新日志](docs/GameChangelog.md)移到显著位置：升级为独立一级导航分组“游戏更新”并置于侧栏首位，首页主操作按钮新增“游戏更新日志”直达入口；同步更新[文档目录](docs/Directory.md)、README 与站点索引。
- 补齐本地旧版基线（`0.76.2`、`0.80.0`、`0.81.0`）并用实际拆包/反编译对比校正旧版说明：`0.76.2` 为 60 个涂装预设、15 种底纹，`0.80.0` 为 72 个涂装预设、17 种底纹；`0.76.2`、`0.80.0`、`0.81.0` 的字段表与模组接口一致，`0.76.2 → 0.80.0` 官方数据仅删除隐私提示文本并更新涂装目录；修正 `0.80.0` 误列为“新增”的海军/气候/热管理/座舱等系统（`0.76.2` 已存在），改为记录供弹、线膛、专业建造、锻造台/工位灯与旧版自动装弹机转旧件等实际变化；更新[游戏更新日志](docs/GameChangelog.md)与 `0.76.2 → 0.80.0` 迁移表。
- 校正旧版弃用时间：旧版发动机、散热器、分层装甲、兵工厂旧弹药模式、旧车辆 JSON、旧生涯存档与 `drive_shaft`/`power_id` 在本地最早完整基线 `0.76.2` 已标为旧版或兼容保留，旧版自动装弹机自 `0.80.0`，旧版基础/四挡传动与旧式变速箱自 `0.81.0`；同步更新[兼容性与版本边界](docs/Compatibility.md)、[动力、传动与机动逻辑](docs/MobilityPowertrain.md)、[武器、装填与火控逻辑](docs/WeaponFireControl.md)、[护甲、复合装甲与附加板](docs/ArmorCompositePlate.md)、[散热、液冷回路与热管理](docs/CoolingThermalManagement.md)、[术语表](docs/Glossary.md)、[常见问题](docs/Faq.md)与[mod.json 清单](docs/Manifest.md)。
- 恢复细分机制层级：机制界面改为按“系统 → 分类 → 细分机制”聚合，共 30 个系统、165 个细分机制与 14 篇机制专题，分类结构以仅含名称的 `Tools/MechanismTaxonomy.json` 维护；细分机制为可待补充的空壳说明，只写机制结果，不包含脚本名、路径、继承、函数统计或逐脚本条目。
- 完善全部页面的关键词索引与站内搜索：为 42 个常规/专题页面新增 `Tools/SearchKeywords.json` 人工关键词表；`search-index.json` 新增 `keywords` 与 `headings` 字段，页面底部显示可点击的“关键词索引”栏并输出 `meta keywords`；站内搜索改为多词 AND 匹配，按标题、关键词、章节标题与正文加权，并在结果中展示命中的关键词与章节。
- 调整机制界面与公开文档口径：[机制界面](docs/Mechanics.md)改为按系统聚合 14 篇机制专题，只说明机制结果、数值口径与模组可见效果；删除全部逐脚本空壳页面与公开脚本清单，不再发布反编译脚本路径、继承关系、函数规模等函数级细节。完整反编译产物与本地分析清单只保留在本机，供版本 diff 与本地核验。
- 将机制界面与侧栏导航改为树状分类：机制页按“系统 → 分类 → 子分类”提供可折叠树状节点与树线连接，并标记节点层级；侧栏各分组改用可折叠树形分支（当前页所在分支自动展开，首页/目录/机制界面默认展开全部），文档目录中的机制区改为三级嵌套树列表。
- 将站点重组为四个一级入口：“模组流程”“AI Agent”“机制”“参考与排错”。拆包资料（`GamePackageFormat`、`UnpackManual`、`AgentUnpack`）从原 AI 分组移入“模组流程”的“拆包与本地核验”；[AI Agent 界面](docs/AgentSupport.md)改写为“文档 + 提示词”形式，提供 8 组可复制提示词与常规模组开发页面直达链接；新增[机制界面](docs/Mechanics.md)，全部机制页按系统 → 分类 → 子分类聚合（装甲与武器、载具与动力、乘员与车内、生涯与经营、场景与表现五套系统）；`Directory.md`、README、首页索引、侧栏导航与 `AGENTS.md` 同步改为分层结构。
- 重组站点导航、[文档目录](docs/Directory.md)、README 与[条目类型与字段速查](docs/ReferenceFields.md)：取消把 16 个不同主题混在一起的“内容专题”，拆为“装甲与武器系统”“载具与动力系统”“乘员与车内系统”“生涯与经营系统”“地图与视听资源”等系统分组，并把“常见做法”归入“模组基础与规范”；`ReferenceFields` 的全部条目类型改按装甲与板件、主动防护与烟幕、火炮/机枪/弹药、导弹与发射架、车体结构/行走/动力、航空器、生涯科技、乘员外观、视听本地化、地图、API 2 设备与脚本、官方模板 12 类列出，使用边界与关键校验同步按系统拆分。
- 新增并细化[散热、液冷回路与热管理](docs/CoolingThermalManagement.md)（Cooling, Coolant Loops & Thermal Management）：拆解发动机产热/冷却方式（液冷、自然/强制风冷、燃机）与过热阈值；整理 10 种换热芯体、9 种风扇/集成总成、循环泵、冷却管路的参数、计算与质量/风阻/换热公式；说明车体开口与 9 类百叶/盖板、进排风匹配、污染/泥水/积雪修正、风扇增益与传动/电力驱动；给出液冷回路流量、芯体与机油/中冷换热、热平衡和设计器试算/诊断/模板/总成库；补充驾驶面板控制、热信号/残骸余热、战损漏液与检修修理；明确旧版散热器迁移及模组边界（无散热 `type`/字段，数据包不能扩展）。同步接入站点“内容专题”导航、[文档目录](docs/Directory.md)、README、[术语表](docs/Glossary.md)、[常见问题](docs/Faq.md)，并把[动力、传动与机动逻辑](docs/MobilityPowertrain.md#temperature-cooling)旧散热段改为“新热管理网络 + 纯发动机简化模型”双路径说明。
- 更新文档基线到游戏 `0.81.1`，新增[电力、蓄电池与辅助动力](docs/ElectricalPowerSystem.md)（Electrical Power, Batteries & APU）：记录车载直流电网与 7 个电气页签、5 种蓄电池与串并联/损耗、基础发电与 3 种附属发电机、APU、牵引降压电源、低压隔离转换器、负载档案与优先级/启动门槛、电控盒修正、发电占用轴功率与热/燃油/传动联动、设计器/试车/联机控制、`device.power_spec` 校验与默认值、`ctx.power`/`ctx.online` 语义、旧 `power_module` 迁移及 F02 科技位置；同步接入站点“内容专题”导航、[文档目录](docs/Directory.md)、README 与各主题页。
- 更新[游戏更新日志](docs/GameChangelog.md)：新增 `0.81.1` 游戏内容与模组接口变化（直流电网、电池负载、电控盒、UI、轴功率/油耗/热联动、传动油冷移除、科技与音乐、存档旧迁移；模组 API 只新增 `device.power_spec`，`electric` 设备在线判定改为电网分配比例并新增条件字段 `ctx.power`，schema 37、内容签名与联机 `service_power`/`dc` 快照），并在弃用表新增 `power_module`。
- 更新[API 2 与 Lua](docs/Api2.md)、[API 2 实战配方](docs/Api2Recipes.md)与[条目类型与字段速查](docs/ReferenceFields.md)：补充 `device.power_spec` 字段限制/默认值/报错、`ctx` 条件字段 `ctx.power` 及 `enabled`/`online` 语义；`online` 在 `electric` 设备上按所在电网分配 `ratio > 0` 判定；同步更新[常见问题](docs/Faq.md)与[术语表](docs/Glossary.md)的电力问答与术语。
- 更新[动力、传动与机动逻辑](docs/MobilityPowertrain.md)、[武器、装填与火控逻辑](docs/WeaponFireControl.md)、[生涯、科技树与经济](docs/CareerResearchEconomy.md)、[原版 core id 速查](docs/CoreIds.md)、[车辆蓝图与设计码](docs/BlueprintSharing.md)与[加载、安装与生命周期](docs/LoadOrderAndLifecycle.md)：补充基础发电公式与发电负荷耦合、APU 油耗附加、装填/方向机/稳定器/测距仪的电网分配语义、F02 动态挂接新电力型号（`power_module` 不再可研发）、蓝图 `dc`/`power_uid`/`power_stock` 与联机 `dc` 快照。
- 更新[兼容性与版本边界](docs/Compatibility.md)到 `0.81.1`：新增 `0.81.0 → 0.81.1` 迁移速查、旧包升级步骤、`power_module` 弃用与不可逆迁移、schema 37 回退限制、联机签名与电力接口边界；保留 `0.80.0 → 0.81.0` 与 `0.76.0 → 0.80.0` 历史迁移，并同步[AI Agent](docs/AgentSupport.md)相关页面、[游戏包与脚本格式](docs/GamePackageFormat.md)、[手动拆包教程](docs/UnpackManual.md)与 `AGENTS.md` 的当前基线；拆包阈值与既有 `0.81.0` 及更早历史记录保持不变。
- 新增[乘员、车组与战伤救护](docs/CrewStationsCasualtyCare.md)：说明 5 个主岗位与 `hull_gunner` 副职及多职责容量折减、8 种姿态与起身工效、设计期 `fit_range` 距离衰减/`confined` 干涉折减/炮塔空间与弹药架距离、制导武器/机枪/常规炮的乘员站匹配与车组效率公式；整理生命值状态、5 个受伤部位、个人装具防护、伤情累积、失血速率上限与失血下限、岗位部位权重；说明轻型急救包与车组医疗箱的次数/损毁/同舱与跨舱 2.85 m 可达性、生命垂危强制自救、重伤/轻伤空闲自救、互救帮手挑选与包扎完成效果、75 秒休养恢复，以及岗位优先级、4.5~9 秒接替、失能换位/永久接替/3.5 秒换回与战报结算记录；同步接入站点“内容专题”导航、[文档目录](docs/Directory.md)、README 与[常见问题](docs/Faq.md)。
- 新增[员工、军营与医疗](docs/WorkforceCampMedical.md)：说明 9 个员工岗位与开局 6 人编制、聘任/转岗/同岗同班唯一/换班/解聘、日班与夜班覆盖、用餐例外、休假与培训费用/时长/等级日薪、日薪与阵亡排除；整理营区 8 时段与 7 个房间开放时段、结束当前时段/结束今天/等待康复推进、入疗条件与 5 档护理量、三种治疗安排的 55% 分界加速、重伤 72% 触发的永久伤情与岗位限制、辅助装备无规则效果、退役/返聘与阵亡纪念、同行/授勋档案；同步接入站点“内容专题”导航、[文档目录](docs/Directory.md)、README 与[常见问题](docs/Faq.md)。
- 新增[试验、展会、竞赛与自主科研](docs/TrialsExposCompetitionsResearch.md)：说明 7 项基础与 52 项扩展试车任务、试车通过判定与得分公式、试验记录三级同版本键与最佳成绩/首次通过/借用样车/订单试验口径；整理 3 个展会的开放周期与关注效果、6 项设计评选条件、整车产品设计授权、6 项企业竞赛的报名/对手/单败淘汰与轮次结算；列出 18 个自主科研项目、项目增量进度规则与 34 个经营里程碑；同步接入站点“内容专题”导航、[文档目录](docs/Directory.md)、README 与[常见问题](docs/Faq.md)。
- 新增[生涯、科技树与经济](docs/CareerResearchEconomy.md)：说明每日 8 时段、企业 5 级声望门槛与晋升奖励、四种经营规则预设及各项倍率实际作用、6 时代 / 7 分支 / 76 个科技组节点与两层研发（科技组 + 可研发型号）、型号费用换算与固定覆盖价、初始技术档位、`research`/`economy` 模组条目的真实作用边界，以及战斗、试验、产品/改型奖励数值；同步接入站点“内容专题”导航、[文档目录](docs/Directory.md)与 README。
- 扩写[原版 core id 速查](docs/CoreIds.md)的科技节点表：补全 76 个原版 `research` 节点的 id、名称、时代、栏位、研发点/资金基准与组前置，并按 H/P/W/A/D/G/F 七分支分组说明。
- 修正 `economy.order_factor` 说明：它只作用于订单/采购合同里客户支付的金额，不是企业采购支出；同时明确 `research` 模组条目只新增科技树组节点，不生成可研发型号，也不构成模组装备的研发门槛。同步更新[内容条目](docs/Content.md)、[条目类型与字段速查](docs/ReferenceFields.md)与[常见问题](docs/Faq.md)。
- 新增[游戏更新日志](docs/GameChangelog.md)：按版本记录 `0.81.0`、`0.80.0`、`0.76.0`、`0.72.10`、`0.72.7` 的游戏内容变化与模组接口 / API 变化，汇总主要弃用节点及 `0.81.0` 是否仍提供支持；接入站点导航“参考与排错”、[文档目录](docs/Directory.md)与 README。
- 调整可用与弃用内容的表述方式：可用内容改为正常描述，不再加“当前支持/部分支持/仅官方”等状态标签；不可用或弃用内容统一注明弃用时间与 `0.81.0` 是否仍提供支持。同步更新[条目类型与字段速查](docs/ReferenceFields.md)（改为“使用范围速查”）、[动力、传动与机动逻辑](docs/MobilityPowertrain.md)、[武器、装填与火控逻辑](docs/WeaponFireControl.md)、[护甲、复合装甲与附加板](docs/ArmorCompositePlate.md)、[兼容性与版本边界](docs/Compatibility.md)、[视觉、音频与本地内容](docs/VisualsAudioLocale.md)、[内容条目](docs/Content.md)、[常见问题](docs/Faq.md)、[术语表](docs/Glossary.md)、[文档目录](docs/Directory.md)与 README。
- 修复若干页内锚点：为“按 API 分组”“使用范围速查”“全部类型与字段类型”及迁移速查标题补充显式 id，消除构建后 TOC 与页内链接的失效锚点。
- 移除站点导航、侧栏与页脚的外部模组发布页入口，以及 README 中对应的发布仓库链接；发布仓库目录示例改为通用名称，文档站只保留文档仓库、作者与许可信息。
- 将 `0.81.0` 当前支持内容与旧版弃用内容合并进各主题分块：在[条目类型与字段速查](docs/ReferenceFields.md)新增“支持状态速查”（当前支持、编辑器预设、LOCAL、部分支持、仅官方、非模组 type）；在[动力、传动与机动逻辑](docs/MobilityPowertrain.md)补充旧蓝图发动机、旧版四挡/基础传动、旧式变速箱、旧版散热器与经典悬挂/轮型；在[武器、装填与火控逻辑](docs/WeaponFireControl.md)补充旧版自动装弹机与旧版兵工厂弹药兼容；在[护甲、复合装甲与附加板](docs/ArmorCompositePlate.md)补充旧版分层/间隙装甲；在[兼容性与版本边界](docs/Compatibility.md)汇总旧版载具结构（轮罩、固定顶盖观察塔、旧开口）、旧车辆 JSON、旧版早期测试舰船档案、旧生涯存档与已移除的 `drive_shaft`/`power_id`。
- 同步更新[术语表](docs/Glossary.md)“旧版与支持状态”术语、[常见问题](docs/Faq.md)、[文档目录](docs/Directory.md)、[车辆蓝图与设计码](docs/BlueprintSharing.md)、[视觉、音频与本地内容](docs/VisualsAudioLocale.md)与 README，移除独立的旧版总表页面并将入口改回各主题页。
- 新增[动力、传动与机动逻辑](docs/MobilityPowertrain.md)：解析六类发动机族与尺寸/功率/排量/增压公式、多机 0.56 权重与备用机、启动/散热/过热/油耗、油箱容量与续航、五种变速箱与齿比/主减速比/换挡、牵引与爬坡诊断、转向机构、悬挂目录与静沉分析、履带/轮胎与接地压力。
- 更新[术语表](docs/Glossary.md)、[文档目录](docs/Directory.md)、[常见问题](docs/Faq.md)、README 与首页导航，加入“动力与机动”术语与机动逻辑页入口。
- 新增[武器、装填与火控逻辑](docs/WeaponFireControl.md)：解析炮族与口径/倍径限制、5 套线膛母胚与滑膛/榴弹炮固定母胚、穿深/初速/质量/冲量/后坐行程/装填公式、可用弹种与弹道缩放、手动与自动装填、机枪/机炮过热、稳定器与测距仪、散布/后坐/故障文字与平衡调整含义。
- 更新[术语表](docs/Glossary.md)、[文档目录](docs/Directory.md)、[常见问题](docs/Faq.md)、README 与首页导航，加入“武器与火控”术语和武器逻辑页入口。
- 新增[装甲与弹道结算逻辑](docs/ArmorBallistics.md)：解析穿深预算与速度衰减、弹种跳弹/转正参数、单层等效厚度与过匹配、APFSDS/HEAT 倾角修正、HESH 背面剥落、复合层路径与 `shell_mm` 双层外壳、耐久与磨损/开孔、7 种原版反应装甲规则与材料数值表。
- 修正复合装甲 `150 mm` 上限口径：[护甲、复合装甲与附加板](docs/ArmorCompositePlate.md)、[常见做法](docs/Recipes.md)、[完整实战](docs/Walkthrough.md)、[兼容性与版本边界](docs/Compatibility.md)、[常见问题](docs/Faq.md)、README 与示例包统一改为“内容加载校验较宽松，但车间方案必须满足 `2×shell_mm + Σ层厚 ≤150 mm`、每层 `≥2 mm`、`1~12` 层、`shell_mm` 为 `0` 或 `2~32 mm`”；明确 `shell_mm` 会在两侧各生成一层同厚轧制钢并计入总厚，超过 150 mm 的整体结构应使用基础结构装甲（`8~300 mm`）或模块化装甲。
- 更新[术语表](docs/Glossary.md)、[文档目录](docs/Directory.md)、首页导航与站点描述，补充等效厚度、跳弹窗口、转正、过匹配与 `durability` 的真实作用。

## 2027-01-01

- 新增[车辆蓝图与设计码](docs/BlueprintSharing.md)：记录 `.aev`、`AEV1:` 设计码、原始蓝图 PNG 与旧车辆 JSON 的导入导出格式、体积上限、来源署名、模组依赖检查与缺失模组草稿保留规则；同步加入目录、导航、FAQ、调试页与兼容性说明。
- 深化[原版 core id 速查](docs/CoreIds.md)：补齐 `0.81.0` 的发动机、悬挂、APS、导弹、发射架、装饰件、涂装与科技 id 及中文名称；修正原版发射架为 `L01`～`L18`、编号装饰件为 `dec013`～`dec074`，并明确发射架只用于导弹 `allow`/`deny`、`interface` 是接口字符串而非 id。
- 补充 `0.81.0` 原生系统边界：文档记录 5 种原生变速箱、四种底盘预设作用域、原生设计存档版本由 `35` 升至 `36` 的迁移与回退限制，以及原生部件/规则内容签名哈希更新；明确现有 `engine`/`suspension` 条目仍可追加选项，但传动节点、底盘作用域等不能用数据包扩展。
- 更新[加载、安装与生命周期](docs/LoadOrderAndLifecycle.md)的联机说明：内容哈希计算范围不变，联机双方应使用同一游戏版本；同步目录、README 与站点描述。
- 更新文档基线到游戏 `0.81.0`：模组脚本、`fields.json`、官方三包与原版数据文件未变；新增原生动力/传动/行走系统的说明，并明确它们没有新增模组类型或字段。
- 更新游戏包布局说明：`0.81.0` 起使用独立 `ArmorCreation.pck`，`0.80.0` 及更早版本使用内嵌 PCK 的 `ArmorCreation.exe`；同步更新[手动拆包教程](docs/UnpackManual.md)、[游戏包与脚本格式](docs/GamePackageFormat.md)、[常见问题](docs/Faq.md)与拆包工具说明。
- 新增[兼容性与版本边界](docs/Compatibility.md)的 `0.80.0 → 0.81.0` 迁移表与独立 PCK 说明，并保留 `0.76.0 → 0.80.0` 历史迁移。
- 按“客观规则/参考 vs 原理/教程流程”重排 AI Agent 与拆包内容并独立成导航分组“AI Agent 与拆包”：新增[AI Agent 约束与边界](docs/AgentRules.md)、[游戏包与脚本格式](docs/GamePackageFormat.md)、[手动拆包教程](docs/UnpackManual.md)；重写[AI 与拆包查证](docs/AgentUnpack.md)为因果与查证方法、[AI Agent 工作流](docs/AgentWorkflow.md)为纯流程教程、[机器可读入口参考](docs/AgentExports.md)为结构参考、[AI Agent 支持总览](docs/AgentSupport.md)为导航入口。
- 拆分原[打包与发布](docs/ToolsAndRelease.md)为[打包格式与包体规则](docs/PackagingRules.md)（客观规则）与[发布流程与模板](docs/ReleaseWorkflow.md)（流程建议），保留总览入口并同步全站引用。
- 拆分 AI Agent 支持内容为四个页面：总览入口[AI Agent 支持](docs/AgentSupport.md)、[AI Agent 工作流](docs/AgentWorkflow.md)、[机器可读入口](docs/AgentExports.md)与[AI Agent 拆包与查证](docs/AgentUnpack.md)；在总览与拆包页明确说明“模型会猜字段、拆包提供本地事实源、Agent 检索后再生成并经 ModKit/游戏验证”的因果关系，并补充证据源对照表、伪源码读法与失败模式。
- 新增[AI Agent 支持与拆包](docs/AgentSupport.md)页面：说明机器可读入口、AI Agent 模组工作流与任务模板、本地只读拆包原理与边界，并加入 `AGENTS.md` 仓库维护说明、`llms.txt` 与 `llms-full.txt` 构建输出。
- 新增 `Tools/UnpackGame.py`（只读解析 `ArmorCreation.exe` 内嵌 PCK，导出数据与脚本令牌缓冲）与 `Tools/DecodeGameScripts.py`（令牌缓冲解码为伪源码）；同步更新导航、首页入口、文档目录、README 与 FAQ。
- 重新整理站点导航为 6 个逻辑分组（入门与导览、清单与内容规范、内容专题、API 2 与脚本、工具与生命周期、参考与排错），首页索引按分组均衡分栏；新增[文档目录](docs/Directory.md)提供学习路径与按任务索引，将[常见问题](docs/Faq.md)按主题分节，并统一各页导语与文档入口说明。
- 新增[资源与模型规范](docs/AssetsAndResources.md)：汇总资源路径安全、图片/音频/模型白名单、glTF/GLB 内嵌与扩展限制、API 2 模型网格校验、`assets_redirects` 与联机同步边界。
- 核对 `0.80.0` 语音系统源码，重写[视觉、音频与本地内容](docs/VisualsAudioLocale.md)的 `voice` 段落：明确一个 `voice` 条目只替换一个事件（`event` 缺省 `battle_ready`），新增语言 id 含冒号时以原版中文语音包为基础，仅匹配事件改用 `sound`；补充原版 `core:en` 等 patch/replace 覆盖、`ja` 日语声库不走该替换路径、试听行为、LOCAL 联机边界与 92 个有效语音事件清单，并同步接口归档。
- 核对其他模组内容类型：在[内容条目](docs/Content.md)补充数据目录类与载具/航空编辑器预设类的实际作用、字段映射、缺省回退和范围；在[视觉、音频与本地内容](docs/VisualsAudioLocale.md)补充 `theme` 实际影响范围、`audio` 新键行为、`music` 播放列表、`livery` 遮罩规则、`crew_look`/`crew_head` 骨架与岗位回退；同步修正 `ammo` 说明、`part.model` 不生效等源码差异。

- 细化全部文档：补充字段规则、加载顺序、跨包权限、数值口径、校验示例与排错路径。
- 新增[常见做法](docs/Recipes.md)与 `examples/ExampleArmorPack`、`examples/ExampleConfigArmorPack` 示例包。
- 扩充 API 2 权限、条目契约、组件、Lua 运行时、返回值与预算说明。
- 扩充打包发布、诊断入口、报错表、联机矩阵与发布检查清单。
- 新增[完整实战](docs/Walkthrough.md)、[加载、安装与生命周期](docs/LoadOrderAndLifecycle.md)、[地图与布局](docs/MapAuthoring.md)、[视觉、音频与本地内容](docs/VisualsAudioLocale.md)、[术语表](docs/Glossary.md)。
- 文档页与示例内容文件统一为 PascalCase，并按 `0.80.0` 接口规范校对全部示例、字段说明与报错口径。
- 新增 GitHub Pages 文档站点与自动构建发布流程。
- 文档站界面改为维基风格：页面标签、可折叠目录框、分类栏、文档索引面板与响应式侧栏。
- 文档站主题色统一为 `#858177`：顶部色条、徽标、欢迎框顶边、活动导航、页面标签、表格表头、目录框、分类框与索引分组使用主题强调色，并增加站点图标与浏览器 `theme-color`。
- 继续细化文档：补充护甲复合层选材参考与厚度示例、API 2 权限选择与 `ctx` 字段说明、Lua 报错速查、升级影响表、地图最小布局、`assets_redirects` / `template` / 小数厚度示例、诊断文件收集命令与 FAQ 条目。
- 再细化字段与 API 2 文档：[条目类型与字段速查](docs/ReferenceFields.md) 按 `fields.json` 标注全部字段类型并补充关键校验与错误定位；[API 2 与 Lua](docs/Api2.md) 新增设备开发流程、设备脚本模板与持久化计数示例；[常见做法](docs/Recipes.md) 补充 7 个官方模板字段表、`settings` 可调材料、`remove` 下线与 `device.parameters` 示例。
- 扩充[地图与布局](docs/MapAuthoring.md)的本地布局自检脚本、[兼容性与版本边界](docs/Compatibility.md)的 `0.76.0 → 0.80.0` 迁移表与版本支持清单、[调试与常见错误](docs/Debugging.md)的补充错误索引、[术语表](docs/Glossary.md)的分类条目，并扩充[常见问题](docs/Faq.md)与[加载、安装与生命周期](docs/LoadOrderAndLifecycle.md)。
- 文档站新增每页“相关条目”导航框，串联同分组文档。
- 继续扩充规范文档：[mod.json 清单](docs/Manifest.md) 新增官方内置包、配置项错误表与清单校验顺序；[内容条目](docs/Content.md) 新增操作选择指南、跨文件顺序说明与修改/移除引用检查；[视觉、音频与本地内容](docs/VisualsAudioLocale.md) 新增字段速查并明确 `decal`/`fx` 与 `preview` 边界。
- 新增[打包与发布](docs/ToolsAndRelease.md)版本位选择参考、README/CHANGELOG 模板与发布后更新流程；[护甲、复合装甲与附加板](docs/ArmorCompositePlate.md)新增调参记录表与平衡检查。
- 文档页新增“最后修订”日期，构建工作流改为完整拉取 Git 历史以计算每篇文档的修订日期。
- 新增 [API 2 实战配方](docs/Api2Recipes.md)：提供纯数据独立导弹与发射架、旋转测距仪（内置组件 + Lua）、事件定义/广播/接收三套完整示例，并加入导航、README 与 API 2 文档互链。
- 文档与示例通用化：示例包 id 统一为 `example.*` / `other.*` 等通用占位，示例作者改为通用名称，`awa.armor` 只作为真实第三方示例；目录组织、版本位选择、发布说明与检查流程统一改写为建议口径，游戏强制校验规则保持不变。
- 继续梳理文档职责：包体与文件限制集中到打包发布页，`profiles.json` 集中到生命周期页，报错排查集中到调试页；删除重复的错误表、检查清单和示例，把示例中的具体第三方条目名改为通用占位；按 `0.80.0` 接口把 `game_version` 上界等作者建议与游戏强制规则分开表述。
- 对照 `0.80.0` 反编译接口源码继续校对：修正 `display` 与脚本 `text` 的覆盖顺序（脚本 `text` 后提交并覆盖 `display`）；明确复合装甲 `material` 必须写 `core:` 或完整模组材料 id；补充 `device.key` 需 `input` 权限及按键冲突时 HUD 按钮仍可用、自定义组件运行时权限取提供方与宿主包交集、`DeviceAxis` 节点依赖、服务返回值与 `payload`/`args` 的标量表限制、单包仅允许一份 Lua 脚本、整包体检/升级备份与 `optional_dependencies` 实际检查时机，并修正 `diagnostics.json` 中 `scripts`/`kinds` 含义。
- 再次核对 `devices.gd`、`saves.gd`、`battlefield.gd`、`manager.gd`、`db.gd`：修正 `DeviceAxis` 为游戏生成的枢轴节点（模型内不要同名）、明确 `stats` 仅统计带 Lua 的包、活动设备组件按启用的 `device` 定义是否含 `components` 判定联机限制；补充存档恢复按 `^` 语义检查兼容性、`.mod-backup` 与移除缺件时的回退默认值、首次启用脚本包的离线权限确认、直升机 `mod_devices` 数量与坐标范围、地图可省略字段；同时纠正“纯数据包出现 stats/开发者面板条目统计”的旧说法。
