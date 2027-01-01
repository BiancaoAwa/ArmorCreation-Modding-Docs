# 机制界面

本页按系统汇总《装甲工程师》（ArmorCreation，简称 AC）已经公开的机制说明，对应游戏 `0.81.1`。每篇专题只说明**机制的结果、数值口径、接口效果与模组可见行为**，不公开反编译源码、内部函数、脚本文件清单或逐脚本条目；完整反编译产物只在本地保留，用于版本变化核对与差异比较。

- 当前按 10 个系统聚合 **14 篇机制专题**。
- 字段、默认值与校验限制查[条目类型与字段速查](ReferenceFields.md)；模组制作流程见[文档目录](Directory.md)；AI Agent 入口见 [AI Agent 界面](AgentSupport.md)。

## 系统速查

- [1. 装甲与防护](#system-1)（2 篇专题）
- [2. 武器、火控与供弹](#system-2)（1 篇专题）
- [3. 动力、传动与电力](#system-3)（2 篇专题）
- [4. 散热与热管理](#system-4)（1 篇专题）
- [5. 乘员与车内系统](#system-5)（1 篇专题）
- [6. 世界地图与场景](#system-6)（1 篇专题）
- [7. 生涯与企业经营](#system-7)（3 篇专题）
- [8. 营区与人员生活](#system-8)（1 篇专题）
- [9. 音频与语音](#system-9)（1 篇专题）
- [10. 资源与开发工具](#system-10)（1 篇专题）

## 1. 装甲与防护 {: #system-1 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>装甲与防护</strong><small>2 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="ArmorCompositePlate.md">护甲、复合装甲与附加板</a><small>`armor`、`composite`、`plate` 的字段、数值口径、选型与示例。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ArmorBallistics.md">装甲与弹道结算逻辑</a><small>穿深预算、等效厚度、转正与跳弹、复合层路径、耐久磨损与反应装甲。</small></li>
</ul>
</div>
</details>

## 2. 武器、火控与供弹 {: #system-2 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>武器、火控与供弹</strong><small>1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="WeaponFireControl.md">武器、装填与火控逻辑</a><small>炮族与口径倍径上限、弹种表与弹药缩放、装填与自动装填、火控与射击判定。</small></li>
</ul>
</div>
</details>

## 3. 动力、传动与电力 {: #system-3 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>动力、传动与电力</strong><small>2 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="MobilityPowertrain.md">动力、传动与机动逻辑</a><small>动力配置与多机权重、变速箱与主减速比、牵引转向、悬挂与履带接地。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ElectricalPowerSystem.md">电力、蓄电池与辅助动力</a><small>车载直流电网、蓄电池与转换器、发电/APU、负载优先级与降级。</small></li>
</ul>
</div>
</details>

## 4. 散热与热管理 {: #system-4 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>散热与热管理</strong><small>1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CoolingThermalManagement.md">散热、液冷回路与热管理</a><small>发动机产热与冷却、换热芯体/风扇/水泵/管路/百叶、液冷回路与热平衡。</small></li>
</ul>
</div>
</details>

## 5. 乘员与车内系统 {: #system-5 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>乘员与车内系统</strong><small>1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CrewStationsCasualtyCare.md">乘员、车组与战伤救护</a><small>乘员岗位、姿态工效、站位与效率、伤情失血、急救包、自救互救与换岗。</small></li>
</ul>
</div>
</details>

## 6. 世界地图与场景 {: #system-6 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>世界地图与场景</strong><small>1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="MapAuthoring.md">地图与布局</a><small>`map` 条目、布局 JSON、资源要求、坐标规则与排错。</small></li>
</ul>
</div>
</details>

## 7. 生涯与企业经营 {: #system-7 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>生涯与企业经营</strong><small>3 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CareerResearchEconomy.md">生涯、科技树与经济</a><small>每日时段、企业等级、经营规则、科技树与型号研发费用、经济边界。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ProductionContractsMarket.md">生产、合同与市场经营</a><small>样车登记、工厂产线与材料、工单、合同交付结算、公开市场与兵工供货。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="TrialsExposCompetitionsResearch.md">试验、展会、竞赛与自主科研</a><small>试车任务与记录、展会与设计评选、企业竞赛、自主科研与经营里程碑。</small></li>
</ul>
</div>
</details>

## 8. 营区与人员生活 {: #system-8 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>营区与人员生活</strong><small>1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="WorkforceCampMedical.md">员工、军营与医疗</a><small>员工岗位与排班、聘任培训、营区时段与房间、伤情疗养与退役返聘。</small></li>
</ul>
</div>
</details>

## 9. 音频与语音 {: #system-9 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>音频与语音</strong><small>1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="VisualsAudioLocale.md">视觉、音频与本地内容</a><small>`theme`、`audio`、`music`、`voice`、`crew_look`、`crew_head`、`livery` 与 LOCAL。</small></li>
</ul>
</div>
</details>

## 10. 资源与开发工具 {: #system-10 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>资源与开发工具</strong><small>1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="AssetsAndResources.md">资源与模型规范</a><small>路径安全、图片、音频、glTF/GLB 限制、`assets_redirects` 与同步。</small></li>
</ul>
</div>
</details>
