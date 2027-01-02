# 机制界面

本页按系统汇总《装甲工程师》（ArmorCreation，简称 AC）的机制分类与专题入口，对应游戏 `0.84.0`。当前共 **30 个系统**、**165 个细分机制**与 **14 篇机制专题**。

本页与各细分机制只说明**机制结果、数值口径、接口效果与模组可见行为**，不公开反编译源码、内部函数、内部调用链、脚本路径或逐脚本条目；完整反编译产物只在本地保留，用于版本变化核对与差异比较。本页已按 `0.84.0` 汇总全部细分机制的机制结果，后续版本按实际变更脚本逐项核对后回填。

- 字段、默认值与校验限制查[条目类型与字段速查](ReferenceFields.md)；模组制作流程见[文档目录](Directory.md)；AI Agent 入口见 [AI Agent 界面](AgentSupport.md)。

## 系统速查

- [1. 军械库与枪械工坊](#system-1)（3 个分类 · 4 个细分机制）
- [2. 装甲与防护](#system-2)（3 个分类 · 4 个细分机制 · 2 篇专题）
- [3. 车体结构、模型与附件](#system-3)（4 个分类 · 8 个细分机制）
- [4. 武器、火控与供弹](#system-4)（5 个分类 · 10 个细分机制 · 1 篇专题）
- [5. 动力、传动与电力](#system-5)（4 个分类 · 6 个细分机制 · 2 篇专题）
- [6. 行走与悬挂](#system-6)（3 个分类 · 5 个细分机制）
- [7. 散热与热管理](#system-7)（3 个分类 · 3 个细分机制 · 1 篇专题）
- [8. 乘员与车内系统](#system-8)（3 个分类 · 5 个细分机制 · 1 篇专题）
- [9. 载具模拟、损伤与平衡](#system-9)（2 个分类 · 3 个细分机制）
- [10. 载具设计工作台](#system-10)（5 个分类 · 11 个细分机制）
- [11. 工程分析与 Pro 建模](#system-11)（2 个分类 · 5 个细分机制）
- [12. 蓝图分享与工坊仓储](#system-12)（2 个分类 · 4 个细分机制）
- [13. 航空系统](#system-13)（4 个分类 · 8 个细分机制）
- [14. 舰船与港口](#system-14)（2 个分类 · 4 个细分机制）
- [15. 战斗与战术](#system-15)（3 个分类 · 7 个细分机制）
- [16. 试验场与测试设备](#system-16)（3 个分类 · 7 个细分机制）
- [17. 天气、气候与植被](#system-17)（2 个分类 · 4 个细分机制）
- [18. 战斗特效与弹道表现](#system-18)（3 个分类 · 6 个细分机制）
- [19. 世界地图与场景](#system-19)（2 个分类 · 9 个细分机制 · 1 篇专题）
- [20. 生涯与企业经营](#system-20)（3 个分类 · 6 个细分机制 · 3 篇专题）
- [21. 营区与人员生活](#system-21)（2 个分类 · 5 个细分机制 · 1 篇专题）
- [22. 乘员装备与野战](#system-22)（2 个分类 · 5 个细分机制）
- [23. 展会与展示空间](#system-23)（3 个分类 · 6 个细分机制）
- [24. 音频与语音](#system-24)（3 个分类 · 6 个细分机制 · 1 篇专题）
- [25. 界面与平台](#system-25)（3 个分类 · 7 个细分机制）
- [26. 网络与联机](#system-26)（3 个分类 · 5 个细分机制）
- [27. 模组与数据扩展](#system-27)（3 个分类 · 5 个细分机制）
- [28. 性能优化](#system-28)（2 个分类 · 4 个细分机制）
- [29. 资源与开发工具](#system-29)（2 个分类 · 2 个细分机制 · 1 篇专题）
- [30. 游戏入口与主控](#system-30)（1 个分类 · 1 个细分机制）

## 1. 军械库与枪械工坊 {: #system-1 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>军械库与枪械工坊</strong><small>3 个分类 · 4 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>枪械设计与装配</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>枪械工作台</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">枪械工坊按基础类别、产品规格、机械演示、炮管与膛线、附件与专业编辑、产品标识、性能取向和弹药兼容组织界面；支持官方只读、草稿与定型状态、撤销重做、复制改型、保存草稿、产品对比、基准恢复、装车预览、全屏与慢速演示。工坊将炮族分为线膛炮、滑膛炮、榴弹炮与机炮，按族限制口径、倍径、装药与膛压范围；性能包络为质量 0.82~1.32、穿深 0.88~1.08、初速 0.90~1.06、装填 0.88~1.20、射击间隔 0.88~1.20、散布 0.72~1.35、操控 0.82~1.22，组合上限为穿深 1.15、初速 1.12、伤害 1.16。轻量型使炮组质量 -10%、后坐冲量 +11%、散布 +15%；灵活型俯仰响应 +15%、后坐行程 -18%、冲量 +7% 且装填/散热恢复变慢；稳定型散布 -18%、冲量 -15%、散热 +16%，但质量 +15%、行程 +16%。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>供弹与枪管工具</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>供弹工作台</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">供弹工作台把整机、转运局部、纵剖、跟随单发、自由观察与实车内构合并为同一演示界面，支持单轮、连续、暂停继续、逐阶段与重置；可设置期望弹位、待发弹、左右弹鼓、取弹顺序、备用弹、层弹架、转运机构（默认、关节机械臂、直线导轨）、驱动（标准、高速伺服、低速重载）与推杆（标准、双级）。循环状态含补充、就绪、装填、退弹与暂停补弹，并模拟断电暂停、隔离门卡滞、左右鼓驱动失效、共用转运卡滞、装填手离岗/失能、炮闩失效、炮塔脱离和当前弹种耗尽；人工接管可绕过故障继续装填。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>枪管与部件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">炮管与部件工具覆盖炮管、炮口、炮闩、炮尾外壳、后坐装置外观、抽烟装置、热护套、辅助设备与供弹组件；支持身管轮廓分段、表面粗糙度、膛线样式（标准 12 槽、宽槽 8 槽、密纹 18 槽、细纹 24 槽、光滑内膛等）、内壁磨损与积碳。附属件仅作外观和部件装配，不增加防护或质量；可设为随炮管后坐或固定摇架，并调整轴向位置、旋转、尺寸、镜像和炮口/炮尾装配关系。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>展示与试射</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>产品与规格</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹药产品由弹药族、发射配置、弹种组件材质、装药、任务、调校、引信、外观和装填组合定义。发射配置分标准、低负荷（质量与单发性能下调、散布略增）和高负荷（单发性能上调、质量/间隔/散布增加）；调校含快装、稳定、重效和节奏型，分别改变装填、散布、单发效果与机炮连射节奏。工坊装载驱动值使初速按 1+驱动×0.00045 缩放；战斗部调节对破片/爆炸类按幂次、对普通弹种按各自系数缩放（APHE 0.12、HE 0.16、HEAT 0.10、HESH 0.13）。规格表按 0.5/1/2/3 秒和 15° 射角采样弹道，输出初速、单发质量、伤害、射速、散布、弹体尺寸、穿深（HEAT 为聚能穿深，HESH 为剥落判定基准）以及爆炸威力、半径和射击间隔。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 2. 装甲与防护 {: #system-2 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>装甲与防护</strong><small>3 个分类 · 4 个细分机制 · 2 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="ArmorCompositePlate.md">护甲、复合装甲与附加板</a><small>`armor`、`composite`、`plate` 的字段、数值口径、选型与示例。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ArmorBallistics.md">装甲与弹道结算逻辑</a><small>穿深预算、等效厚度、转正与跳弹、复合层路径、耐久磨损与反应装甲。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>装甲材料与结构</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>装甲板与材料</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">附加防护以模块化装甲为核心，单车最多安装 48 项模块化装甲件，提供 12 种母胚（M01 至 M12），覆盖不同厚度、倾角、覆盖范围与安装面；单件可按装甲板/复合层/外挂裙板/间隙结构组合，支持单块或整侧替换、镜像、分组与装配冲突检查。系统中还包含 6 类全长侧裙、3 个覆盖区段、4 种材料、5 套装甲板预设和可调复合层/间隙/固定方式；外挂裙甲单板宽上限约 7.1 米、全长上限约 16 米，全长裙板可覆盖行走机构并改变侧面防护与质量。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>碰撞与磨损</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车辆装甲命中/磨损几何按结构单元、模块化装甲件、炮塔/上塔壳与间隙层分段；车体接触碰撞使用由装甲采样点生成的轻量凸包代理：采样点不超过 44 时直接取凸包，超过时沿 26 个极值方向（6 轴向、12 边向、8 对角）抽点；任一边低于 0.015 m 时退化为最小边长 0.025 m 的盒体。0.84.0 起代理预算细分：车体主壳最多 48 点、侧裙最多 32 点、炮塔最多 44 点、摇摆炮塔上塔壳最多 36 点；主炮另加“炮管护卫”包络盒，仅覆盖炮管长度约 22%~86% 段，截面宽度为 2×口径×0.00072 并限制在 0.064~0.176 m，随炮管锚点与俯仰同步，炮管受损后失效。接触代理不影响原装甲厚度、命中与损伤结算。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>反应装甲</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>反应装甲组件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">反应装甲布局有单块、四联组、板式侧挂、书包式侧挂与〈型；型号含 Kontakt-1（7.4 kg，破甲减伤 57%）、Kontakt-5（18 kg，破甲 65%、APFSDS 21%、APDS 19%、AP 13%）、Relikt（28.5 kg，破甲 73%、APFSDS 36%、APDS 32%、AP 23%、HESH 42%）、ARAT I（15.8 kg，破甲 61%）、ARAT II（21.6 kg，破甲 68%、APFSDS 17%、APDS 15%、AP 10%）、利刃（18.9 kg，破甲 63%、APFSDS 25%、APDS 21%、AP 15%）和反应5（24.2 kg，破甲 70%、APFSDS 29%、APDS 25%、AP 18%）。最小背衬 25 mm，侧挂范围约 0.1×0.06~8.5×3.9 m；状态含完好、轻损、重损、结构失效未爆、已触发、脱落，触发来源含直击起爆、直接冲击起爆、连带、范围、爆压与破片，并会出现承载件带落、挂架断裂和外壳受击。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>主动防护系统</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>APS 目录与系统</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">APS 部件分外部感应设备、外部防御模块和车内电子设备三类，系统含鸫 Drozd（早期扇区式硬杀伤）、竞技场 Arena（塔顶全向雷达+多联装拦截弹）与战利品 Trophy（四面平板相控阵+旋转自动装填拦截炮塔），每套提供标准套装预设；全车最多 24 个部件，安装位置需满足挂点、朝向、遮挡与供电条件，并通过部件/蓄电池（含 APU）与发动机资格检查。运行状态含关闭、开启、待机、恢复中、库存耗尽、供电不足、模块损坏与配置不完整；传感器、控制盒与发射器分别取电，无供电时先判低电而非损坏。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 3. 车体结构、模型与附件 {: #system-3 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>车体结构、模型与附件</strong><small>4 个分类 · 8 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>结构与装配</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>附加结构</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">附加结构最多 32 项，承载到车体、炮塔、随动炮架或随动炮管；结构形式有标准方块、楔形斜块、八角塔座与横置圆桶，厚度 4~300 mm、单轴 0.08~4.5 m、最大斜面 62°、收分上限 0.72、偏移上限 1.2。结构可设为附加装甲或油箱，油箱按 900 L/m³ 换算容积；通过自由结构/Pro 操作支持插点、分割、倒角、开孔、镜像和装甲面重建，校验自交、镜像重叠、开放边、顶点上限、板厚/材质一致性、最小面积及与舱门/观察装置的占用冲突。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>附件树与吸附</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">附件树以车体、炮塔、摇摆上塔、炮盾、舱门、侧裙、外挂装甲、模块化装甲等为节点，最大深度 24，支持自动/手动/迁移/自由四种来源和螺栓、焊接、挂架、支架四种紧固方式；螺栓连接在局部受创后可由剩余螺栓维持偏斜悬挂并二次断裂，焊接刚性强但过载时整块脆断，挂架最轻且易松脱摆动，支架可跨间隙固定到主甲。吸附按直接点中、外层真实接触、支撑引用一致、紧贴/近邻/大间隙跨接等规则选择父级，旧版附件推断距离约 0.16 m，并检查活动坐标系冲突。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>总体设计</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">总体设计以统一设计树管理车体、炮塔（含摇摆上/下塔）、炮架/炮管、基础装甲、附加结构、模块化装甲、附加板、复合装甲、反应装甲、外挂裙甲、舱门、车窗、内部隔板/衬层、动力、传动、行走、武器、供弹、火控、热管理、照明、APS 与乘员组。支持轻/中/重型与自由建造角色模板，武器控制区分独立控制、瞄准联动、开火联动，乘员岗位含驾驶员、炮手、装填手、车长、通讯员与车体机枪手；设计输出编译快照、蓝图缓存、样车目录和草稿/定型状态，编译时校验结构完整性与开放边。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>外部附件与装饰</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>附件与装饰</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车外附件与装饰分经典、二战、冷战、现代、维修工具、战场伪装、个性化物资七组，包含无线电天线、备用履带、圆木、拖缆、帆布卷、背包、木箱、金属工具箱、备用负重轮、工兵工具、外挂油桶、伪装网、烟幕发射器、光学/激光测距仪及多型二战瞄具等；还提供多种排气外观。装饰件仅影响外观、质量与安装关系，不具备装甲防护。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>外观与内部</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>涂装</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">涂装目录分英、美、苏/俄、德、C系、法六系，覆盖二战早期至现代七个时代，区分出厂风格、制式复刻与战区外观复刻，提供出厂、轻度使用、长期服役、战场老兵四级磨损；磨损通道含褪色、掉漆、局部锈蚀、积灰和基础污渍。含 72 项预设涂装与 17 项底纹，支持涂装色/徽标继承、窗体/部件材质绘制、保存与套用。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车内布置</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车内布置把舱室分为驾驶舱、战斗舱、动力舱、传动舱、弹药舱、燃油舱、电子设备舱与自定义区域，可放置 8 类隔板（普通钢、加强筋钢、平面装甲、异形装甲、防火、圆形舱门、矩形舱门、设备通孔）和 6 类衬层（基础织物、复合纤维、现代模块化、柔性曲面、拼接板式、带固定扣织物）。布局以 0.003 m 占用容差检查舱门/观察装置重叠、支承面越界与相邻冲突；门窗净尺寸约 451~1164 × 451~1213 mm。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模型与资源</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>模型与几何</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模型层把设计编译为车体/炮塔壳体、装甲板、复合层、外挂裙甲、内部设备和附件网格，统一使用材质与表面处理缓存（材质缓存上限 384、表面处理缓存上限 96）；按设计签名复用几何、网格与实例，输出涂装、装饰、窗体、内部设备和战斗内构的渲染批次。0.84.0 起战斗内按宿主（车体、各炮塔与摇摆上塔壳）把装甲板、复合层、外挂、裙甲、附加结构与舱盖等合并为宿主装甲批；剖切、炮塔分离或受损时临时拆批，约 0.25 秒后重新合批；战斗场景仅主要对象（车体壳、炮塔壳、宿主装甲批、炮管批、履带/负重轮/远距轮与远距裙甲）保留投影，其余小硬件关闭阴影。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>资源与批次</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模型与视觉合批按载具、场景与距离分层：同材质涂装件合并为顶点色批次；无贴图、无法线/粗糙金属贴图且无自发光的顶点色件，按金属度三档（阈值 0.2/0.62，代表值 0.05/0.4/0.82）与粗糙度三档（阈值 0.42/0.72，代表值 0.28/0.56/0.86）折叠为共享材质；支持从静态根节点收集子树参与合批（如宿主装甲批）；源件少于 6 个且（少于 3 个或估算顶点少于 600）时保持原状，大尺寸单面件、多边蒙皮件、透明与特殊涂装继续走独立路径。远距车轮改用低边圆盘轮廓，远距侧裙按材质合为独立批次，车组乘员按骨骼姿态签名缓存烘焙结果（最多 64 条），工坊/试车/展厅的静态场景按材质模板批量提交；合并保留阴影、透明与特殊涂装例外，低端/压力状态可回退为未合批路径。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 4. 武器、火控与供弹 {: #system-4 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>武器、火控与供弹</strong><small>5 个分类 · 10 个细分机制 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="WeaponFireControl.md">武器、装填与火控逻辑</a><small>炮族与口径倍径上限、弹种表与弹药缩放、装填与自动装填、火控与射击判定。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>主炮与炮塔</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>炮塔与炮盾</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">炮塔操纵与吊篮系统负责炮圈/座圈、吊篮形态和回转驱动：座圈有 9 种外观（经典、简约、传统、重型、标准、低矮、紧凑、包覆、模块化），吊篮有 8 类（简易平台、开放框架、轻型/加强圆筒全吊篮、弧形半开放、紧凑平台、局部框架、设备框架）。不同外观改动质量倍率、回转速度与耐久；驱动分电动、液压、手动等模型并可按炮塔重量与回转阻力计算所需功率，界面显示方位、回转速度、驱动负载、质量与耐久。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>炮膛与炮管</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">火炮循环与炮管呈现围绕闭闩、装填、开闩、击发、膛内、退壳、离膛等状态组织，炮管由身管、炮口、炮闩、后坐、抽烟、热护套和辅助设备组成；支持身管分段、轮廓、粗糙度、膛线、磨损与积碳，后坐行程/复进与热状态参与循环。炮口/炮尾/抽烟装置既可换外观也会影响热与装填表现。自定义火炮可切换是否跟随整车迷彩，关闭跟随后炮管、炮闩与后坐等部件保留兵工厂涂装，炮管外壳与内膛材质可分别呈现；外壳为独立表面，可叠加整车涂装、受热变色、烧蚀与积雪外观。0.84.0 起战斗内构关闭且无剖切/开闩时（无开顶乘员舱、无开顶炮塔），隐藏膛内弹、药筒、炮闩、膛环等内件，把可见炮管外壳件合并为不投影的炮管批次；开闩、装填、退壳或剖切时立即恢复内件与独立外壳呈现。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>自动炮与机枪</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>自动炮</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">自动炮支持单联、双联、四联与转轮式四种布局，安装形式含传统内置、单侧外置、双侧外置、顶部、独立武器座、集中多联装与转轮座；供弹分弹匣、弹链、弹夹，默认容量 12，射击模式含同时、交替、仅左、仅右。供弹座有德/美/英/苏四型，口径 20~60 mm、倍径 30~80，弹药限于 AP、HE、APDS、AP_TRACER，转轮炮管数 3/4/6/7，支持防盾与炮口外观替换。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>机枪</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">机枪支持车顶旋转架、车体球形座、火炮同轴座与自由支架四种安装，使用普通弹、穿甲弹、曳光弹三类弹种，弹链容量 120 发，可由炮手、车长、通讯员、驾驶员或装填手操作；提供多种二战/冷战/现代枪型外观，安装需匹配挂点与操作岗位。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>供弹系统</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>供弹机构</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">供弹机构由待发弹、左右弹鼓/弹仓、取弹顺序、备用弹、层弹架、转运机构、驱动与推杆组成，运行状态分补充、就绪、装填、退弹、暂停补弹。可模拟炮闩失效、炮塔脱离、装填手离岗/失能、共用转运卡滞、断电暂停、隔离门卡滞、左右鼓驱动失效和当前弹种耗尽；支持人工接管并记录卡滞/驱动/隔离门故障。供弹和待发位按火炮/兵工厂产品允许弹种匹配制导弹架与导弹，不兼容的导弹架不参与补弹或装填，已存的不兼容导弹保留但标红提示改配；故障提示可区分待发位已满与驱动失效。炮塔泄压板需同时启用泄压板选项并具备可用的弹药机构节点，否则不能安装；泄压板提供最多 3×3 个喷口，每个喷口沿 8 个方向检查 3.4 m 通道，被装甲或设备封住会标错并阻止保存，可用喷口不足 1 个即失效；有效喷口占满 9 个时泄压效率上限约 85%，隔离门开启时有效覆盖按 72% 计。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>弹药与发射</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>弹药与战斗部</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹药种类含 AP、APCBC、APCR、APHE、APDS、APFSDS、HE、HEAT、HESH、SMOKE、AP_TRACER，可分组装填并兼容同族火炮/同口径；弹药架外形约 0.66×0.56×0.67 m，单轴可调 0.18~1.8 m，单车载弹上限 120 发。战斗部含普通聚能、串联聚能与高爆破片/榴弹，分别决定穿深、爆炸、破片、爆压、燃烧和抛壳后效，并支持自定义弹种引用。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>抛壳系统</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">抛壳系统最多 32 个抛壳口，可挂接车体、炮塔、模块化装甲、附加结构并自动适配武器口径；抛壳口与武器关联后，开口尺寸会按口径下限自动调整或保留自定义尺寸，解除关联后仅作静态外观。未关联武器会提示无外部抛壳，但武器仍可正常使用；发射时按炮膛循环抛出弹壳/药筒并生成废壳或烟雾。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>火控与观瞄</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>火控与瞄具</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">火控含方位稳定器与高低稳定器，测距设备含光学测距仪与激光测距仪；瞄具提供昼间、夜视与热像三种模式（昼间 6 型、夜视 3 型、热像 3 型），倍率缩放范围 0.55~1.65，各模式有视场/倍率限制。火控支持直射/曲射、激光测距、弹道补偿、提前量与瞄准解算，并受炮种/弹药兼容、瞄具损坏与乘员岗位影响。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>制导武器</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">制导武器按手动控制、瞄准跟随与红外制导三种模式分类，包含炮射导弹、手动导弹、瞄准跟随导弹和红外制导四组，按早期/冷战/现代分阶段，具备 M01~M20 等具体弹型与 SS.11、红箭-9、红箭-12、毒刺、西北风等代表；可挂到坦克炮管/发射架或直升机挂点，使用 opt02/03/04/05、nv01/03、th01/02 等瞄具制导。红外弹需锁定热源，否则提示无法发射；控制模式决定飞行修正、尾迹与命中方式。制导导弹与炮射导弹需符合当前火炮/兵工厂产品的允许弹种，弹药选择器只列出兼容导弹，不兼容的已装导弹会提示改配导弹架并拒绝供弹/发射。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>烟幕释放</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">烟幕发射器最多 16 管、单组最多 12 管，单发弹重 0.58 kg，烟云寿命约 60 秒、半径约 6.4 米；布局含并排双箍、紧凑簇式、扇形展开、快速烟幕箱、自由排列、早期支座，排列含单排/双排/上下错列/逐管自定义，发射组可按安装位置/左组/右组/指定组划分，模式含左右同时、左右交替、单组、齐射、分批和自定义顺序。烟幕类型含持续发烟、快速爆散、多光谱与复合成幕，调校含均衡、宽幅覆盖与延长留烟；另可由发动机主动排烟口开启/关闭，发射受岗位、已装弹管和控制编排限制；本版还要求对应发射器供电比例大于 0，每次发射会触发该设备供电负载。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 5. 动力、传动与电力 {: #system-5 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>动力、传动与电力</strong><small>4 个分类 · 6 个细分机制 · 2 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="MobilityPowertrain.md">动力、传动与机动逻辑</a><small>动力配置与多机权重、变速箱与主减速比、牵引转向、悬挂与履带接地。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ElectricalPowerSystem.md">电力、蓄电池与辅助动力</a><small>车载直流电网、蓄电池与转换器、发电/APU、负载优先级与降级。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>动力总成</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>发动机与排气</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">发动机涵盖直列汽油、V 型汽油/柴油、星型汽油、直列汽柴油与燃气轮机；气缸数直列 3/4/5/6/8、V 型 4/6/8/10/12/16、星型 5/7/9。规格有紧凑/标准/加大（体积 ×0.84/1.0/1.19）、经济/标准/高输出（功率 ×0.78/1.0/1.27）、排量小/中/大（×0.84/1.0/1.19），进气分自然吸气、机械/单涡轮增压、双涡轮中冷增压；排气可配多种外观并产生热、烟与音效。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>传动系统</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>传动总装与方案</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">传动总装为模块化传动网络，由动力合流器、分动箱、双流转向器、桥组离合、桥差速器、终传动、牵引发电机/控制器/电机、中间支承、转向齿轮箱与可控离合器 12 类有效节点构成；差速器分开放、限滑、锁止、自动锁止，连接形式含主传动轴、半轴、动力电缆和直接法兰；历史独立油冷器与冷却管仅保留外观、不参与模拟。传动页分连接检查与动力路径、接口与轴段、组合机构、本地总成预设、牵引与换挡曲线 5 页签，提供自动选型与一键配置（传统机械、自动、重型液力机械、横置一体化传动、独立侧置传动 5 种整箱；合流分配、独立支路、基础柴电 3 方案），支持空挡滑行、全桥差速锁、高低范围（低速档最终传动比 ×1.85）、桥组离合/可控离合器/牵引电机通断，显示每端接通功率及质量、体积、效率损失与预计车速；可保存/应用/删除本地总成预设（含当前箱体，旧件不可存），并举升悬空试转：可熄火/发动、制动、差速锁、切换挡位、输入油门/转向、闭壳/拆壳/分解、仅机械/显示动力、单箱近看与模拟断路。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>传动部件与适配</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">传动装配按动力路径校验：发动机/变速箱须固定于车体（活动炮塔内不可作固定动力），每个驱动端需形成有效动力路径；校验接口与连接形式（主传动轴、半轴、动力电缆、直接法兰），直接法兰间距超过 0.075 m 或轴线偏转即报错；电缆仅用于发电机/控制器/电机，牵引链须按发电机→控制器→电机顺序，多源输入须经合流器，发动机/发电机/离合器/中间支承/转向箱接口复用须经分动箱，主传动轴过长需中间支承、急折角需转向箱、穿装甲需走开口或终传动支座，并检查悬架极限姿态、吊篮回转区、轴段与护罩干涉，支路齿比不同提示直线偏航。状态分完整可用、可用但有极限姿态风险、存在装配阻断、部分可用、完全断路；自动选型会尝试其它已研发箱体，仍不能覆盖全部驱动端则拒绝应用。箱体可调宽高长 0.22~1.65 m、额定负荷 0.65~1.6×、接口横移 ±0.4 m、3 种壳涂装、输入反向、支脚与锁定型号，并可将齿比/换挡/离合/终传设置同步到其它未锁定箱体。路径功率受箱体基值（580/940/1800/1580/880 kW ×额定倍率×质量修正）、轴径（约 d²×245 kW，动力电缆 d²×550 kW）与部件限值约束；部件损坏按健康度降扭或脱开，终传动/差速器严重受损会卡滞。本版不再校验油冷需求，历史油冷器与冷却管仅作外观提示。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车载电网</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>电网与系统</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车载电网含发电、储电、配电和用电管理，输入/输出效率约 0.94/0.95；电池组要求同规格分组、串联缺块或电压不符会报错，支持隔离单元与重组，欠压时经转换器按约 0.91 效率输出。发电设备含发动机基础发电、附属发电机、APU 与牵引降压电源：发动机基础发电额定约 0.55~16 kW，按发动机功率、缸数与机型系数（约 0.83~1.48，旧机型 ×0.8）估算，输出随转速由怠速约 39% 升至红线 82% 满发，取用上限约发动机功率的 25%（效率约 0.81），从发动机轴取用的功率按比例降低发动机扭矩与功率输出；附属发电机同样按转速曲线出力；APU 约 6 kW，可在电量低于 20% 自动启动、高于 80% 自动停机并消耗燃油。运行状态含基础发电、已隔离、燃油耗尽、APU 停机、停机、缺少牵引发电机；设备按 0~4 级优先级（0 最高）和最低供电比分配，供电恢复有约 0.35 秒稳定等待，可显示功率不足、降功率、等待供电稳定、分区保护切断、亏电剩余分钟与回充功率；次要负载开关会切断 3~4 级辅助/次要设备，断电会影响炮塔、APS、灯光、仪表、稳定器、装填、热管理、烟幕发射与模组设备；两端电台建立通信时触发对应电台负载，车窗/雨刷、受电舱门、APS 与烟幕发射器按各自供电比例判可用。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>电源与部件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">电源部件含 5 类蓄电池（早期铅板、标准野战、大容量重型、紧凑密封、现代模块化，容量约 0.48~3.2 kWh、持续输出约 1.2~8.5 kW、每块约 3 秒峰值放电）、3 档附属发电机（约 3/8/18 kW）、辅助动力单元（约 6 kW）、牵引降压电源（约 12.5 kW）与低压隔离转换器；电压支持 12/24/48 V，具有容量、充放电功率、质量与接口限制，电池组需同规格成串并支持机架编组、拆分与预设保存。旧供电模块保留为历史存量，仅维持原有用电关系且不能新增或复制，保存后退役。电源管理改装件含充电调节箱（发动机供电时充电上限 +50%，受电池额定值限制）、备用配电箱（负载约 -10%，该分区配电箱损坏时切断同分区 3~4 级负载）、观瞄/执行机构/照明控制盒（对应负载约 -12%/-15%/-45%）；另有 3 级电台（约 0.12/0.17/0.22 kW，保留 3/5/8 条队伍通报）、驾驶/车长/队务终端与装饰线束。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>照明与信号</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>灯光与照明</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车灯与照明最多 64 个灯具、16 个照明组，类型含圆形/方形前照灯、尾灯、大型探照灯、小型射灯、LED 灯组与防空灯，分二战/冷战/现代风格；状态含已关闭、开启中、供电不可用、已损坏，尾灯有手动及自动行车/制动/倒车/制动+倒车模式。灯具受电网逐灯供电、开关分组、损坏与舱门/战斗状态控制；每灯可设配电分区、优先级与启用状态，断电时显示供电不可用，并影响夜间可视距离。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 6. 行走与悬挂 {: #system-6 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>行走与悬挂</strong><small>3 个分类 · 5 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车架与悬挂</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车架套件与挂点</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车架套件与挂点由左右侧成对轮位/负重轮位、轮组（传力、转向、制动）、履带与悬挂挂点组成；轮组缺件、轮位被占位或阻挡、履带接口不匹配、左右轮数不一致会阻止装配。0.84.0 起调整轮位时会重新把该轮位和车体装甲贴附点投到车体装甲外表面，并同步移动对应悬挂艺术件，避免修形后轮位悬空或埋入装甲。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>悬挂组件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">悬挂类型含扭杆、弹簧转向架、板簧、克里斯蒂、双横臂/液气独立等，按二战/冷战/现代分代；行程、弹簧、阻尼调校范围均为 0.35~2.5 倍，姿态有标准、升高、降低、前倾、后倾五种。支持静态载荷分配、轴荷/轮荷、接地与侧倾/俯仰分析；悬挂受损或失效会改变车高、接地与行驶稳定性。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>履带与车轮</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>履带系统</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">履带由名义长度、履带板长、板宽、销齿与左右带齿参数生成；履带板数按最大 16、名义长度除以履板长四舍五入计；单侧最多 32 块可见履带板，其余折叠为简化段。履带松弛度会影响实际履板数：过松或过紧按名义长度比例增减板数，并以配对负重轮的中心距重新排列接地段；负重轮成对绑定会镜像左右间距与前后位置，调整一侧即同步另一侧。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车轮与布局</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">轮式与半履带布局最多 6 轴，轮胎含公路军用、全地形军用、重型越野等类型，轮毂有冲压、分体螺栓、加强三种，转向分固定、随前轴同向、反相转向；车轮半径 0.22~0.82 m、宽度 0.14~0.65 m、轮毂 0.38~0.82 m，轴位约 -6~6 m、高度 -2~1 m、轮距 0.9~5.8 m，悬挂类型 0~2。支持多轴布置与接地/滑移/陷车计算。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>行驶与接地</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>行驶运动</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">行驶模型以 9.81 m/s² 重力计算接地与支撑，近似水平法线阈值 0.999，支撑荷重上限 4.5 倍，冲击区 0.12、冲击上限 0.3、冲击速率 2.4、压缩/回弹阻尼系数 0.8/1.2，轮胎穿刺系数约 0.34。综合功率、传动、悬挂、履带/轮胎与地面接触计算直线/转向、滑移/侧滑、爬坡/越障、俯仰/侧倾与推进效率；土路、草地、泥地、雪地和铺装分别改变附着力、滚动阻力、扬尘与印痕。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 7. 散热与热管理 {: #system-7 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>散热与热管理</strong><small>3 个分类 · 3 个细分机制 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CoolingThermalManagement.md">散热、液冷回路与热管理</a><small>发动机产热与冷却、换热芯体/风扇/水泵/管路/百叶、液冷回路与热平衡。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热网络与求解</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>热网络与方案</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">热网络由换热芯体、风扇、循环泵与管路四类部件构成，芯体有 10 种预设（紧凑单排、大型平置、重型深层、分体双芯、细长侧装、双联并联、超厚重型、环形涡壳、机油散热、增压中冷），冷却模式含液冷、自然风冷、强制风冷和燃机进排，接口有正/背/右/左/顶五面，百叶有 9 型（空孔、防弹栅栏、固定/活动防弹百叶、重型防弹百叶、防雨防尘百叶、重型防护百叶、翻盖检修百叶、平齐装甲检修盖）。热方案可自动补齐泵与双管形成闭环（槽位不足时提示），并显示部件温度、输出百分比、有效风量、功耗、回路液量与泵/风扇转速；可用电源判定包含发动机、APU 与各类蓄电池，电动循环泵或电动冷却风扇缺可用电源时会提示切为机械驱动。0.84.0 起热/冷端口带版本标记：读取未标记新版端口的旧设计时，液冷芯体/集成总成与液冷模式发动机的旧左右端口各翻转一次，并写入第 2 版标记，之后保存读回不再翻转。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热系统硬件</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>散热硬件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">散热硬件含芯体、风扇、泵、管路与百叶/检修盖，参数覆盖换热面积、芯体层数/排数、风量、泵流量、液量、功率与安装位置；风扇反转/停转、百叶关闭/净面积不足、进排风受阻、隔舱阻断、缺液、泵停转、管路失效或断电都会降低散热。求解输出各发动机温度、输出百分比、有效气流 m³/s、功耗 kW、回路液量与泵/风扇状态，并触发过热降功率与故障；本版不计算传动附加热负荷，传动油冷器亦不参与散热。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热系统控制</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>通风与维护</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">热系统控制支持风扇自动温控、持续低速、强制高速与关闭，百叶/散热盖板开闭及检修盖操作；维护需车辆停稳、位于检修口外侧且无障碍、有可用乘员并满足供电，检修盖卡滞/锁定/脱落/未供电会阻止操作。维护界面显示发动机温度、风量、泄漏数量与状态，可检查并修复漏液、风扇/泵和管路故障。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 8. 乘员与车内系统 {: #system-8 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>乘员与车内系统</strong><small>3 个分类 · 5 个细分机制 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CrewStationsCasualtyCare.md">乘员、车组与战伤救护</a><small>乘员岗位、姿态工效、站位与效率、伤情失血、急救包、自救互救与换岗。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车组管理</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员系统</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员岗位含驾驶员、车长、炮手、装填手、通讯员，另有车体机枪手职责；姿态含坐姿、站姿、半蹲、半躺、单膝跪姿、俯身观察、敞口靠沿站立与紧凑蜷坐，各姿态有不同空间占用与起身/操作效率。乘员有头部、躯干、左右臂、腿部伤情，健康分级阈值约 22（失去行动能力）、44（生命垂危）、74（重伤）、68（轻伤出血下限）；自救约 4.8 秒、协助约 3.6 秒、取用医疗包距离上限 2.85 m。受伤/失能会降低维修效率、影响岗位操作与乘员接替。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员空间与体格</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员空间以车体内壁/炮塔内壁（含下塔/上塔/舱壁）为边界，保留约 0.024 m 体壁余量；需匹配乘员姿态、体格、座席与舱门/通道，校验站立高度、头部空间、座椅到舱门路径和炮塔吊篮/座圈边缘占用。空间不足或舱门受阻会影响上下车、探身、装填与操作效率。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>驾驶舱</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>座舱与车窗</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车窗/开口支持矩形、圆角矩形、圆形、椭圆、梯形、三角形、六边形和自定义多边形，可开孔、加窗框、分层玻璃、防弹盖板与雨刷；玻璃基质含浮法玻璃、钢化、PVB 夹层、PMMA、PC、透明陶瓷与空气间隔，成品有普通/钢化/夹层安全/有机/聚碳酸酯/轻型与多层防弹/重型透明装甲/透明陶瓷复合等。窗扇有固定、上翻、下翻、左/右铰链、横推、升降七种动作，默认窗约 440×240 mm、圆角 18 mm，窗门净尺寸约 451~1213 mm；雨刷有关闭/单次/间歇/低速/高速五档，需避免转轴不在窗框上或双臂干涉。观察装置含装甲观察缝、可开闭观察窗、棱镜潜望镜、低矮潜望镜、多缝/环形指挥塔、旋转/升降潜望镜等，最多 16 个，缩放 0.45~2.0。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>驾驶舱设备与布局</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">驾驶舱可布置 16 类设备：座轨支架、方向盘/转向柱、履带双操纵杆、制动/油门踏板、换挡杆、驻车杆、仪表板、机械指针表、军用组合仪表、数字仪表、故障告警灯、开关组、内外后视镜、顶灯与内拉手；仪表可显示车速、转速、挡位、燃料、发动机温度、供电、驻车、车灯、车门、车窗、故障等 11 类量（量程约 120 km/h、3800 rpm、8 挡、600 L、145°C）。设备须位于对应岗位触及范围并通电/可用，操作校验在岗、部件完好、驻车低速、电路供电和挂点匹配。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车内安全与救护</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车内布置与急救</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车内可布置灭火器（紧凑手提式 4.8 kg、长瓶带软管式 8.6 kg）与急救包（轻型 2 次、车组箱 5 次）；战斗维修仅能修复健康度低于 80% 的部件，按部件类型耗时约 4.2~14.5 秒并按受损程度在 34%~100% 间缩放，乘员健康大于 22 时贡献维修效率，维修倍率 0.62~1.65。熄火/维修要求完全停稳，灭火消耗 1 具灭火器、基础 4.3 秒并随火源数量增加，物资耗尽无法使用；部件起火会中断维修并威胁乘员与车辆。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 9. 载具模拟、损伤与平衡 {: #system-9 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>载具模拟、损伤与平衡</strong><small>2 个分类 · 3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>综合模拟</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>仿真与观察</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">单车与交战模拟综合动力、传动、悬挂、接地、武器、装甲、热管理和乘员状态，提供自由、跟随、俯视与战斗内构观察；遥测显示车速、挡位、发动机温度、负载、左右履带线速度或轮胎接地数、滑移百分比和部件状态，可暂停/重置/切换目标。悬挂姿态调整需低速、车轮接地且悬挂完整，维修/灭火阶段禁止移动。0.84.0 起按焦点、玩家武器控制、瞄准镜目标、内构剖视或车窗乘员定 0 级全频模拟；其余车辆为 1 级，约 110 m 内保持、已降级后约 116 m 才恢复（6 m 滞回），散热/直流电网/乘员逻辑/柔性动画分别约每 0.2/0.25/0.1/0.066 秒更新，距镜头小于 55 m 时履带路径反馈按 0.16 倍更新；离屏且距镜头超过 16 m 或超过降级距离为 2 级，物理按视锥内隔 1 帧、视锥外隔 2 帧步进，跳过履带细节/履带端部接触、炮膛净空检查、部分炮塔地面碰撞与乘员/柔性动画，但保留炮塔角度同步、关键战斗与悬挂挂接。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>性能与平衡</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">战斗权重按火力主轴（主炮、机枪、自动炮/转管高射速武器、反坦克导弹）、防护主轴（车体/炮塔装甲与附加防护）、双高主轴合成、火控与现代化加成、代差硬科技保底、机动性修正、生存与体量修正、结构延伸侧裙侧防和基础战车配置综合计算；结果用于分房匹配与界面展示，并受车辆质量、单位功率、估算车速、装甲与武器能力影响。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>损伤系统</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>损伤与爆炸</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">损伤状态有完好、轻度受损、严重受损、失效，覆盖车体/装甲、炮塔与炮盾、火炮/炮闩/炮管、供弹/自动装填、火控/稳定器/测距/瞄具、发动机/变速箱/散热/热管理、履带/车轮/悬挂/终传动、电源/电驱、烟幕、舱门/指挥塔、APS、模块化装甲、观察窗与乘员；命中结算包含穿深、跳弹、转正、复合层路径、反应装甲削减、破片和爆压，可触发部件损坏、弹药/燃料殉爆、乘员伤亡、车辆失效与残骸；电源/电池/APU 受击后会降容、隔离或约 0.8 秒跳闸，严重受损可能起火。维修基础耗时约 4.2~14.5 秒，部件起火会中断维修。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 10. 载具设计工作台 {: #system-10 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>载具设计工作台</strong><small>5 个分类 · 11 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>编辑框架与部件库</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>编辑器框架</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工作台支持快速、精细、专业建造三档，并带自动草稿、撤销重做、部件拖放、图层/分组、几何与涂装/内构模式切换；0.84.0 起草稿编译与报告改为后台线程异步计算并缓存结果，进入试车前自动校验；本地快速编辑可即时拖放，松开后再编译。桌面历史预算 64 MiB、Android 16 MiB，撤销步数 2~50 步且不小于 10 步；撤销/重做保存当前部件与界面上下文。新增“流畅编辑”纯净工作室模式：进入制造车间可自动切到制造车间画质档，手动开启并持久化后，工业展厅改用环境色、主光/轮廓两盏方向灯、1 m 地面网格与简化地面阴影，不再布置装饰灯与额外阴影；持续慢帧时自动降低车间灯影与屏幕空间反射、停止雨刷等装饰，空闲约 1.25 秒后恢复；制造载入/重建期间临时关闭次级灯影与屏幕空间反射，完成后恢复；参数修改后约 0.6 秒防抖入队，剩余时间预算不足时下一帧处理。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>部件面板</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">部件目录分 11 个顶层类别、58 个二级页面，覆盖车体与炮塔、动力系统、武器与弹药、车组乘员、装甲与防护、内部结构、火控与观瞄、辅助设备、涂装与装饰、传动系统、行走系统。目录支持独立展开/收起、关键词搜索型号与分类、悬停/选中高亮、快速安装候选和安装点预览；部件按宿主过滤，已占用挂点、尺寸不合或缺少前置条件的部件会灰显或给出原因。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>载具结构与防护表单</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车体结构</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车体表单管理基础外形、炮塔/摇摆塔、炮架与炮管、附加结构、外挂附件、模块化装甲和总体设计树；支持轻/中/重型与自由模板、母胚配平、镜像、吸附对齐和自动挂接。附加结构可编辑 32 项上限内的厚度、轴长、斜面、收分、偏移、油箱/装甲用途，并实时校验自交、开放边、板厚材质一致性、最小面积、顶点上限及舱门/观察装置占用。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>装甲与防护</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">部件目录与详情面板采用统一目录：顶层分车体与炮塔、动力系统、武器与弹药、车组乘员、装甲与防护、内部结构、火控与观瞄、辅助设备、涂装与装饰、传动系统、行走系统共 11 类，内部含 58 个功能与部件页面。详情面板按页面字段动态生成滑杆、下拉、开关、颜色与文本项，实时接收选中部件与装填数据，展示说明、数值范围、当前值、受影响的性能/质量/重心和装配警告；改动可回到撤销栈，支持搜索、分类过滤与跨页跳转。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>武器与供弹表单</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>武器与炮塔</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">武器表单统一管理炮族与火药、炮管/膛线/炮口/炮闩、炮圈与吊篮、炮盾、烟幕/抛壳、自动炮与机枪、供弹机构、弹药组、火控稳定器和制导武器。支持快速安装与换型、同口径适配、按炮塔/炮位分组、3D 高亮选中件，并实时统计质量、后坐、射速、备弹与俯仰/射界；不兼容口径、无有效装甲面、炮盾越界、挂点冲突或弹药超限会标红并说明原因。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>烟幕与抛壳</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">烟幕表单可配置 1~16 管、单组最多 12 管、布局、排列、分组、齐射/分批/交替模式和烟幕弹类型与调校，并预览发射方向、覆盖扇面与装填状态；发动机排烟口可单独开关。抛壳表单最多 32 个抛壳口，可绑定车体、炮塔、附加结构或模块化装甲并自动按武器口径适配开口，解除关联后保留静态外观；未关联武器或尺寸不匹配会给出提示，但武器仍可正常使用。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>动力行走与热控表单</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>动力传动</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">动力与传动页提供发动机、传动箱、传动网络、冷却/散热与工况测试；0.84.0 起传动页的 3D 视图可直接点选传动设备节点与传动轴支承点：拖动范围限 ±12 m、按 5 cm 网格吸附，可自动对齐传动中心线、上下游端口或轮毂中心，Delete 删除选中的设备/支承点，并支持捕捉 24 像素内的支承点。传动箱模块表与传动网络实时联动，改动后即时重算功率流、速比与转向能力。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>悬挂履带</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">悬挂履带页按左右独立轮位、负重轮/驱动轮/诱导轮/托带轮、成对负重轮、悬挂冲程与静载压缩组织；可一键生成交错式负重轮。0.84.0 起支持将左右负重轮成对绑定，修改一侧间距/位置时另一侧同步镜像；每个轮位实时显示静载、压缩量与是否触地，履带松弛度与配对负重轮中心距联动，调整后立即重算履板数与接地压力。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>散热热管理</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">冷却页按核心部件、液冷回路、发动机舱开口、百叶/盖板、风扇与线束组织，支持方案预设与动态热平衡测试。0.84.0 起提供热/冷端口的 3D 标记与文字标签，端口横向与高度可连续调节（横向与高度归一化范围 -1~1，默认横向 0.45、高度 0.83）；选改端口会自动打开内部视图，改动端口或冷却管线后即时重算热网络并刷新受影响的管段，不再需要退出页面再进入。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>乘员内饰与外观表单</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员与内饰</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员表单配置岗位、姿态、体格、武器控制方式与车组分工，校验座位空间、头部净空、上下车路径和舱门净尺寸，显示乘员健康/伤情与失能阈值。内饰表单按驾驶舱、战斗舱、动力舱、传动舱、弹药舱、燃油舱、电子舱和自定义区域布置隔板、衬层、舱门、观察装置、驾驶设备、座椅、灭火器与急救包，并以约 3 mm 占用容差检查重叠、越界与通道冲突。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>外观与灯光</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">外观表单提供六系七时代涂装、72 项预设与 17 项底纹、四级磨损和掉漆/褪色/锈蚀/积灰通道，可继承涂装与徽标、绘制窗体/部件材质、编辑附件与涂装说明。灯光表单管理最多 64 个灯具、16 个照明组，支持前照灯、尾灯、探照灯、射灯、LED 与防空灯及二战/冷战/现代样式；可设开关分组与尾灯行车/制动/倒车模式，并预检供电、灯具损坏与夜间照明效果。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 11. 工程分析与 Pro 建模 {: #system-11 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>工程分析与 Pro 建模</strong><small>2 个分类 · 5 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>工程分析</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>工程分析工具</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工程分析对车体、装甲、武器、动力传动、冷却、供电与乘员/空间给出诊断，输出错误、警告、建议与车辆预览，并可在不进入试车的情况下试算；0.84.0 起分析在后台线程分阶段求解（目录准备、设计求解、收尾）并缓存依赖结果，修改某项时只重算受影响部分，界面可继续操作并显示“更新中”；编辑拖放期间可延迟分析，松开后自动更新，最终只接受最新任务的报告。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>部件转换</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工程工具可将普通车体/炮塔、装甲面或工厂结构化部件转换为自由结构或 Pro 网格，也可反向生成规则结构；转换保留宿主、变换、尺寸、厚度、材质、装配关系与摇摆塔转轴。转换前检查闭合性、开放边、非流形边、面朝向、板片属性与最小面积；不满足流形或开放边规则时列出问题面并提示修复，不会静默丢失原部件。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>Pro 建模</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>建模操作</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">专业建造支持顶点/边/面/体选择，挤出、倒角、细分、溶解、滑移、延伸、翻转法线、凹槽、凸起、通孔、平面化与镜像复制等网格操作。0.84.0 起支持按 XY/XZ/YZ 平面三轴拖动，平面边框提供四边手柄；拖拽时以 5 mm 为最短边阈值，并实时检查面塌缩、自交与法线翻转，异常面对应位置以高亮显示并禁止提交，确认无错后才写回网格；提交前仍执行完整网格合法性校验。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>选择与历史</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">选择工具支持顶点、边、面、区域、连通块、同材质与镜像联动，可框选、反选、加选/减选、按属性过滤并隔离显示；镜像或对称编辑时同步修改对侧。每次建模操作都进入工作台撤销/重做历史，草稿切换、重载或校验失败可回退，关闭前保留未保存提示与可恢复快照。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>读取与视图</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">专业建造视图提供正交/透视、实体/半透明/线框、局部剖切与网格叠加。0.84.0 起对摇摆炮塔同时显示耳轴轴线与炮管轴线辅助线，并实时提示上/下塔壳的运动包络；若与俯仰行程发生干涉，或炮口俯仰最小间隙不足 2 m，界面给出黄色警告但保留草稿并允许继续微调或撤销。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 12. 蓝图分享与工坊仓储 {: #system-12 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>蓝图分享与工坊仓储</strong><small>2 个分类 · 4 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>蓝图分享</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>分享文件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">蓝图分享包以 AEV1 头标识，纯文本 JSON 上限约 8 MiB、压缩包约 2 MiB、单文件约 40 MiB，并带 64 位十六进制 SHA-256 校验；内嵌设计、作者、来源、说明、许可、缩略图与相机状态。支持设计、车辆副本、车组和蓝图复制，可禁止二次分享或附带模组信息；解析时校验版本、签名、文本/长度、资源引用与嵌入内容，超限或畸形包会被拒绝并提示具体原因；内嵌设计可选携带传动网络、旧传动存量/基础传动标记，以及直流电网、旧供电存量与供电升级标记。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>分享卡片与缩略图</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">分享卡片提供 6 套模板与 1.0×/1.5×/2.0× 输出分辨率，基准 1280×720，卡片缩略图约 480×270，并保留 6 帧缓存避免重复渲染。卡片可叠加名称、作者、涂装/背景、权重、参数摘要、二维码或短码，字体与换行按版心自动缩放；缺图时用默认背景与型号轮廓占位，不丢失文字信息。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>工坊仓储与恢复</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>工坊存储</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工坊仓库以页面形式管理设计、航空器与舰船条目，每页 4 项，支持搜索、按类型/状态筛选与按最近修改、名称等排序。每个条目保存名称、作者、摘要、修订哈希、外形类型、记录序号、缩略图与蓝图数据，可复制、重命名、收藏、导出与删除；列表区分草稿、定型与损坏条目，并限制单页预览资源以避免一次性载入过多模型。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>工坊恢复</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工坊档案以目录索引、车辆蓝图 JSON 与缩略图保存，支持归档、恢复、改型、重命名、覆盖与删除。0.84.0 起自动保存与崩溃恢复改为后台线程写入 `.pending` 临时文件，完成后再解析校验蓝图、传动、供电与热管理数据，通过后原子替换正式档案，并立即失效旧缓存；写盘失败保留旧存档并提示，不留下半写文件。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 13. 航空系统 {: #system-13 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>航空系统</strong><small>4 个分类 · 8 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>飞行控制与仪表</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>飞行控制</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">飞行控制采用 60 Hz 固定步长，分标准驾驶、专业驾驶、工程测试三模式：标准驾驶带自动增稳与操纵辅助，专业驾驶为直接操纵并可切换 SAS 关闭/阻尼/自动配平，工程测试用于台架与参数验证。固定翼以迎角、侧滑、动压、升阻系数、舵面效率和控制面偏转计算升力/阻力/滚转/俯仰/偏航；直升机以总距/周期变距、尾桨推力、旋翼转速与地效计算。内置 5 套环境预设（无风、微风、高原热风、强侧风、雨幕低能见）和当前/轻载/满载三套载荷；大气密度按高度温度、气压与气体常数计算并限幅 0.38~1.45 kg/m³，升力随高度与温度变化。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>仪表与遥测</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">飞行仪表提供空速、地速、高度、垂直速度、升降率、航向、迎角、侧滑、过载、转子/发动机转速、总距/油门、燃油、温度、剩油时间与结构载荷，并分精简/常规/详细三档 HUD 密度。遥测以约 0.2 秒采样、最多保留 300 个采样点和 96 个事件，按 11 类通道记录并支持回放/导出；发动机失效、旋翼超速/失速、过载、燃油不足、起落架与舵面卡滞会进入告警列表并伴随语音/提示音。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>机体结构与动力</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>气动结构</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">机体与翼面编辑支持固定翼/旋翼机体分段：机身与尾梁由多段截面给出长度、宽高、收分、上反与材质；翼面有矩形、梯形、后掠、前掠、三角、圆弧 6 种平面形状，按翼展、根弦/尖弦、后掠、上反、厚度比与圆度计算面积、质量与挂点容量；尾翼含 4 种平尾布局与 6 种垂尾布局，可设置单/双垂尾、端板、腹鳍与折叠；全机最多 8 个外挂点，可在挂点配置挂架类型、武器与载荷，并自动提示翼面/挂点/起落架冲突与超重。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>动力与旋翼</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空动力最多 8 台；提供 5 种成品动力（云雀 860、岩隼 1320、风燕 490、原野 310、北辰 680），分属涡轴与活塞两大类共 5 个族系，支持 6 种安装方式、3 种进气、3 种排气、2 种冷却布局、3 种支架/传动与 3 种外壳；可调长 0.65~1.65 米、直径 0.65~1.5 米、整机调校 0.65~1.32、空气/管路 0.55~1.55、散热器 0.35~1.8、支架 0.45~1.4、强度 0.5~2.2、环数 2~8，传动箱可选 1850/2750 kW。旋翼提供 4 套预置（轻型四叶、通用五叶、重型六叶、高机动三叶），支持 5 种旋翼布局和 5 种尾桨布局；主桨 2~10 片、半径 2~12 米、根弦 0.05~1.2 米/尖弦 0.03~1.4 米、6 种桨叶平面形状、3 种材料、4 种桨尖配色；尾桨 2~16 片、半径 0.34~3.1 米。界面实时显示旋翼直径、桨盘载荷、推重比、悬停/巡航需用功率与重量余量。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>挂载与武器</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>挂载管理</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">挂载管理最多 30 个挂点、50 种武器定义、30 类弹药/载荷，单挂点可组合 3 件外挂，覆盖炮荚、火箭巢、反坦克/制导导弹、炸弹、航炮、干扰弹与副油箱等。每个挂点可调型号、数量、挂架、朝向、俯仰/偏航和弹链配置，界面显示挂点占用、质量、重心、阻力、迎风面积与弹药总量，并检查挂点型号、挂载冲突、轮舱/旋翼/起落架间隙与重心越界；支持多套挂载方案保存和快速切换。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>武器与视觉</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空武器与视觉覆盖 7 类机载武器：航炮/炮荚、火箭弹、反坦克/空空导弹、制导炸弹、普通炸弹、干扰弹和挂架/吊舱；可设口径、射速、初速、弹种、弹药量、连射/点射、保险、引信、导引头、锁定角和尾焰。模型显示炮口焰、后坐、弹链/弹箱、导弹尾迹、烟幕、曳光与命中特效，并处理热诱弹/箔条投放节奏、武器与挂点遮挡、地面安全高度和弹药耗尽；挂载参数会同步影响飞行性能。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>航空工坊与试验</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>模型与检查</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空模型编译机体、翼面、尾翼、座舱、旋翼、发动机、挂架、武器与涂装，生成材质/网格缓存和动画段；工坊检查覆盖几何闭合、开放边、部件干涉、起落架净空、旋翼间隙、翼面/舵面缺失、挂载冲突、动力匹配、重心/重量、乘员与燃油、结构强度和控制面权限等。检查结果按错误/警告分级并可一键聚焦问题部件，阻止带致命错误的航空器进入试飞。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>机库与工坊</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空工坊分约 15 个标签页覆盖机体、升力面、尾梁/尾翼、座舱、动力、旋翼、挂载、武器、乘员、涂装、结构、检查、试验、预设与导出，提供部件库搜索、分类过滤、参考图/三视图、部件吸附（步长约 0.02/0.05/0.1 m）、角度/尺寸输入、爆炸图、隔离与剖面视图。机库界面支持 360° 旋转/缩放、俯仰限幅约 0.04~1.12 rad、距离 5.5~24 m、焦点区域与晨昏/机库灯光切换；可保存草稿、复制改型、导出分享包并直接进入试飞。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 14. 舰船与港口 {: #system-14 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>舰船与港口</strong><small>2 个分类 · 4 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>舰船设计</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>总体设计</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">舰船设计以模块化船体、上层建筑、舱壁与甲板布局构成：可选 5 种船体材料（低碳钢、高强钢、铝合金 5083、舰用装甲钢、玻璃钢）和 4 套船型模板（尖艏鱼雷艇 18×4.2×2.35 米、巡逻艇 22×5.4×2.8 米、浅吃水运输艇 16.5×5.6×2.1 米、双体侦察艇 19×6.8×2.4 米/片体间距 4.2 米）；壳板分 8 个板区，板厚 3~160 毫米并以 0.5 毫米步进，支持 3 类舱壁、3 档通道宽度（0.9/1.2/1.6 米）、4 种涂装、4 种风化外观与 6 套动力预设（含空船壳）；舱室、通道、8 类开口与梯口可在 0.24 米网格上编辑，越界、碰撞或高度冲突会阻止通过。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>内部空间</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">舱内通行按 3 种剖面约束：空手为 0.48 米宽、1.66 米高（门不小于 0.54×1.62 米、梯宽 0.42 米、速度 1.55 米/秒），携带工具箱为 0.62×1.70 米（门 0.66×1.68 米、梯宽 0.46 米、1.28 米/秒），搬运大货箱为 0.86×1.78 米（门 0.90×1.76 米、梯宽 0.72 米且禁止直梯、0.92 米/秒）。布局在 0.24 米网格上校验，统计舱室净面积、净容积、舱壁/顶棚/设备占用，并给出开口、梯口、通道连通与超限提示。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>港口与海域</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>港口地图</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">港口试航区以 8.4×8.4 千米地形与 6.8×4.82 千米可航行水域为范围，含 17×50 米干船坞（坞底 -5.2 米、码头面 +1.6 米、龙骨墩顶 -3.35 米）、多段防波堤、半径 115 米灯塔岛、半径 96 米西小岛、半径 130 米浅滩、靶区中心（1350，-1550）和 10 个试航航路点；海况分 5 档，波浪振幅约 0.004~1.02 米、波长 3.4~42 米。按船壳浮力与潮汐/风浪/吃水/浅水效应模拟浮态、纵摇横摇、搁浅碰撞与尾迹，海底地形以 192×160 采样保持浅滩与航道差异。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试航与表现</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试航界面提供外观、舱室与航行 3 类查看以及 4 种相机模式（第三人称、舰桥、自由观察、工程调试），可切换 5 档海况、风浪、潮汐与时段；仪表显示车钟/转速、舵角、航速、吃水、纵倾、横摇与舱室进水/损管状态，支持推进与舵机操控、搁浅/碰撞/沉没提示，以及船体受波、尾迹、浪花、雨天与受损进水后的姿态变化。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 15. 战斗与战术 {: #system-15 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>战斗与战术</strong><small>3 个分类 · 7 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>战术 AI 与指挥</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>指挥与决策</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">AI 与自动乘员共用感知—目标—机动—火炮控制管线，行为分乘员、车组、车辆三层，支持抢占车辆、自主乘员换岗、障碍/地形/水深/被毁载具/拖车限制、倒车脱困、风险规避、烟雾与射击纪律；可选真人风格或六种战术性格（激进、稳妥、侦察、火力、直觉、纪律），并按能力等级 0~4 调整反应、瞄准、决定间隔与战术动作。0.84.0 起离线 AI 改为战术点图加七动作：点图格距取地图边界对角线/32 并限制在 10~32 m（边境小镇约 24 m），每据点另采 5×5 共 25 个子点、半径=据点半径×0.39，生成占领掩体、侧翼路线、狙击观察、安全退路、车体隐蔽与转角探头 6 类节点；节点记录清空偏移、探头偏移、掩体方向、射界扇区、道路/支援/屏蔽、洪水深度与高地等信息，7 m 内节点预约互斥；掩体筛选要求掩体方向与威胁方向点积 ≥0.25、按技能加权并保持约 5 m 安全间距。离线七动作及最短承诺时长：推进 1.65 s、探头稳射 1.3 s、退回装填 0.35 s、摆角对射 1.85 s、侧翼穿插 2.6 s、掩护撤退 3.0 s、执行指令 0 s；五级（新兵/普通/熟练/精英/老兵）反应 0.92/0.69/0.49/0.34/0.23 s、技能 0.38/0.51/0.66/0.80/0.92，记忆 3.5/3.875/4.25/4.625/5.0 s，决策间隔 (0.27~0.39)×(1.2-0.1×等级)；每物理帧最多扫描 2 次、探测 3 次。受击压力持续 4.2 s、警报 1.3 s 并立即扫描与决策；探头搜索半径 11+2.5×等级（中坦 +5 m）、安全点搜索 32 m，主炮俯角 ≤-2° 才可使用车体隐蔽探头；装填后退回掩体，剩余 ≤1.2+0.15×等级秒即重新探头；灭火需有灭火器且安全/失能/危险持续 >1.35 s，维修在失能或安全且未被发现时进行；履带或机动受损且观察到冒烟或最近 7 s 内被同一目标击穿且低速不动时，轻型或翼侧 AI 会前往 30 m 内侧翼节点偷袭。离线队伍 3~5 人时队长主攻/防守，按人数追加侧翼、掩体与第二路主攻/侧翼；按职业加权（支援→掩体、轻型→侧翼、重型→主攻 +75，重型去侧翼 -38）并交替翼向，任务有效期 52 s、协助 6 s；离线 AI 队友共享无线电，真人席位仍需电台链路；接触目标保留 5 s（普通 8 s），按目标速度做最多 3 s 航向预测。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>感知与火力控制</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员通过视觉通道发现目标，按观察镜倍率、方位、雾/雨/夜、伪装、遮挡与运动判定可见性；默认目标记忆保留约 4.25 秒，离线 AI 按等级覆盖为 3.5~5.0 秒，可对最后已知方向做最多约 3 秒航向预测并采点搜索。0.84.0 起 360° 日间全景观察从可用、未损坏且非望远镜/非直瞄的昼间瞄具复制：距离按 0.84 倍、单点清晰度固定 0.77；每个目标最多采样 4 处（车体中心、炮塔高处、左右肩），超过 120 m 只需命中任一部件即可判定；连续观测速度按 0.68 系数平滑插值；望远镜每次加 2 个采样、普通加 1 个，采样上限 8，识别分 1/2/3 阶段由采样数、清晰度与距离决定；直瞄受车窗透射影响，低于 0.12 丢弃；舱盖开度 ≥25% 会形成自身遮挡；烟幕、热成像、夜视分别按对应波段判断，热像目标需有热信号；天气按各瞄具模式提供能见度乘数；当前可见状态寿命约 0.42 秒，区别于目标记忆。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>检查器</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">AI 检查器以可暂停的时间轴展示每个 AI 的编号、队伍、等级与性格、当前指令及剩余时间、角色分配、行动状态（搜索/转移/交战/规避/维修）、速度与路径点、记忆接触、感知来源与距离、交战对象、反应倒计时、装填/火控状态、生命与部件健康、车组状态和沟通记录；可切换选中车辆、跟随其视角、显示路径/目标点/射界扇面、过滤队伍与导出快照，不向玩家战斗 HUD 暴露调试字段。0.84.0 起不再展开旧的目标评分拆解/备选动作，改为显示当前决策动作、瞄准区与掩体状态（主机网络代管的 AI 显示行为名）。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>遭遇战与部署</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>战斗定义</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">部署大厅设 4 个入口：快速遭遇战、自定义战斗、自由驾驶/试车场、联合作战（仅开发中预告，暂不可进入）。快速遭遇战为即时 PVE，只提供 4 个规模预设：3v3 团队战（每席 3 车）、4v4 团队战（每席 3 车）、5v5 大规模战（每席 3 车）、4 人自由混战（每人 1 车）；随机地图时 4v4/5v5 只从支持大图的地图池抽取，若手选地图不支持则开局静默把每队规模回落为 3；快速遭遇战使用当前 3 车位编队，开局同步校验所有车位并保存编队，线程加载地图后排队生成 AI（AI 池排除直升机，真人可保存直升机）；每次开局随机种子，气象/时刻用统一气候库（随机+5 种快捷气象/随机+4 个快捷时刻），写入旧天气/时段字段时夹到地图上限。自定义战斗才有 7 种模式：3v3 团队占领、3v3 歼灭战、四人混战、4v4 团队占领、4v4 歼灭战、5v5 团队占领、5v5 歼灭战；支持亲自参战或 AI 观战、时间预设、随机种子与逐席配置；4v4/5v5 要求地图支持大图模式，占领模式要求据点数量 >0；3v3 与团队模式每席 3 车位、混战 4 席各 1 车位，单队最多 5 人。自由驾驶/试车场为单车实测；联合作战页仅展示多阶段战役预告。结算页“再来一局”保留成员名/等级/难度/身份档案并重置造车与统计后重建席位；统计新增助攻、承受伤害与跳弹计数。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员安全与指令</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员在车内拥有独立座位、身体碰撞体与伤害模型，可在岗位/普通/车长 FPV 间切换；只有车辆停稳（地面线速度低于 0.48 m/s、角速度低于 0.21 rad/s、车体垂直度高于 0.83；航空器低于 0.49 m/s、滚转速率低于 0.18、放下起落架且至少两点接地）才允许安全离车/登车，否则提示停稳或缓冲坡面。车外乘员可接收原地等候、自主作战、原地警戒、跟随、前往指定点、返回成员附近六类指令，按站立/蹲姿/匍匐/倒地姿态与步态移动，暴露时会受枪弹、破片、爆压与车辆碾压伤害并留下可追踪足迹/血迹；修理、灭火与登上操作会锁定车辆或角色状态。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>战斗界面与记录</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>界面与反馈</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">战斗界面提供占点区/时间/兵力/得分、小地图与目标、车辆状态、命令与通知；指挥轮盘和小队面板可下发跟车、进攻、固守、绕侧、集火、自由等指令并查看执行状态。0.84.0 起新增快捷小队命令面板，6 项依次为跟我走、进攻据点、就地固守、包抄侧翼、集火目标、自由作战，小键盘 1~6 可直接下令（面板打开时主键盘 1~6 也可）；仅玩家存活且有车、未被战场封锁且不在输入框时可用。跟我走取最近 2 辆可动机动队友；包抄侧翼选机动性最高的 2 辆并交替左右翼；就地固守取 22 m 内最近安全节点；进攻据点在本局无据点时禁用；集火需要准星 0.42 秒内可见的接触或已描亮目标，无目标提示先瞄准；每个收到命令的 AI 记录任务角色、编号、翼向、展开点、偏移、锚点、有效期与 4 m 展开半径，回执保留 4 秒并以护/攻/守/翼/靶/自图标显示在场景与小地图上；队伍内 AI 指令可共享，真人席位仍需电台链路确认；跟车在抵达侧翼位后自动结束并转入自主夹击。战斗 HUD 菜单的天气/时段入口合并为“气象与光影”，提供晴朗、多云阴天、暴雨、浓雾、暴风雪 5 个快捷气象与正午、黄昏、夜晚、黎明 4 个快捷时刻；桌面 HUD 对遥测做批量绘制，命中回放与乘员面板继续沿用。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>记录与观察</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">战后结算统计击毁、助攻、伤害、命中率、占点与存活，给出勋章、奖励与经验，并支持重新匹配或返回机库。0.84.0 起战斗记录按时间线保存占点、击毁、助攻、首次击杀与关键事件：助攻为造成过命中且在目标被毁前 30 秒内仍有伤害贡献的队友，同一目标不重复计；战斗回顾分“全员战果”和“战报时间线”两页，后者可按 1~4 倍速度播放并有上一关键事件、下一关键事件、暂停/继续四个按钮。结算页提供“再来一局”与“更换地图”两个操作：前者保留队伍、座位、载具与配置重置名册后重开，后者保留配置与名册并自动切到下一张可用地图。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 16. 试验场与测试设备 {: #system-16 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>试验场与测试设备</strong><small>3 个分类 · 7 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>靶场与训练</strong><small>4 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>靶场设施</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试验场包含固定/移动靶位、武器射击区、装甲测试台、驾驶科目场、直升机悬停台和观测设施，起点位于坐标约 (0,0,40)，默认伤害测试靶位于约 (30,0.03,-37)，通用瞄准距离 280 m，弹着预览约 65 ms 刷新。设施提供标靶类型/距离/方位选择、炮位与靶道切换、命中/穿透显示、环境与天气联动、复位/清空弹痕以及从工坊直接携车入场；靶场支持自由试验、入库试验和生涯验收三种进入方式，并区分普通与竞技场地。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>驾驶训练</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">驾驶训练提供 14 种科目：平整柏油路、平整水泥路、5°/10°/15° 坡道、连续起伏、单侧路肩、泥土、草地、沙地、湿泥、积水路面、低附着陡坡和路沿落差；标准路面宽约 18 m、长约 130 m，草地宽约 44 m，陡坡场约 176 m，低附着陡坡为 42°，连续起伏由 7 道高约 0.055/0.09/0.12 m 的交替凸起构成，路沿落差约 1 m/3 m 两级。系统记录速度、挡位、轮速差、滑移率、悬挂压缩/回弹、触地轮数、俯仰/侧倾与是否陷车，并可按科目重置车辆。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>空地训练</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">空地训练场载入一架空白航空器，启用 60 Hz 飞行动力学、旋翼/机体模型和碰撞体，不接收玩家操纵，仅让机体在离地约 16 m 高度做 ±10 m 的缓慢横向摆动，用于验证悬停姿态、旋翼下洗、接触体更新、坠毁判定与销毁流程；出现坠毁后自动移除并重建，支持观察镜头与基础仪表，不构成任务或计分模式。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>观瞄与仪器</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">火炮观瞄含直射、辅助曲射、火炮俯视、手动四模式，缩放 0.65~18 倍，方位可 360°、俯仰显示范围约 -35°~85°，可在四种硬件样式间切换；火控计算目标点、弹道飞行时间、落点与射界，提示“火炮尚未转到位”“弹道受阻或超出射界”“无有效落点”等状态。车长 FPV 支持可调基准视场 70°~95°、6× 望远镜、潜望镜切换、露头高度 0~100%（5% 步进）、开舱/闭舱与方向指示；驾驶面板显示车速、转速、挡位、油量、水温、蓄电池、气压、各灯/舱门状态和故障灯，支持构件视线点击检查；驾驶面板与车况终端新增传动控制（空挡/接合、高低速、差速锁及桥组离合/可控离合器/牵引电机通断）并显示传动摘要，车况终端另有 APU、次要负载与自动供电开关及限电/APU 状态。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>试验与诊断</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>装甲试验</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">装甲试验台可选择靶车、炮族/口径（约 30~上限 mm）、弹种、制导导弹、射击距离 5~220 m、方位 -180°~180°、俯仰 -15°~80°，并可切换装甲状态显示与 APS 开关；发射后生成完整穿深/跳弹/转正/复合层路径/ERA 触发/破片/爆压结算，显示各部件与乘员受损、弹道线、破片云、金属射流、穿杆、剥落与爆炸范围。回放支持约 2.4 秒损伤时间轴、0.1~2.0 倍速度、逐步/暂停/重置、X 光隔舱视图和受击镜头；可保存/对比多次试验结果，切换装甲完好与磨损/损伤状态。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>状态与损伤</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">条件图按俯视/车体与乘员舱剖面拼装显示车体/炮塔装甲、发动机、传动、油料、弹药、散热、履带/轮组、武器、火控、供电、观察装置、舱门与乘员位置和健康比例，用绿/黄/橙/红四级表示正常、轻损、重损与失效，履带/轮组按左右侧单列，外置模块按实际三维位置投影并显示炮塔脱离、起火、风扇/百叶/液路状态。损伤视图用不同颜色区分弹道、跳弹、破片、射流、穿杆、剥落与爆压，可开关 X 光、轨迹残影、部件标签与数值，并过滤乘员伤害或只显示关键模块。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>驾驶与观察设备</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>面板与视角</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试验场提供驾驶舱、车长、炮手瞄准镜、炮塔/车体自由环绕、跟随、俯视、火炮俯视与受击镜头等视角；驾驶面板按屏幕宽度自适应约 296~368 px，避开安全区并支持触摸/鼠标点击选择部件；环绕相机可缩放、旋转、平移并保存/恢复视角，炮手镜支持倍率/分划/测距，车长镜可开闭舱盖与切换潜望镜，火炮模式可拖拽瞄准并显示射界与方位/仰角；所有仪表可切换热键提示、单位与辅助显示。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 17. 天气、气候与植被 {: #system-17 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>天气、气候与植被</strong><small>2 个分类 · 4 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>气候系统</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>气候模型</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">世界按地图、季节、云量、降水、雾、雪、风、湿度与时刻生成气候参数，并驱动光照、天空、雾、雨雪粒子、地表湿度、抓地力、能见度与热环境。0.84.0 起气候为唯一驱动源：有效湿度取基础湿度、降雨×0.82、降雪×0.62 与湿雪×0.45 的最大值；空气清晰度按 1 - 雾×0.58 - 雨×0.32 - 湿雪×0.36 - 尘×0.28 - 云×0.07 限制在 0.34~1.0，直射能见度再按太阳高度把光照插值到 0.32，降雪等另叠局部雾；环境温度以 24 为基准，按云量 -4、降雨 -6.5、雾 -5、雪/湿雪 -26、夜间 -8 递减；冬季林地设 -4°C 下限封顶，机场与边境小镇干燥晴天（雨低于 0.05、雪低于 0.05、云低于 0.4）至少 9°C。旧 6 种天气（晴、阴天、大雨、雷雨、雾、雪）与 4 个时段只作兼容映射：雪为湿雪 ≥0.16 或雪 ≥0.3，雾为雾或局部雾×0.85 ≥0.36，雷雨为雨 ≥0.55 或（雨 ≥0.25 且闪电 ≥0.22），雨为雨 ≥0.08 或有效湿度 ≥0.35，阴天为云 ≥0.52；时刻夜晚为 ≥22:00 或早于 05:00、黎明早于 07:40、黄昏 ≥17:42，其余正午；新房间规则直接保存气候对象。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>天气与气候面板</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">气象界面允许从地图可用列表选择 6 种天气（晴、阴天、大雨、雷雨、雾、雪）与 4 个时段（正午、黄昏、夜晚、黎明），并以冷暖/雨雪/雾/风滑块与随机种子做高级微调；共 11 页 29 个预设。0.84.0 起统一为气候库选择器，主界面提供 5 个快捷气象（晴朗、多云阴天、暴雨、浓雾、暴风雪）与 4 个快捷时刻（正午 12:00、黄昏 17:42、夜晚 22:00、黎明 06:30），高级页保留详细参数；大厅、自定义战斗、试车控制台、生涯终端与战斗 HUD 均使用同一套气象/时刻选择，房间规则新增 `climate` 字段并在开局比较中参与一致性检查。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>地表与植被</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>地貌与地平线</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">远景使用 130×120 米半场、中心（0，-20）的地平线网格，缝步 2.5 米，共 27 个距离带（从 0 到 3950 米）并按低/中档 LOD 缩减采样；网格按中心距向上隆起形成近坡、低丘、中景山脊、背脊与远山：低丘约 24~70 米，中景山脊约 29~389 米，背脊约 124~263 米，远景高脊约 360~860 米，局部叠加雪山着色与地平线雾化，随天气能见度、云层与远景裁切调整。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>植被</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">林地与植被由 16 米一格的外围植被带和 7 类树木（P01~P07 及焦木/断桩外观）构成，树高约 4.7~12 米、树干半径 0.14~0.245 米；树木按撞击能量与材质阈值发生摇晃、折断、倒伏或连根拔起，倒木保留碰撞与可通行阻挡。地表草叶按 8 个密度/长度等级生成，单株 0~16 片叶，会根据车辆/人员踩踏、火焰与雨雪改变弯曲、倒伏、冻土与上传覆盖，近景草丛与远景草带分级显示。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 18. 战斗特效与弹道表现 {: #system-18 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>战斗特效与弹道表现</strong><small>3 个分类 · 6 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>弹道与抛射</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>抛射与散射</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹道采用固定重力 9.81 m/s²（可按弹种倍率缩放）、速度相关空气阻力与弹丸质量，逐帧积分位置/速度；飞行段以射线/胶囊追踪车辆、地形、建筑与树木，处理引信时间、触发/近炸、跳弹角、穿深、转正、复合层路径、ERA 与破片后效；子弹/霰弹按散布锥生成多射线并限制总射线条数，火炮/导弹可带燃烧、烟迹与制导。弹道预览支持预测落点、飞行时间、弹道遮挡警告和 65 ms 间隔的命中点更新，炮口燃气、后坐与弹壳抛射同步触发。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>弹着与弹坑</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹痕按地表与弹种生成不同图案：软土、沙地和草地受高爆弹形成爆散斑，道路与砖石形成碎裂痕，尾翼/剥落弹形成拉长痕；跳弹痕沿入射方向拉长至 2.4 倍，箭形弹约 1.42 倍。水面不留弹痕，机枪命中草地也不留痕。数量随画质档为关闭/34/60/100 条，寿命约 15/22/31/45 秒，超限先回收最旧条目，最后 4 秒渐隐，渐隐刷新约 0.075 秒。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>烟尘与火焰</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>烟尘与排气</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹坑以地块高度场编辑：按爆压估算坑半径（约 0.36+1.32×爆压^0.69，再乘土质软硬系数）与深度（约 0.28×半径×土质系数×法线竖向系数）；软泥、沙土更深，岩石与铺装几乎不成坑。坑体包含坑底、翻边与磨损层，并绕开地基/工事支撑点，按地块分块更新碰撞高度图与可见网格，支持雪地覆盖、弹土颜色与车辆再次碾过时的磨损变化。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>火焰与爆炸</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车辆起火和残骸按画质档改变烟、焰、火星数量与可见距离（烟约 67/86/118/175 米、焰约 34/47/72/109 米）；普通起火用灰褐烟，残骸用浓黑烟，纯烟模式用于烟幕/冷却；带燃油或弹药时可触发二次爆燃、炮塔抛离与上升烟柱，火势随空气、风雨与燃料衰减，残骸阶段可被灭火后转为稳定烟柱而不叠加过多动态灯。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>反馈与资源</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>反馈与镜头</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">受击反馈含命中方向弧、击穿/跳弹/阻挡/击毁文字与颜色、伤害数值、乘员语音、屏幕震动、镜头冲击、准星偏移、装填与部件失效提示、音频低通/铃声（乘员失能时）；受击镜头有全部、仅主炮与导弹、关闭三档，主炮/导弹命中时自动拉近命中点、显示穿深路径与后效，延迟约 2~3 秒返回，支持手动切换慢动作与跳过。0.84.0 起受击镜头的 X 光乘员网格改为后台逐件烘焙，按骨骼姿态签名缓存最多 64 条并淘汰最旧项；幽灵化装甲/附加件按宿主与材质合并提交，降低重建开销。炮口后坐、炮塔震动、悬挂冲击、履带扬尘、雨刷/玻璃雨滴、车身脏污/磨损和燃烧热浪均按距离与可见性分级播放，关闭受击镜头不关闭伤害提示。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>特效资源管理</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">特效资源按画质与距离分级：烟/火最多 8 个高细节体，远处使用简化粒子/公告板；弹痕、弹坑、烟团、碎片、贴花、光源与音源使用对象池、批处理和上传打包，超出预算时优先保留近处与战斗相关效果。粒子默认关闭或降级阴影、限制同屏数量、合并实例缓冲、对不可见对象停更；车辆残骸/倒木/大弹坑定期裁剪并保留碰撞与视觉一致性。0.84.0 起战斗开始前分阶段预生成命中特效模板并预热弹道复用器，避免首次开火时卡顿；当帧压力超过约 0.55 时跳过远处特效与乘员美术的常规更新，压力缓解后再恢复。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 19. 世界地图与场景 {: #system-19 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>世界地图与场景</strong><small>2 个分类 · 9 个细分机制 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="MapAuthoring.md">地图与布局</a><small>`map` 条目、布局 JSON、资源要求、坐标规则与排错。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>地图框架与路网</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>战场与路网</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">地图由地形高度/掩膜、路网折线与节点、建筑盒体、道具、战术节点及目标点组成，运行时按地形、建筑、路网与目标分步构建。载具寻路在带宽度、地表类型、阻挡点、转弯半径和抓地力的路网图上做 A* 路由，按路面宽度与轮/履距判断可通行性，并惩罚急弯、低附着与需掉头路段；不同地表改变干湿抓地与滚动阻力。道路/节点/建筑/道具数量受预算限制，越界、缺路网或出生点重叠会在加载时被拒绝。0.84.0 起地图可提供战术节点数据供 AI 生成占领掩体、侧翼路线、狙击观察、安全退路、车体隐蔽与转角探头 6 类点位，格距按地图对角线/32 自适应在 10~32 m；小队出生位上限扩到 5 条，边境小镇、诺兰斯军事机场与综合试验基地已配 5 条部署位与侧翼路线。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试验地图工具</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">当前版本不提供独立的地图编辑工具，地图由预置场景与数据驱动；运行时加载器负责校验边长 50~4096 米、路网节点不超过 4096、道路不超过 8192、建筑和道具各不超过 512，并要求至少 2 个节点、2 个不重叠出生点与 1 个目标点。道路按 3 项（节点对与宽度）、建筑按 5 项（位置、朝向/高度、尺寸）、其他地物按平面坐标校验；缺失、越界、格式错误或预算超限会返回明确错误并停止开局，校验通过后按地图修订生成并复用预览、地形、寻路与小地图缓存。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>区域地图</strong><small>7 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>边境城镇</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">边境小镇 0.84.0 重做为 580×520 米（边界 -290~290 × -260~260）、约 301,600 平方米的欧洲历史老镇与冷战边境口岸战场：东西两侧各 5 条入城部署位，中央教堂集市广场（单点 A 据点半径 27 米，位于 0,-4），共有 56 座建筑（钟楼教堂、水塔、市政厅、火车站、2 座可穿行钢架货运仓库、2 座破口谷仓等）、42 件固定道具（混凝土路障、巨石群、捷克刺猬、货车厢、龙齿、卡车/装甲车残骸、喷泉纪念碑）、35 条道路、6 块农田、23 处树丛与约 77 件可破坏道具。北翼河道中心线为 -142+13sin(0.0145x)+5.5cos(0.03x-0.5)，半宽约 9.8±1.1 米并在桥附近收窄最多 1.6 米，水位 -0.35 米，水深由河床地形高度与水位之差决定（无固定水深上限）；石砌双拱主桥位于 x=8、z≈-135.18，桥面顶面 1.85 米，桥体宽 13.6、长 20.4 米，两端各 9.6 米斜坡；上下游两处宽 18 米浅滩可涉水（西浅滩 x=-132、z=-155.6，东浅滩 x=142、z=-135）；涉水时若车底高于水位 +0.22 米不计水深，否则按 深度×(0.35+0.032×车速²) 限幅最大 3.2 m/s² 减速，水面有 8 槽尾迹与喷溅。南翼为边境检查站、货车、可穿行货运仓库与农田绕后路线；另有 4 处混战角点出生位与 8 个巡逻点，支持 3v3、4 人混战与 4v4/5v5、6 种天气与 4 个时段。可破坏道具共 10 类 77 件：路灯 16、木栅栏 16、石砌矮墙 10、沙袋墙 7、电线杆 6、补给箱 5、燃油桶 5、路牌 5、检查站闸门 4、公园长椅 3；木栅栏/石砌矮墙/补给箱/燃油桶/沙袋墙/长椅被撞后碎裂消失，检查站闸门/路灯/电线杆/路牌则倒伏 86°（0.42 秒内前移 0.45 米、下移 0.1 米，路灯同时熄灭）。车辆水平速度 ≥0.75 m/s 且与道具水平距离 ≤道具半径+2.05 米、高度差 ≤3.6 米、车速达到该道具 0.8~2.2 m/s 最低阈值时撞毁，撞毁推力按车速×0.55 限幅 2.5~9.0 m/s；车重 >1000 kg 时撞石砌矮墙/沙袋墙/电线杆损失 3.5% 水平速度，其余损失 1.4%。弹丸直接命中即摧毁并沿法线反向施加 6.5 m/s 推力；爆炸摧毁半径为 max(3.2, 爆炸半径×1.15)，在半径+道具半径一半内施加向外推力，速度按 (1-距离/(半径+1))×9 限幅 3~9.5 m/s。碎裂道具每件生成桌面 6/移动端 3 个碎块，全场同时上限桌面 24/移动端 8 块（盒体 0.36×0.22×0.28 米，重力 14.5，寿命 1.1~1.8 秒，最后 0.45 秒缩小）。道具按 24 米空间分桶；加载时碰撞体位于支撑层|场景专用层且掩码 0，摧毁后移除碰撞并释放节点。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>灰湾街区</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">灰湾城区为 247×247 米、约 61,009 平方米的城市战场，双方出生区位于北侧与南侧，中央新城大道十字口连接商业前广场，西侧为商业街，东侧为停车区与施工区，高楼与次路形成多条穿行路线；单点 A 据点半径 16.5 米。可用 5 种天气（晴/大雨/雷雨/阴天/雾）与 3 个时段（正午/黄昏/夜晚），默认晴天，双方为红军/蓝军，地貌为白昼城区。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>军用机场</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">诺兰斯军事机场为 520×460 米、约 239,200 平方米的机场战场，双方出生点分列西侧机坪与东侧机坪，中心为主跑道中央坪，设 480 米主跑道、南北平行滑行道、拱形加固机堡群、可穿行钢架维修机库、指挥塔台与直升机停机坪，外围为丘陵空域；单点 A 据点半径 24 米。可用 5 种天气（晴/大雨/雷雨/阴天/雾）、4 个时段（正午/黄昏/夜晚/清晨）与 3v3、4 人混战、4v4/5v5 模式，默认晴天；0.84.0 起提供 5 条部署位，并在北/南滑行道各设一条 AI 侧翼路线。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试验场</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试车场为 256.7×236.7 米、约 60,760.9 平方米的开阔试车区域，双方各 3 个出生位；设 5 组 28/55/78/110/148 毫米装甲靶、8 段起伏悬挂测试带、约 3.85 米高台与倾角约 0.235 弧度（约 13.5°）的上下坡道，并以道路、林带、围栏、棚屋和障碍路线划分测试区；单点 A 据点半径 23 米，可用 3 种天气与 3 个时段。另设 520×460 米、约 239,200 平方米的综合试验基地战场：东西两侧环道出生区、中央试验路口据点，支持 3v3、4 人混战与 4v4/5v5、6 种天气与 4 个时段，0.84.0 起配 5 条部署位与北/南环道两条 AI 侧翼路线。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>破碎前线</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">破碎前线为 242×290 米、约 70,180 平方米的炮火摧毁战场，双方出生点分列北侧与南侧，中央为无人地带；交战路线可沿焦木林侧翼突进、绕行密集弹坑或从碎石高地展开争夺，场内分布焦木、断墙、弹坑、残骸与掩体；单点 A 据点半径 17 米。可用 4 种天气（晴/大雨/雷雨/阴天）与 3 个时段（正午/黄昏/夜晚），默认晴天，双方为红军/蓝军，地貌为白昼废土。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>冬季林地</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">凛冬林地为 242×290 米、约 70,180 平方米的雪地战场，双方出生点位于北部林缘与南部雪原，中心为林间岔路；弯曲乡道穿过针叶林与开阔雪原，岔路向南通往积雪木屋，远处为连绵雪山，场地有积雪、结冰路面、倒木与掩体；单点 A 据点半径 17 米。可用 6 种天气（晴/大雨/雷雨/阴天/雾/雪）、4 个时段（正午/黄昏/夜晚/清晨），默认阴天，双方为红军/蓝军，地貌为冬季林地。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展会建筑</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展会建筑为约 84×144 米室内展厅加约 140×48 米室外铺装区：中央为带舞台、屏幕与玻璃幕墙的交流大厅，两侧 A/B 展翼各 5 个展位（共 10 个），展位含桁架、灯架、标识牌、背板、展牌和展示台；场内有入口、休息座位、室外低速展示道（标示 13 km/h）与动态展示区，并提供绿化景观。建筑使用独立 ExpoHall 音频总线与大厅混响；展位可随配置、展车和道具重建。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 20. 生涯与企业经营 {: #system-20 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>生涯与企业经营</strong><small>3 个分类 · 6 个细分机制 · 3 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CareerResearchEconomy.md">生涯、科技树与经济</a><small>每日时段、企业等级、经营规则、科技树与型号研发费用、经济边界。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ProductionContractsMarket.md">生产、合同与市场经营</a><small>样车登记、工厂产线与材料、工单、合同交付结算、公开市场与兵工供货。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="TrialsExposCompetitionsResearch.md">试验、展会、竞赛与自主科研</a><small>试车任务与记录、展会与设计评选、企业竞赛、自主科研与经营里程碑。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>企业治理</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>公司架构与规则</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">生涯以公司账本统合现金、研发点、声望、员工、设施、合约、库存、样车与设计档案，时间由“第 N 日 + 8 个时段”推进（每时段为一次结算与排程刻度），合同期限、工资、交期与年龄都以此时段计。开局可选专注建造、标准经营、深度模拟或自定义：初始资金分别约 30 万、7.2 万、4.8 万/自定义，另有新合同收入倍率 0.8~2.0、研发点倍率 0.75~2.0、采购周期 0~4 时段、生产效率 0.75~3.0、薪酬维护与交期压力 0~1.5、同行竞争 0.5~1.5，并可开关自动采购质检、缺料/待检/低资金暂停、经营救济、连续欠款 7 天破产重整、年龄推进与正式出击伤亡。经营账本记录每笔收支来源、资金警戒（低于约 2500 或存在欠款）、到期提醒与企业新闻，所有收入/研发/声望按来源分账并与难度、声誉、信任挂钩。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>人力与岗位</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">员工有设计、采购、制造、检验、试车、销售、管理、教员、顾问 9 类岗位，每岗对应日常职责与持续收益：设计降样车费、采购降材料价、制造加快加工、检验减少返工、试车负责台架验收、销售提高询价吸引力、管理降低维护、教员提高培训、顾问降低工装支出。员工含姓名、年龄、日/夜班、岗位、1~5 级、日薪、体力/疲劳、信任、健康/伤情、专长与在职状态；可招聘、转岗、排班、培训（花费 ¥500、上限 5 级、日薪 +8、需等待上次培训结束）、解雇与疗养。岗位技能与等级参与采购议价、生产速度、返工率、测试判定、客户评分和事件台词，夜班/疲劳会影响效率与失误。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>研发与产业</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>科技研发</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">科技树分车体与材料、防护技术、武器技术、弹药技术、动力与传动、行走机构、电子与观瞄 7 条主干，跨早期工业、二战工业、冷战早期、冷战中后期、现代工业、先进工业 6 个时代，共 76 个节点；每节点有前置节点、时代、分支/子类、资金与研发点成本、解锁的部件/材料/外形/功能，部分节点（如复合防护、反应装甲、主动防御、模块化结构、制导武器）需同时满足技术与设施条件。初始开放 H01、P01、W01、W02、A01、D01、G01、G04、F01 共 9 个基础节点，玩家可投入资金与研发点逐项解锁，或通过自主科研项目、装备研发和制造线积累研究进度；节点解锁后开放对应母胚、材料、APS、制导弹药、模块化装甲和招标资格，节点进度会作为合同和竞赛的技术门槛；F02 备用供电开放组合蓄电池与车载发电设备，早期铅板电池、标准野战电池、紧凑密封电池与小型附属发电机属于初始可用件。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>采购与市场</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">采购与市场分为公开市场、工业供应链、APS 主动防护采购、制导武器采购和模块化装甲采购：公开市场以约 8 天为开放周期刷新客户问询（询价受客户预算偏好、产品性能指标、价格/价值比、销售与声誉、产品覆盖度影响，单次约 1~6 辆，小型客户支付意愿约 1.03 倍、大型约 1.15 倍），可报价、还价、接受或放弃，逾期问询失效；材料与部件按件计价、有交期和批量折扣，允许提前储备与替代。工业市场随时代放出竞争对手车型与升级版本（量产/发展/后续/制导衍生/行走改进），影响客户需求、竞标与新闻；采购项目清单按吨位、武器、制导、装甲、机动与成本上限设资格，分原型、现役升级、联合研制、采购、竞标、分期供货、后续追加与换代等任务，需满足技术节点、指标与预算才能投标/中标，未中标或超期会损失保证金/信誉。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>生产与经营</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>工厂与工单</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工厂以工位/产线、仓库存量、工单和质量检验组织生产：初始至少有 1 条总装线，产线可升级、暂停、切班次与排序；工单记录产品/部件、数量、材料清单、领料、工序、工时、人工费、设置/工装费、报废/返工与交期，缺料、待检或低资金时按规则暂停。生产耗时由工序数、质量/吨位/设备数和有效产能决定，制造岗位、产线等级与效率倍率会加速（约每级工位 +35%、制造技能每点 +6%），批量 ≥3 有约 7% 人工折扣，使用库存余料/回收料有折扣，外协会增加约 22% 成本。完工后自动进入尺寸/接口、总装复核和台架检查，合格入库并记录成本、序列号与可追溯件；不合格返工，订单逾期扣信任/付款；生产与样车费用计入现金账。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试验与竞赛</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">自主试验（台架、路试、涉水、爬坡、射击、装甲、环境）按首次通过、刷新纪录、常规完成发放现金/研发点/声望（如首次通过约 950/12/3、刷新约 540/9/1、常规约 240/3/0），以性能、可靠性和记录差值评分，失败可维修重试；正式战斗按有效参战、击毁/命中、占点和观测时长折算奖励，难度、时长（5/10/15 分钟）和胜负影响倍率（如基础 1400/9/0，胜利 +850/6/2，平局 +350/2/1）。企业赛事含地区装甲挑战赛、企业联合演习、装甲工业杯、城区车辆挑战赛、综合产品试验赛与年度冠军赛，规模 4/8 队、占点或淘汰、单轮 5~7 分钟、天气/地图/难度不同，按名次发奖金/研发点/声望；赛事按轮次淘汰并模拟对手分数，连续赛事间隔约 6 天，产品发布/改型、设计竞赛、技术授权与里程碑也会另发奖励。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 21. 营区与人员生活 {: #system-21 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>营区与人员生活</strong><small>2 个分类 · 5 个细分机制 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="WorkforceCampMedical.md">员工、军营与医疗</a><small>员工岗位与排班、聘任培训、营区时段与房间、伤情疗养与退役返聘。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>营区日常</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>营区总控与日程</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">营区时钟按“第 N 日 + 8 个时段”推进：清晨 06:00（起床洗漱、早操点名、早餐与医疗早查）、上午 08:30（装备整备、简报、车辆维护、训练与检查）、午餐 12:00、下午 14:30（检修、训练、康复、退休散步与荣誉室）、傍晚 17:00（归营、整理装备、车旁交谈与纪念馆）、晚餐 18:30、夜间 20:30（整理、相册、阅读与晚间护理）和深夜 22:30（熄灯、静养、值班），每日 8 个时段各自带光照、场景活动和 NPC 日程。营区总控按当前时段决定 7 个区域的开放与拥挤高峰（集合区、宿舍、装备室、医疗室、荣誉室、纪念馆、食堂），提示当前活动高峰与下一次高峰；可切换自由/生涯范围、推进时段、查看各项日程、房间容量与排队，并统一驱动灯光、人物、对话、工作台和界面刷新。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>营区场景与角色</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">营区是可自由行走与环视的三维生活空间：集合区/展示位全时段开放并陈列当前地面载具与航空器，宿舍有 8 床位，装备室设整备台与储物柜，医疗室有病床、护理区与康复器材，荣誉室有荣誉簿/退役证书/历代编制墙，纪念馆为静默缅怀空间，食堂有餐桌、饮水区与公告板。每名在营角色有固定日程、床位、座位、值班与活动点，会按关系、同车组、同乡/战友和当前时段选择同伴与话题；房间有容量与排队，拥挤时后来者等待或改去其他点。场景支持第一/第三人称观察、镜头推拉旋转、昼夜与天气光照、局部声景、交互提示和快速前往，人物会做行走、坐、站、阅读、维修、进食、训练、探视等动作。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>人员外观与工坊</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>服装与试衣</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">人物外观由 4 种体型基础、6 种基础配色、约 25 个外观/服装槽位和约 30 类选项组成，包括性别、体格、动作风格、头像角度、音调、肤色、瞳色、发型、发色、刘海/鬓角/发尾/挑染、胡须、伤疤、痣、二战/冷战/现代/航空上衣、裤装、头饰、内层、手套、面罩、背心、靴子、盔标、徽章、护目镜、耳机、护膝、附件、姓名条、胸挂、腰带、外层、鞋靴及纪念款配色。试衣间可旋转/缩放/切换三视图、换灯、做裸装与整装对照、年龄与表情预览，保存套装、套用到车组/营区/出击，缺件时保留基础外观并提示；服装分时代、颜色、材质与磨损，头部/脸部/身体/配件分别编辑，并支持批量换装与旧版外观迁移。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>造型与表演</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">造型工坊包含名册、人物、面容、穿搭、车组、履历、退役、纪念、声音 9 页，可管理全员肖像、编成车组、查看出击/受伤/荣誉履历、退役与纪念档案、试听音色与语音风格；支持多人阵列合影、6 种陈列排布、5 种镜头机位、8 种场景背景、6 套灯光与表情/动作预览，可保存照片并更新人物头像。姿势手册支持编辑骨盆、脊柱、胸颈、头、四肢与双手十指各关节的俯仰/扭转/侧倾，另含面部表情、视线与表情编辑字段；可选自动、镜头、下一位/上一位战友、搭肩、看向车辆等目标，并按站立/坐/蹲/卧/攀爬等基础姿势叠加偏移、手指握持与重心/脚底贴地，支持组合预设、撤销/重做、预览、放弃、检查点、导入与导出，单份数据上限约 24 KB。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>纪念与铭文</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">纪念系统把阵亡、退役与长期服役纳入营区持久记录：阵亡者可保留床位进入“阵亡纪念陈列”或“封存床位”，设置纪念物、遗物、留言与纪念牌，姓名/肖像进入纪念馆纪念墙与荣誉簿；退役者可保留床位或转入退役生活区，生成退役证书、履历、合影与铭文；重要战役、试验纪录和车组事迹可制作纪念牌、铭文与纪念册。铭文支持多种牌面/版式、墨色、字体、徽记、边框、日期与 1~2 行题词，渲染结果按缓存管理；悼念/纪念活动具独立时段、动作与静默交互，纪念馆内禁止喧哗/闲聊并采用低照度、低音量声景，退役/阵亡信息会进入档案与后续台词引用，但不会复用为普通 NPC。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 22. 乘员装备与野战 {: #system-22 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>乘员装备与野战</strong><small>2 个分类 · 5 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>乘员管理与装备</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>人员名册</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">人员档案记录姓名、年龄、性别、体格、外观/头像、音色、性格、背景、岗位适配、车组/车辆链接、加入与服役日、状态（在役、疗养、退役、阵亡）、伤情/部位后遗症、出击与里程、击毁/命中、勋章/纪念、关系与信任，状态变更会写入履历并触发营区日程、床位、对话和纪念逻辑。创建/招募时可指定姓名、性别、年龄、体型、肤色、发型、瞳色、音色与初始岗位，默认男性 32 岁、身高 176 cm；车组按驾驶、车长、炮手、装填、通信等岗位校验资格与伤情限制（如腿伤禁驾驶/主飞、臂伤禁装填、头部伤禁炮手），可保存预设、复制外观、批量编组、查看肖像与履历，阵亡确认后才从在役移除并进入纪念流程。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>装备与装具</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">单兵装具使用 25 类槽位与 6 大分组：防护（背心、护肘、护膝）、携行（携行具、腰带）、头面（帽盔、耳机、护目镜、面罩、围巾/头套）、手部（左右手套、左右腕表、左右戒指）、挂件（左右胸挂、左右腰挂、导轨、令牌/夹扣）与配饰；分二战、冷战、现代、日常 4 个时代和多系列成品，按体积/重量计入总负荷和车辆总重/重心。不同装具耐久/磨损、颜色、伪装、附件安装位和功能不同（通信、防尘、防雾、夜视、携弹），整套重量约 2~15 kg，超重会降低奔跑耐力与移动速度；可保存多套预设、按任务换装、修补/替换损坏件，旧版槽位和库存自动迁移，负重会按乘员姿态/座位偏移反映到车辆载荷。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>出击与通信</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">出击前为每个座位选定乘员与着装、检查载具和弹药，记录计划与任务；登车按“走向踏点→抓稳扶手→攀爬/开舱→转身对准→俯身过舱→落座”流程完成，若离踏点过远、车门/舱盖受阻或车辆未停稳则拒绝并提示；上/下车过程中乘员暴露并会受伤害，落座后绑定座位、武器站与通信内话。通信分为车内乘员内部语音/提示、车长无线电与外部队友/指挥消息，重要事件（发现目标、装填、命中、受损、起火、成员伤亡、请求支援、确认/否决、撤离）按角色优先队列播报，支持车内外总线切换、音量/字幕/耳机模式；乘员失能时停止发言，由存活成员接替岗位并更新座位/操作权限。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>野战与医疗</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>野战行动</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车外行动按位置与状态切换：在车内、选择座位/出口、翻越、着地行走、失能倒地；离车后实体有站立/蹲/匍匐/倒地/翻越/攀爬/上下车等动作和上下车负重转移（基准约 82 kg）。步行速度由姿态、负重、伤势和地形决定，能上下斜坡/台阶/梯子、涉水、翻越低矮障碍、俯身通过舱口，进入舱门需检查出口宽度、扶手、踏点、装甲隔断与碰撞，车辆移动中离车会被拒绝；暴露角色可被枪弹、破片、爆压、火焰与车辆碰撞伤害，命中按 11 段胶囊体判断：头、髋—胸、胸—颈、左右上臂—前臂、左右前臂—手、左右大腿—小腿、左右小腿—脚（半径约 0.05~0.16 m），近距命中阈值约 0.12 m，口径/速度决定创伤严重度；失血、疼痛、休克与治疗会改变行动能力，倒地后可由他人拖拽/背上车。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>医疗照护</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">受伤成员按健康值进入不同护理时长：约 ≥88 无需疗养，70~87 约 3 个时段，46~69 约 8 个时段，22~45 约 16 个时段，低于 22 约 24 个时段；疗养期时间以每日 8 时段计，记录受伤时段、预计归队时段、当前健康恢复进度（每天/时段回复健康）、护理与用药安排，康复约按每 1 点健康需 2 个时间单位计。腿部受伤限制驾驶/主飞，左右臂伤限制装填，头部伤限制炮手；治疗包含止血、包扎、夹板/支具、输液、镇痛、清创与手术，不同部位有不同恢复时间与后遗症。病房可探视、交谈、换药、休息、坐起、使用拐杖/吊带/护具/日记，转床、入院、出院有过渡动作；归队后保留旧伤/限制与复健进度，恶化或未及时照护会影响出击与生涯结算。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 23. 展会与展示空间 {: #system-23 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>展会与展示空间</strong><small>3 个分类 · 6 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>展会运行</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展示与交换</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展会支持展位车主对外提供五种内容：外观、内构、装甲、蓝图与基础参数；外观与蓝图可直接拷贝，其余需按权限授权。交换采用加密分片传输（单帧约 24 KB、上限约 6 MB）、只允许本人发起或授权转发，收到后缓存为公开模型供其他访客查看；若设计禁止再分享、仍含缺失模组/挂起内容或校验失败则拒绝。交换副本重命名为“车展副本”、标题限约 18 字、作者限约 24 字，记录原车 ID/作者/名称以便追溯；可对展位申请交换、接受/拒绝、撤回或取消授权，并提示相同模组/版本校验失败。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展会驱动</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展会为最多 10 人（含观战/讲解员）的多人展区，每人占一个展位，可布置展车、展位主题与讲解页，系统同步入场、展位、位置/朝向、速度、表情动作、展车公开数据、权限与讲解状态。人物支持说话、站立、行走/奔跑（最高约 6 m/s）、蹲下/躲藏、挥手、敬礼、点头、鼓掌、竖拇指、指向、抱臂、弯腰、整理衣装、插兜、伸展、修理、喝水等约 15 种单人动作及握手、击掌、互相敬礼、并肩合影、共同查看等 5 种双人动作；离目标约 2.5 m 内可交互，同区域约 15 m 内可交谈，讲解可开始/暂停/结束并同步重点。展位可编辑布展、动作、讲解、机械、车组、授权与动态 7 类页面，展车可启动舱门、发动机、轻轰油门、车灯、炮塔、火炮俯仰、指挥塔、观瞄与旋翼分度。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>军械展厅</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展厅装配与布局</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展厅以中央大厅与 10 个展位（每侧 5 个）构成，每个展位可自定义 8×8 网格上的展台模块（最多 6 个，含类型/槽位/朝向，槽位不可重复），并选择地面、主题、颜色、标志各约 5 档，以及灯光、栏杆、背景板、屏幕开关；展台模块类型约 8 种，朝向 4 档。展位布置数据随房间同步，系统校验占用格、朝向、边界与展车尺寸，自动为展车选择不压走道/邻展的停位与安全站位；同一区域可进行讲解/参观，展车展示会按车型尺寸缩放并限制最大占位，支持保存多套布局、复原默认与在线切换。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展厅演出与导播</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展厅与工坊提供演出/录制模式：可按时间轴播放车辆总装、拆解、换装/改型对比、车组登车和灯光/走位编排，支持影片模式、实时模式与混合模式、多机位、约 60 秒标准时长和 0.5×/1×/1.5×/2× 速度，镜头可手动漫游、编辑关键帧、切换机位、推拉摇移、景深与不同画面风格；导出 MP4 影片或 PNG 静帧，可选车间实景、透明 PNG、深色纯净、浅色工程图等背景，支持自动隐藏界面、字幕、署名、配乐/音效开关。改型对比把左右两辆车按系统/位置匹配，差异评分为中心距离 + 0.31×尺寸差 + 类型差 0.76 + 父子差 0.23，可用滑动擦除过渡与高亮显示新增/移除/改动部件；查看与导出提供制造过程、拆解展示、改装对比、摄影与导出等章节跳转，支持跳过转场、逐帧检查、电影遮挡、车辆分解、工程蓝图与减少动态效果。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>展示与整备空间</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展厅与整备</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">锻造展厅把车辆按全部系统、装甲、外部附件、行走机构、动力与散热、武器、弹药、观瞄与电气、驾驶室、内部结构 10 类浏览，支持剖切/隔离、直接操控（旋转、平移、缩放）、拆装、重装、喷漆/涂装、检查焊缝/铰链/转轴/履带片与装配顺序；编辑网格精度 0.001 m，可记录检修点、检查流程、可动机构（炮塔旋转、火炮俯仰、舱盖开合、轮履转动、悬挂压缩）和部件标记，用于展示和解说。整备间可向工坊借用场景但保存并恢复原相机/灯光/载具状态，切换进出整备/展示时平滑过渡镜头、隐藏 HUD、恢复焦点，避免破坏原车间或比赛中的车辆状态。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>机库界面</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">机库以可旋转/缩放/平移的 3D 展台展示当前载具：俯仰限约 0.04~1.12 rad，镜头距离约 5.5~24 m，焦点限制在约 x -15.5~15.5、y 0.8~8.3、z -18~18 m 的包围范围内，相机 FOV 约 51°、近裁 0.15 m/远裁 260 m；默认俯仰约 0.22 rad、距离约 18.8 m、焦点约 (0,2.8,-1.5)、偏航约 -0.52 rad。支持鼠标拖拽旋转、滚轮/双指缩放（约 ×0.9/×1.11）、平移速度约 11.5 m/s、触摸双指缩放、预设构图/重置视角；界面显示载具名称、类型、吨位、成员、涂装/展示信息与操作入口，可切换灯光/背景/画质、隐藏 UI 截图、编辑涂装与展示参数、直接进入兵工厂/工坊或返回主菜单，并处理载具未就绪/缺失/加载失败提示。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 24. 音频与语音 {: #system-24 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>音频与语音</strong><small>3 个分类 · 6 个细分机制 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="VisualsAudioLocale.md">视觉、音频与本地内容</a><small>`theme`、`audio`、`music`、`voice`、`crew_look`、`crew_head`、`livery` 与 LOCAL。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>载具与战斗音频</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>引擎与车辆循环</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车辆与航空器声音由发动机、传动、行走和气流循环分层混合：发动机按转速、负载/油门、挡位、温度、进气增压、启动/熄火、故障（缺缸、回火、断油、过热）、是否冷启动和室内外位置调制音高、音量与滤波；电动/混动有电机啸叫与逆变器音，履带/轮式分别使用4类履带带片/销齿/橡胶/重型循环，按左右履带速度、负载、轮位、地面材质和悬挂冲击驱动，换挡音高约 0.94+0.028×挡位，悬挂冲击冷却由约 0.75 秒缩至 0.23 秒、强冲击才播放闯障声，弱冲击为吱响。外部循环最远约 68 m，座舱内使用独立内耳混音并叠加结构共振、座椅/舱壁隔音、头盔低通和呼吸，车辆受损后增加金属摩擦、漏气与异响，语音/爆炸等瞬态事件会让循环侧链压低。0.84.0 起非本地、处于最低模拟分级（离屏超过约 16 m 或距镜头超过约 116 m）的车辆不再播放远程引擎循环，仅保留玩家本地载具与近景载具引擎声。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>枪炮与战斗音效</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">射击音按 4 层（机械击发/炮口爆音/膛口燃气/尾部超压或回波）叠加，每层按口径、装药、初速、炮管长度、是否带制退器、室内/车内容积和距离混合，提供近距干声、远距低频延迟与多方向反射；不同武器（主炮、自动炮、机枪、迫击炮/榴弹炮、导弹发射、APS 拦截、弹着）各有独立音色与尾迹/破空/命中层。最多同时约 4 处开火、4 枚制导飞行、16 个语音播放器；轻命中触发间隔约 160 ms、模块损坏约 120 ms、战报最远约 520 m、事件队列约 24 条，避免同帧叠爆削波。枪声向座舱/车外总线分配，远距做空气吸收与低通，室内混响按舱室体积计算；弹壳落地、炮闩开闭、装填机、炮塔电机/方向机、履带和悬挂金属声随动作和转速播放，观察距离约 180 m 内可辨关键机械声。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>乘员语音</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>通用与英语乘员</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员语音覆盖车长、驾驶员、炮手、装填手和无线电员 5 个角色，按事件表配置角色、优先级（0~3）、情绪（平静/警觉/紧张/激烈）、冷却与是否允许打断；含就绪 4 类、变化台词约 14 类、命中结果 5 类及战斗开始、发现/丢失目标、装填/弹药、受损/起火、部件故障、APS、击毁/胜负、请求支援等约 40 个事件。语音按角色与当前成员缓存（约 16 条 LRU），同事件在冷却内不重复，低优先级让位高优先级；支持外部乘员呼叫/下车检查/下车开始 3 类外部事件、车内外总线、无线电滤波、字幕和音量独立设置，语言包可热切换并最多保留 4 套缓存。台词受情绪、伤势、技能和性格影响，失能/阵亡成员不再发声。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>日语语音</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">日语乘员库含 8 个音色（4 个女声、4 个男声），每名角色可设置音色、基准音高、手动/自动年龄音高、音调 -3~+3、情感强度 0~2（克制/标准/外露）、说话习惯 0~2（自然/简练/主动回应）、年龄感 -2~+2 与是否冻结年龄。默认情感强度 1、习惯 0；年龄变化按（当前年龄-创建年龄）÷25 计算并限幅 -0.5~1.5，约 0.45 权重作用于音色、音高与语气，冻结后不变；紧急事件（击穿、起火、弹药架、成员伤亡等）提高语速/音量并抢占普通播报，庆祝事件（击毁、命中、胜利、占点）允许外露表达。压力值 0~100，被击穿约 +42、其他受击约 +24 并随时间回落；闲聊冷却按关系约 16~24/24~36/38~54 秒；语音缓存约 32 条/2.5 MiB，车内带独立总线效果。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>俄语语音</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">俄语车组采用左/中/右三声道总线分离车长、炮手/装填与驾驶员/无线电的座位声像。角色压力偏移为车长 -9、驾驶员 +4、炮手 0、装填手 +12，个人压力按“总压力 + [角色偏移 + (100-健康)×0.21]×平滑阶跃(5→43)”计算，受重伤、起火、弹药架、击穿与连续受击提升；呼吸/喘息随压力加快（周期约 4.6 秒缩至 1.33 秒，音量约 -20 至 -9.5 dB），冲击短音分严重 -5.5 dB/普通 -9.0 dB，音高约 0.89~1.09 浮动。严重事件含残骸、灾难/殉爆、弃车三类收尾台词，轻微事件含装填开始、开火、发动机运转、接触确认、目标丢失、维修开始 6 类，装填完成按成员/武器切换专用片段；台词按角色与压力挑选，失能后消失并切换到存活成员。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>环境音频</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>雨声音频</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">雨声由基础雨幕、阵风、按地面材质切换的雨滴纹理与雨刷/车顶/车窗/水洼/排水等附加层组成：基础雨幕按降雨强度调音量与亮度，阵风风速将风速÷13 限幅在 0~1.2，车辆移动时路面/雨滴层按(|车速|-3)×0.035（限 0~1）放大并随离观察点约 32 m 衰减；地面分软土、硬地、金属/车顶、植被、雪、水等，分别触发软雨、硬雨、敲击、水滴、压雪与泥水声。室外环境总线为 3D/区域混音，座舱内过滤为隔窗闷响并叠加雨刷刮玻璃和车顶雨点；另有雷声随雷电强度随机方位、湿度/积水驱动水花、履带/车轮带水与风啸、树叶/帐篷拍打和建筑滴水。雨刷按速度/间隔控制声型，声场每约 0.24 秒重新探测遮挡与室内外状态，天气切换/进出掩体平滑过渡。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 25. 界面与平台 {: #system-25 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>界面与平台</strong><small>3 个分类 · 7 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>战斗 HUD 与仪表</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>HUD 组件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">战斗 HUD 以约 1260×700 为参考、可缩放 0.75~1.5 倍并避开刘海/安全区；触控与仪表布局共约 22 个可重排控件（雨刷、行驶摇杆、开火、瞄准镜、自由视角、制动、发动机、弹药、切炮、齐射、机枪、维修、灭火、舱门、烟幕、烟幕组、测距、直射/曲射、导弹架展开、悬挂姿态、自主车组、命中回放窗），提供标准触控与模拟仪表两套位置/尺寸和旧版几何。HUD 三档（精简/标准/工程监测）控制显示密度；组件涵盖车辆与炮塔方位、车速/转速/挡位、油电/温度、弹药类型与余量、装填进度、测距/倍率、瞄准分划、目标/友军标记、小地图与出生/占领区、车组与模块健康、受损/起火/失衡警告、得分/时间/观战信息；命中回放窗可按比例缩放并支持触控按钮/长按/滚动与键位提示。0.84.0 起乘员状态面板用紧凑字样显示“健康 100%”“72 BPM”等生命值与心率，瞄准镜与车组面板对圆形刻度/仪表线改用批量折线绘制以减少每帧绘制调用。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>桌面 HUD</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">桌面 HUD 采用深墨绿底与暖金强调色（底 #151c1e、轨道 #1b2426、面板 #222d2e、边框 #40504d、正文 #f0f0e8、次要 #b6c0b9、强调 #dbb273、半透明 HUD #192222e8），行高 31、仪表留白 74；支持鼠标/键盘快捷键（视角复位、驾驶员/车长观察、循环观察方向、观察动作、炮手镜/自由视角切换、弹着提示、测距与清除、直射/曲射、舱门、发动机、车灯、部件视图、主动防御开关/待机、双联射击方式、自动武器重新供弹、命中间距）。界面分驾驶/车长/炮手/装填/无线电面板、分格燃油与弹药槽、装填细线、车况清单（13/15/26/27 等检查项）、目标/测距/火控读数、罗盘/角度、交战记录与提示；全局快捷菜单可切天气/时间/画质/观察与乘员自主，信息可折叠或按 HUD 档位隐藏。0.84.0 起全局菜单的气象/时段改为“气象与光影”子菜单，用统一快捷气象与时刻选择；底层仪表刻度、网格与目标连线改为批量绘制。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>移动 HUD</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">移动端采用横屏全屏与安全区布局，默认隐藏系统栏并拦截返回键避免误退；提供虚拟摇杆、开火/瞄准/视角/制动/烟幕等可重排触控键、双指平移/缩放镜头、自动/手动观察与紧凑仪表，适配小屏/刘海/圆角/不同 DPI 与 UI 缩放。Android 渲染器可选自动推荐、Mobile Vulkan 或 Compatibility，自动依据设备能力与 Vulkan 版本推荐，失败时回退；支持三指/长按手势、触控提示与无鼠标流程，性能低时降分辨率/阴影/粒子但保留关键 HUD。移动端与桌面共用 HUD 数据模型和键位语义，提供触控诊断与一键导出诊断报告、横竖屏切换提示、稳定帧率模式和休眠/恢复处理。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>菜单与流程界面</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>主菜单与启动</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">启动流程含约 584×312 的入场舞台（心电/心跳与标题动效）、版本修订与授权/隐私政策提示，随后进入主菜单，入口包括生涯模式、自由模式、试车/训练、工坊/兵工厂、军营、展会/联机、设置、模组管理与退出；显示登录/授权状态、版本号、更新公告、未保存草稿/恢复提示、首次进入工坊的引导和外部分享文件提示。进入生涯/工坊/战斗/展会等场景时用加载屏展示当前阶段与提示、后台预加载并在完成后转场；场景切换前记录性能阶段、释放旧场景、挂起缩略图/大资源，返回时恢复焦点与状态。主菜单处理窗口缩放、全屏/渲染恢复、低内存/安全模式、异常退出后的恢复选项、Android 返回键、退出保存确认与错误弹窗；发布/访问提示约以 2026-12-25 修订记录，点击可打开隐私政策。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>设置与偏好</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">设置按图形、显示、音频、操作、界面、游戏组织，并以可折叠分组显示；音频默认音乐 1.0、车辆 0.9、武器 0.93、环境 0.72、界面 0.78，乘员语音上限 1.3；灵敏度 0.45~1.8；桌面分辨率含 1280×720、1600×900、1920×1080、2560×1440、3840×2160 与窗口/全屏/无边框、垂直同步、鼠标 Y 方向、水平/垂直 FOV 50/59/65/72/80；界面可选 UI 缩放、字体缩放、命中镜三档、HUD 三档、字幕/乘员语音/字幕背景与语言。0.84.0 起画质内部档位为极低/低/中/高/自定义/极高/电影级/极致/自适应；桌面菜单顺序为极低、低、中、高、极高、极致、电影级、自定义（不含自适应），移动/非桌面菜单为极低、低、中、高、极高、极致、自定义、自适应，并以移动名称兼容/流畅/均衡/高清/自定义/超清/电影级/极致/自适应显示；可给制造车间、试车、战斗、制造展示、摄影 5 个场景保存独立覆盖，未覆盖用全局档；3D 渲染比例 50/60/67/76/83/90/100/115/125%（桌面非 Forward+ 另可 150%）；抗锯齿显式 9 项为跟随画质、关闭、FXAA、SMAA、MSAA 2×/4×/8×、TAA、FSR 2；自动时桌面用关闭/MSAA 2×/MSAA 4×，Forward+ 且开启 FSR 2 且比例 <1 时优先 FSR 2，否则开了 TAA 用 TAA；GL 兼容后端可选跟随画质/关闭/MSAA 2×/4×，其他非移动后端再加 FXAA/SMAA/MSAA 2×/4×，仅桌面 Forward+ 且无 RDNA1 保护时开放 MSAA 8×/TAA/FSR 2，移动渲染器仅跟随画质/关闭/FXAA/SMAA；RDNA1 保护（RX 5700/5600/5500、NAVI 10/14，Forward+ 与 Vulkan）禁用 SSR、体积雾、TAA、FSR 2 与 SSIL，改用分层雾、天空反射与 MSAA，切 D3D12 可解除；超采样后 >850 万像素或 Android 时强制 100%，8× MSAA 超过 420 万像素降为 2×，FSR 2 比例=100% 时回退 TAA，MSAA 与屏幕空间 AA/TAA/FSR 2 互斥；自适应档每 3 秒在 ≥90 帧采样后调整：平均帧时间高于 1150/帧率上限 毫秒时 3D 比例降 0.05，低于 1040/帧率上限 毫秒时升 0.05，范围 0.5~1.0；移动端自适应帧率在 30/45/60 间切换：帧时高于 1150/目标帧率 毫秒降档（12 秒冷却），低于 1050/目标帧率 毫秒升档（9 秒冷却）。另含 FSR 2 锐化、15~1000 自定义帧率、0~120 后屏限帧、实时性能监控（关闭/简洁/详细，默认 F8，可改 F6~F11）与流畅工作室模式；显示设置修改后 15 秒内需确认否则回滚；可保存方案、恢复默认并导出性能诊断。桌面帧率选项为跟随刷新率/30/45/60/75/90/120/144/165/180/240/360/自定义/无上限，移动端为跟随设备/30/45/60/90/120/144/自适应，切后台自动限到所设上限（0 为不限）。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>主题、皮肤与平台</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>主题与皮肤</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">界面主题按桌面/移动共用的深色工业风：背景 #141618、面板 #202326、接缝 #3a3d40、正文 #f0efe9、次要 #aeb2b2、强调 #e6bb78、良好 #a7c5a4、警告 #f3aa79、失败 #e77f74，并配成套图标字形与控件皮肤。字级缩放 0.875/1.0/1.125，整界面缩放 0.9/1.0/1.1；控件有按钮、分段/标签页、开关、滑杆、下拉、输入框、列表、树、表格、提示/警告/确认窗、标签徽章、进度/滑动条、分页、滚动区与拖拽把手，统一焦点、悬停、按下、禁用、选中与键盘导航样式。操作提示按通用、制造车间、战斗、兵工厂、观察者、界面、舰艇/试航 7 组显示键位/鼠标/手柄/触控图标，可重绑、调灵敏度并迁移旧键位；主题支持窗口透明/模糊背景、面板密度与触控放大，保证危险操作/警告的高对比度。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>平台兼容</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">当前主力平台为 Windows 与 Android，桌面/移动共用逻辑但 UI 与渲染策略分层：Android 启动全屏/沉浸、处理安全区与返回键、自动识别 ABI（arm64-v8a/armeabi-v7a/x86_64/x86）与 Vulkan 特性、在自动推荐/Mobile Vulkan/Compatibility 间选择并支持诊断回退；低内存设备采用更小的蓝图缓存（低于 6 GiB 约 4/16 项，否则 8/32 项），桌面 ≥8 GiB 用 16/72 项、否则 8/32 项。Windows 维护渲染器配置与恢复锁，支持 Forward+、Mobile 或 Compatibility 三种后端并在启动/崩溃后记录或回退，检测上次异常退出弹安全模式/恢复选择；窗口模式支持窗口、全屏、无边框全屏与分辨率/VSYNC/DPI 适配。0.84.0 起 AMD RDNA1 显卡在 Forward+ Vulkan 下自动启用稳定保护，禁用体积雾、屏幕空间反射与时域抗锯齿/FSR 2 并改用分层雾、天空反射与 MSAA，提示可切 Direct3D 12；非 Forward+ 后端也不启用体积雾、SSR 与 TAA。无头模式跳过转场动画与 UI（并按约定关闭声音），移动端处理休眠/恢复、音频焦点、触控与横屏切换；启动阶段、渲染后端、内存/线程与设备能力写入诊断。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 26. 网络与联机 {: #system-26 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>网络与联机</strong><small>3 个分类 · 5 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>发现与目录</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>服务器发现</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">联机房间有局域网广播与公开目录两条发现路径：局域网约每 1.8 秒发一次广播/查询（标记 armored-engineer-lan），约 5.5 秒无响应即从列表移除，单包不超过约 1200 字节，可发现等待、加载、战斗、结算、开放参观 5 种状态；公开目录约每 12 秒轮询一次、约 20 秒租约、请求超时 5 秒、响应上限约 384 KiB，公开/私人房间可控制是否列出，目录项含名称、主机、地图/模式/人数、状态、密码标记、延迟、版本/模组兼容、观战与 AI 补齐信息。房间容量约 10 人，战斗容量兼容旧协议为 4 或 6、否则 6，观战与 AI 补齐受总席位/战斗上限约束；中继与目录地址由发布配置提供，LAN 与中继连接会定期刷新并过滤过期、版本不符或被防火墙阻断的条目，玩家可手动输入地址/端口或从历史房间重连。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>协议与传输</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>协议与内容签名</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">联机协议版本约 6（展会房间类型 3），默认游戏端口 27180、发现端口 27179，单房最多 10 个连接；观察者席位记为 -1，随机环境/地图选项记为 -1，房间分享前缀为 ae-room:。房间最多 3 次出击、吨位预设 50/100 吨、最大 1000 吨，分房模式有无限制、标准 ±1.0、自定义区间三种，开始条件有未满员可开始、所有可用席位满员、AI 补齐后开始三种，模式含 3v3、4 人自由混战、4v4，房间状态 5 种。蓝图压缩包上限约 1 MiB、打包数据上限 256 KiB，简报包约 4 KiB、控制包约 48 KiB；开火/机枪/齐射等战斗事件带编号。兼容校验同时比对游戏版本、设计/协议版本、启用的模组及内容签名：部件、地图、规则三类各自生成 SHA-256 摘要，任何不匹配会阻止加入或要求同步；车辆还需通过吨位上限、分房区间与模组完整性检查。0.84.0 更新了三类内容签名（部件、地图、规则），房间规则比较新增气候对象；旧版 0.81.1 客户端与本版本不互通。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>传输与队列</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">传输支持 UDP 直连、局域网广播发现与云中继转发；中继单包上限约 1400 字节、约 3 秒保活、访客约 30 秒无数据回收，房间标识/密钥由约 16 字节哈希派生，中继按房间转发并做限流/心跳。通信提供可靠有序通道（房间、聊天、蓝图、阶段）与不可靠/有序通道（移动、姿态、战斗事件），高频状态可合并/丢弃旧快照；发送队列上限约 768 行、约 6 MiB、最长等待约 15 秒，超时/拥塞时丢弃低优先级或过期项并保守降速。加载超时约 120 秒，掉线重连等待约 12 秒，主动离房/转移/展会退出有约 140~180 毫秒宽限防止尾包丢失；连接历史写入本地配置（不含密码），可查看 RTT、丢包、抖动、上下行、队列与重传统计。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>大厅与对战</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>大厅与聊天</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">大厅支持创建房间、刷新目录、加入/输入地址/密码房、观战席与重连，房主可设模式（3v3/4 人混战/4v4）、3 次出击编成、地图/天气/时段（随机 -1）、吨位上限、初始积分、时间、分房、AI 等级/风格/数量、开始条件与观战人数；每个席位完成 3 辆载具/车组/涂装选择与合规校验（重量不超过上限、分房在区间、模组与内容签名匹配、设计可编译），准备/取消准备、切换出击次序、更换观战/队伍。房主可踢人、移交主机、修改设置（未开局前）、补 AI、强制开始/返回大厅/重开，游戏阶段含等待、加载、选车/部署、倒计时、战斗、结算、开放参观；同步房间聊天，展会分全体/附近/展位/讲解 4 频道，战斗中分全体/队伍（队伍仅己方可见），单条最多 180 字，支持 System 提示、静音、隐藏聊天与举报。0.84.0 起大厅天气/时段选择器改为统一气候库，显示气候摘要，并把选择后的 `climate` 对象随房间规则下发；地图可用天气/时段上限仍按旧整数映射检查。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>同步与观战</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">联机战斗以主机权威模拟 AI、环境、弹道、森林/倒木与弹坑，客户端上传输入并按约 45 ms 输入周期、65 ms 姿态周期、75 ms 野战姿态、150 ms 状态周期同步，输入有效约 400 ms（超时视为松开/中性），首次选车/部署约 20 秒倒计时，阶段依次为房间、加载、选车/部署、倒计时、战斗、结算与开放参观；主机按批次同步最多约 12 个弹坑/批、倒木与 AI 状态，客户端复制车辆约 21 项物理字段并做插值/预测修正，明显偏差时回弹到权威位置；车辆复制同时同步传动网络状态（挡位、接合、差速模式、低速范围、输出功率与转速）与供电状态（电压/电量/发电/负载比例/隔离与 APU），主机可执行 APU、次要负载与自动开关远程指令并回传状态。掉线保留席位约 25 秒并允许持票据接管，主机离房/超时进入恢复或回退大厅；观战支持自由、跟随、俯视与多目标切换，速度 8/18/36 m/s（慢/标准/快，可加速），显示蓝红剩余载具、比分与计时，被毁目标约保留 4 秒残骸视角，观察 HUD 可切目标/上一人、隐藏界面并记录战斗数据。0.84.0 起空缺席位的联网 AI 由主机专用代管逻辑统一决策，仍由主机结算并回传，不占用客户端算力；该逻辑沿用旧式 9 状态评分（执行任务/瞄准/换位/搜索/近距调整/撤退/维修/灭火/原地观察），共享新感知与火控，但不依赖离线七动作战术点图与小队侧翼调度；房间规则比较新增 climate 字段。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 27. 模组与数据扩展 {: #system-27 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>模组与数据扩展</strong><small>3 个分类 · 5 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模组包与契约</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>包格式</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模组包支持 json/png/jpg/webp/ogg/wav/mp3/glb/gltf 9 类文件，安装到用户模组目录；清单必须声明 API 与 Schema 版本（只能 1 或 2 且两者一致），API 1 包不允许脚本或权限，API 2 可声明脚本与权限，脚本必须放在 scripts/ 下且为 .lua 文本并同时申请 lua 权限。权限共 11 项：脚本、输入、HUD、观察、动画、音效、特效、事件、持久化、脉冲、开火；未知权限拒绝加载。单包上限约 40 MiB，ZIP 解压总预算约 128 MiB，单 JSON 上限约 4 MiB，最多约 2048 个条目/65 个文件；拒绝链接、加密、重复条目、越界或含反斜杠/盘符路径。合集包格式版本 1，一次最多导入约 64 个包、总展开约 192 MiB、清单最多约 128 个包描述；支持依赖/可选依赖/互斥与加载先后规则及语义化版本约束（大于、大于等于、小于、小于等于、等于与 ^ 兼容范围），缺依赖或版本/互斥冲突会阻止或标记。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模组运行时</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>运行时与目录</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模组运行时支持 device、launcher、component、event、service 5 类扩展对象，内置 switch、rotate、sensor、display、audio、particles、output 7 种设备；每辆车最多约 32 个活动设备/事件注册，每物理帧每车约处理 8 个设备，设备收件箱上限约 8 条，每个动作最多约 8 个输出/服务调用，事件队列上限约 32，射线查询每帧约 8 次。脚本沙箱按权限提供受控输入/输出，动作参数限制字典约 24 项、序列化约 4096 字节、文本约 128~160 字，设备延迟/间隔约 0.05~10 秒、组件最多约 12 个；错误会隔离并写回设备状态/HUD，不直接中断主机。数据目录含模板/语音/音频/音乐/乘员外观/头部/主题/涂装/贴花/特效等类型，部件与烟雾字段可扩展，设备/组件 schema 由包声明并校验文本长度、数值范围、默认值与字段数；电气类模组设备可声明 power_spec（待机/工作/峰值功率、峰值秒数、最低供电比、0~4 优先级、12/24/48 V 与 activity），运行时接入车载电网并按供电实况驱动，脚本输入通过 input.power 报告请求/实得功率、供电比率与限电原因；音频最大约 60 m，事件按订阅者分发，服务/设备输出按所属包权限校验。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>存档兼容</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">自定义设计/车辆/航空器/生涯/草稿存档记录所依赖的模组 ID、版本、加载链、设备参数与扩展字段，新增历史兼容与占位机制：缺少模组、模组被禁用或版本不满足时，把原始数据保留为“缺失模组草稿/占位”，在界面提示缺少哪些模组并阻止直接进入战斗或提供替换/忽略/修复选项，绝不静默丢失原始设计。标识符格式为小写点分层命名空间加冒号与条目名（命名空间每段小写字母/数字/下划线，条目允许字母数字点连字符），长度和路径受校验；版本采用语义化版本。载入旧版存档时按版本迁移旧槽位/旧字段，新增字段补默认值，无法迁移的保留原数据并给出迁移报告/错误；替换依赖模组后重新校验部件 ID、尺寸、挂载点与内容签名，必要时重建缩略图/缓存，保存时原数据可恢复。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模组战场与模板</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>模组战场</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模组可提供自定义战场，地图边长约 50~4096 m，路网节点最多约 4096、道路约 8192、建筑约 512、道具约 512；至少需要 2 个路网节点、双方各 1 个不重叠出生点、3 个目标点。道路项为 3 个数值（节点索引对/宽度），节点索引必须在节点表内且为整数；建筑为 5 个数值（位置、旋转/高度、尺寸），尺寸必须为正且坐标不超出地图半边长；其余地物按 2 个数值平面坐标校验。加载时按地图 ID 哈希生成可复用预览/场景缓存，分步构建地形与物件，生成高度采样、道路网、寻路、出生/目标方向、小地图与缩略图；地图可选高度源、纹理/资源须来自模组包并在预算内，缺失/越界/签名不符会给出明确校验错误且不会开始战斗。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>模板</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模组模板可在兵工厂/编辑器添加新的地面或航空器部件（车体/炮塔/炮/发动机/行走/装甲/观瞄/附件/外观等），也可在复制草稿后对官方或已有部件打补丁、改数值、替换模型、增加挂点/装甲/乘员站位/弹药类型。模板流程先复制为目标草稿而不改动原设计，逐项校验尺寸、质量、安装点/炮塔/炮盾兼容性、缺失必填字段、座位/舱室/视野/悬挂/动力匹配与冲突，再生成预览、缩略图与可读错误；可保存为本地模板/预设并共享，安装时记录依赖的模组与版本，缺失时进入占位/草稿而不是覆盖原车，模板应用与删除都可撤销。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 28. 性能优化 {: #system-28 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>性能优化</strong><small>2 个分类 · 4 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>预算与追踪</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>战斗预算</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">优化系统以约 60 FPS 的 16,667 微秒帧预算为基准，把常规工作分为约 320/75/95/145/145/65 微秒六类（日常 AI、乘员准备、乘员美术、环境、远距特效、HUD）；记录物理步与渲染帧耗时，压力取物理耗时 8500~15000 微秒与渲染间隔 21500~41500 微秒的归一化最大值，并按 0.1 向目标平滑；同一渲染帧间隔内含 3 个以上物理步时目标保底至少 0.8。每物理步额度为把“帧预算-物理平均耗时-(移动端 4700/桌面 3900 微秒)”限幅到 600~4200 微秒，再乘以随压力从 1 线性降到 0.5 的系数；每帧视觉额度从移动端 2200/桌面 3300 随压力降到 420，单帧上限约 4500 微秒。每物理步开头的前 2 个常规 AI 任务优先放行（仍从额度扣费，最低扣至 0），之后才受时间与额度约束；常规 AI 间隔至少 1 步（压力 >0.65 且远距时 2 步），其他常规任务间隔按 1+压力×3.2+远距 2，过期阈值分别约 0.06/0.14 秒；物理步内耗时超过约 12.5/11.5 ms 即拒收非过期新任务，压力 >0.55 时跳过远距特效与乘员美术的常规更新，压力 >0.45 时标记受保护帧。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>运行诊断</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">运行诊断缓存最近约 2400 帧统计，按 33/50/100/250/500 ms 分档记录卡顿尖峰、最慢帧、平均/累计耗时、帧间隔与峰值内存，保留约 96 条事件与启动阶段记录；7 个受保护区段为天气覆层与降水、天气高度射线、单车物理逻辑、弹道与命中结算、出击车辆装配、备车分帧装配、命中回放构建。逐帧剖析涵盖 7 段：车辆、悬挂、履带接地、行走视觉、武器变换、AI、弹道，窗口约 600 帧、事件上限约 4096；网络侧记录 RTT、丢包、抖动、收发字节、上下行、队列、控制包、线程耗时与收包/解包最大耗时，内存采样包含进程与引擎峰值；上次异常退出会留下截断轨迹供下次启动安全模式提示。0.84.0 起新增实时性能监控叠层：桌面用 F8（可改 F6~F11）循环关闭/简洁/详细；简洁模式在右上角显示最近 48 帧平均 FPS/帧时；详细模式在顶部中央显示近 1800 帧统计（1% Low 需 ≥100 帧，含 P95/P99、最大帧、>50 ms/>100 ms 帧数、物理/引擎/显存、渲染 CPU/GPU）与最近 145 帧曲线，并开始采集视口渲染耗时；Android 详细模式另有折叠按钮，每 2.5 秒采一次热档与 PSS 内存；监控叠层约 0.45 秒刷新一次，制造车间演示/导出/自动隐藏时临时隐藏；自适应档（或选自适应帧率）下每 3 秒且采样 ≥90 帧时调 3D 比例一档（帧时高于 1150/帧率上限 毫秒时降 0.05，低于 1040/帧率上限 毫秒时升 0.05，范围 0.5~1.0），Android 自适应帧率在 60/45/30 间按帧时高于 1150/目标帧率 毫秒降档、低于 1050/目标帧率 毫秒升档，冷却分别 12 秒/9 秒。性能诊断 JSON 的导出/复制/分享入口在设置页“性能与异常诊断”（不是监控叠层长按）；制造车间监控开启时离开工坊会自动生成快照。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>批处理作业</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>命中计算</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车体装甲命中/磨损几何支持按路线图批量计算，路线图少于约 48 条边时直接串行；边数足够且同时挂起请求 ≥3 时并行，并行 lane 数在 CPU 少于 8 核时为 2、否则最多 4，高核且挂起 ≥6 时启用 2 条装甲路线 lane；履带姿态单 lane 仅在有待处理项且启用 2 lane 或实例数大于 200 时并行。路线结果有效期约 4 个物理帧，按设计/路线版本、物理帧号缓存并在车辆/部件版本变化时作废旧结果，避免陈旧命中；作业可取消、等待、回收并复用缓冲区，按车辆批量分块处理（每块约 3 个），并行期间主线程继续其他物理任务，最终按顺序合并破片/磨损/部件伤害结果，保证同帧多次命中与串行一致。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>齐射计算</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">齐射计算先筛选可开火炮位，只有当前战场炮弹/齐射弹丸数量 ≥3、且为存活/非演示/非制导等可批量条件时才尝试并行；用车辆包围盒与射线/线段求交筛出候选炮塔与炮位，再按炮塔/火炮安装点、射界、射程、当前指向、装填与后坐回收状态确定可发炮位，多炮塔分别使用各自变换。候选几何工作量超过约 650 个面片单位且允许并行核时才派发线程，否则串行；同一物理帧按“实例、起始点、战斗编号、运动版本、结构版本”作为键缓存结果，车辆移动/结构变化则失效，避免重复求交；支持取消/防重入/作业回收，并统计每帧准备、提交、排队、等待与串行耗时，保证多发齐射的弹道出生点、方向和排序与串行一致。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 29. 资源与开发工具 {: #system-29 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>资源与开发工具</strong><small>2 个分类 · 2 个细分机制 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="AssetsAndResources.md">资源与模型规范</a><small>路径安全、图片、音频、glTF/GLB 限制、`assets_redirects` 与同步。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>资源数据</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员套件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员套件把人物外观、装备槽、动作/表情与场景预设统一为可复用配置：包含 25 类装备槽（背心、携行具、腰带、帽盔、护目镜、面罩、围巾、耳机、左右手套、左右腕表/戒指、胸挂、腰挂、导轨、护膝/护肘、配饰等）、4 个时代、6 组防护/携行/头面/手部/挂件/配饰，以及 7 个编辑分组（人物档案、头部与面部、身体与服装、防护与携行、手部与随身配饰、动作与表情预设、套装与场景）。动作库约 21 种：站立、抬臂、握持、走路、快走、跑步、蹲下、蹲姿移动、趴下、匍匐、倒退匍匐、趴姿转向、跳跃/落地、落地缓冲、跨越、坐姿、驾驶、装填、登车、离车、互动。支持保存/套用/复制/重命名套装、按岗位或时代过滤、预览灯光/场景与表情、与营区/车组/编辑器共享数据，旧版槽位/外观/库存自动迁移，缺失件退回默认并提示，装备变更实时影响负重、防护与车辆载荷。</p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>开发工具</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>目录生成</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">官方样车目录由 31 辆样车（ID 从 -10 至 -59，非连续）生成，包含重型突击坦克、安全坦克 A/B/C、进攻坦克、突击坦克、通用突击坦克及其 BV/B/BVM 改型、支援坦克歼击车、突破坦克 AV/AVM、T-72B/BV/B4A、便携战斗车、驯犬员 A/B/BM、柴犬/E/EM、T-62H、Havoc E-199、M117-124MF、Tiger I、刺蛇与刺蛇 HJ12 等；生成工具要求启用的模组不超过 3 个以隔离非官方内容，否则报错退出。工具读取各预设 JSON 生成摘要/缩略图，索引包含规则版本、条目名、摘要、车辆 ID、SHA-256 修订、外观信息与记录，写入预置索引文件；运行时优先读取轻量索引，若条目 ID 不符、编辑器修改导致摘要/哈希不符或索引缺失则按需重建该条并缓存。缩略图异步加载/缓存，样车选择优先仓库就绪车辆，否则回退到 T-72BV 或随机/首个可用样车，目录与模组车辆隔离。</p>
</div>
</details>
</div>
</details>
</div>
</details>

## 30. 游戏入口与主控 {: #system-30 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>游戏入口与主控</strong><small>1 个分类 · 1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>启动入口</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>主循环</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">主入口负责全局初始化与场景切换：先读取设置/平台能力、配置渲染后端与窗口/全屏策略、检测上次异常退出或渲染失败并弹出安全模式（可临时用安全画质启动且保留原设置），再按提示进入主菜单、生涯终端、自由模式、工坊/兵工厂、军营、试验场、机库、舰船/航空、联机大厅、网络战斗与设置等场景。切换前记录诊断阶段、释放旧场景、挂起缩略图与背景缓存，显示分阶段加载屏并在完成时平滑转场，返回时恢复焦点与相机/侧栏状态；无头模式跳过转场与 UI（并按约定关闭声音）。蓝图缓存按平台/内存分档（Android 低于 6 GiB 约 4/16 项，否则 8/32 项；桌面 ≥8 GiB 约 16/72 项，否则 8/32 项）；全局管理免费/生涯 scope、草稿自动保存与恢复、未保存退出确认、外部分享文件与首次工坊引导、网络事件连接、版本/模组不兼容/断线提示和错误清理。0.84.0 起每场战斗挂载实时性能监控，按场景切换全局/制造车间/试车/战斗/制造展示/摄影画质档；应用焦点切换时更新前台状态并应用后台限帧；结算后的“再来一局”保留队伍、座位、载具与配置并重置名册，“更换地图”额外按模式、占领点与天气时段上限挑选下一张可用地图后重建环境。</p>
</div>
</details>
</div>
</details>
</div>
</details>
