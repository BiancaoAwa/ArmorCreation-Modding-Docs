# 机制界面

本页是《装甲工程师》（ArmorCreation，简称 AC）游戏机制文档的统一入口，对应游戏 `0.81.1`。全部机制页按**系统 → 分类 → 子分类**的树状结构聚合；可折叠系统或分类节点，点击子分类进入对应机制文档。

机制页解释游戏规则与运行逻辑；具体字段、默认值和校验限制查[条目类型与字段速查](ReferenceFields.md)；模组制作步骤、打包与拆包回到[文档目录](Directory.md)的“模组流程”。AI Agent 文档与提示词见 [AI Agent 界面](AgentSupport.md)。

## 快速切换

- [装甲与武器系统](#system-armor)
- [载具与动力系统](#system-vehicle)
- [乘员与车内系统](#system-crew)
- [生涯与经营系统](#system-career)
- [场景与表现系统](#system-scene)

## 装甲与武器系统 {: #system-armor }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>装甲与武器系统</strong><small>3 篇机制文档</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>防护</strong><small>2 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="ArmorCompositePlate.md">护甲、复合装甲与附加板</a><small>`armor`、`composite`、`plate` 的字段、数值口径、选型与示例。</small></li>
<li><span class="mech-tree-leaf">子分类</span><a href="ArmorBallistics.md">装甲与弹道结算逻辑</a><small>穿深预算、等效厚度、转正与跳弹、复合层路径、耐久磨损与反应装甲。</small></li>
</ul>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>火力</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="WeaponFireControl.md">武器、装填与火控逻辑</a><small>炮族与口径倍径、弹种与弹药缩放、装填与自动装填、测距/稳定器、射击判定与后坐散布。</small></li>
</ul>
</details>
</div>
</details>

## 载具与动力系统 {: #system-vehicle }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>载具与动力系统</strong><small>3 篇机制文档</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>行走与传动</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="MobilityPowertrain.md">动力、传动与机动逻辑</a><small>发动机与多机功率、变速箱与主减速比、牵引转向、悬挂与履带接地、油耗与续航。</small></li>
</ul>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热管理</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="CoolingThermalManagement.md">散热、液冷回路与热管理</a><small>发动机产热与冷却方式、芯体/风扇/水泵/管路/百叶、液冷回路、风量与热平衡、环境与战损、热信号。</small></li>
</ul>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车载电力</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="ElectricalPowerSystem.md">电力、蓄电池与辅助动力</a><small>车载直流电网、蓄电池与转换器、发电/APU、负载优先级与降级、`device.power_spec` 与旧供电迁移。</small></li>
</ul>
</details>
</div>
</details>

## 乘员与车内系统 {: #system-crew }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>乘员与车内系统</strong><small>1 篇机制文档</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车组</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="CrewStationsCasualtyCare.md">乘员、车组与战伤救护</a><small>乘员岗位与副职、姿态工效、站位与武器站效率、伤情与失血、急救包、互救与换岗。</small></li>
</ul>
</details>
</div>
</details>

## 生涯与经营系统 {: #system-career }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>生涯与经营系统</strong><small>4 篇机制文档</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>科技与经济</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="CareerResearchEconomy.md">生涯、科技树与经济</a><small>每日时段、企业等级、经营预设、科技树与型号研发费用、`research`/`economy` 边界。</small></li>
</ul>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>生产与市场</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="ProductionContractsMarket.md">生产、合同与市场经营</a><small>样车登记、工位与材料采购、工单、合同验收与交付、公开市场、兵工供货与同行竞争。</small></li>
</ul>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>试验与科研</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="TrialsExposCompetitionsResearch.md">试验、展会、竞赛与自主科研</a><small>试车任务与试验记录、展会与设计评选、企业竞赛、自主科研项目与经营里程碑。</small></li>
</ul>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>人力与医疗</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="WorkforceCampMedical.md">员工、军营与医疗</a><small>员工岗位与班次、聘任/培训/日薪、营区时段与房间、伤情疗养与永久岗位限制、退役返聘。</small></li>
</ul>
</details>
</div>
</details>

## 场景与表现系统 {: #system-scene }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>场景与表现系统</strong><small>3 篇机制文档</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>地图</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="MapAuthoring.md">地图与布局</a><small>`map` 条目、布局 JSON、资源要求、坐标规则与排错。</small></li>
</ul>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>视听与本地化</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="VisualsAudioLocale.md">视觉、音频与本地内容</a><small>`theme`、`audio`、`music`、`voice`、`crew_look`、`crew_head`、`livery` 与 LOCAL。</small></li>
</ul>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>资源管线</strong><small>1 篇</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">子分类</span><a href="AssetsAndResources.md">资源与模型规范</a><small>路径安全、图片/音频、glTF/GLB 限制、`assets_redirects` 与同步边界。</small></li>
</ul>
</details>
</div>
</details>

## 按字段与数值反查机制

- 条目类型、字段限制与关键校验：[条目类型与字段速查](ReferenceFields.md)
- 原版 `core:` id 与可用范围：[原版 core id 速查](CoreIds.md)
- 版本差异、弃用与迁移：[游戏更新日志](GameChangelog.md)、[兼容性与版本边界](Compatibility.md)
- 报错与症状排查：[调试与常见错误](Debugging.md)
