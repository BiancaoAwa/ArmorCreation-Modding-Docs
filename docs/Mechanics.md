# 机制界面

本页按系统汇总《装甲工程师》（ArmorCreation，简称 AC）的机制分类与专题入口，对应游戏 `0.84.0`。当前共 **30 个系统**、**165 个细分机制条目**（每项均有独立页面）与 **14 篇机制专题**。

本页与各细分机制只说明**机制结果、数值口径、接口效果与模组可见行为**，不公开反编译源码、内部函数、内部调用链、脚本路径或逐脚本条目；完整反编译产物只在本地保留，用于版本变化核对与差异比较。本页按系统与分类列出全部细分机制条目；每个条目独立成页，写明规则、数值口径与关联页面。后续版本按实际变更逐项核对后回填。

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
<summary><span class="mech-tree-kind">细分机制</span><strong>枪械工作台</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">枪械工坊按基础类别、产品规格、机械演示、炮管与膛线、附件与专业编辑、产品标识、性能取向和弹药兼容组织界面；支持官方只读、草稿与定型状态、撤销重做、复制改型、保存草稿、产品对比、基准恢复、装车预览、全屏与慢速演示。 <a href="MechArmsWorkbench.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>供弹与枪管工具</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>供弹工作台</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">供弹工作台把整机、转运局部、纵剖、跟随单发、自由观察与实车内构合并为同一演示界面，支持单轮、连续、暂停继续、逐阶段与重置；可设置期望弹位、待发弹、左右弹鼓、取弹顺序、备用弹、层弹架、转运机构（默认、关节机械臂、直线导轨）、驱动（标准、高速伺服、低速重载）与推杆（标准、双级）。 <a href="MechFeedWorkbench.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>枪管与部件</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">炮管与部件工具覆盖炮管、炮口、炮闩、炮尾外壳、后坐装置外观、抽烟装置、热护套、辅助设备与供弹组件；支持身管轮廓分段、表面粗糙度、膛线样式（标准 12 槽、宽槽 8 槽、密纹 18 槽、细纹 24 槽、光滑内膛等）、内壁磨损与积碳。 <a href="MechBarrelParts.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>展示与试射</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>产品与规格</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹药产品由弹药族、发射配置、弹种组件材质、装药、任务、调校、引信、外观和装填组合定义。 <a href="MechProductSpecs.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>装甲板与材料</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">附加防护以模块化装甲为核心，单车最多安装 48 项模块化装甲件，提供 12 种母胚（M01 至 M12），覆盖不同厚度、倾角、覆盖范围与安装面；单件可按装甲板/复合层/外挂裙板/间隙结构组合，支持单块或整侧替换、镜像、分组与装配冲突检查。 <a href="MechArmorModules.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>碰撞与磨损</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车辆装甲命中/磨损几何按结构单元、模块化装甲件、炮塔/上塔壳与间隙层分段；车体接触碰撞使用由装甲采样点生成的轻量凸包代理：采样点不超过 44 时直接取凸包，超过时沿 26 个极值方向（6 轴向、12 边向、8 对角）抽点；任一边低于 0.015 m 时退化为最小边长 0.025 m 的盒体。 <a href="MechArmorCollisionWear.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>反应装甲</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>反应装甲组件</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">反应装甲布局有单块、四联组、板式侧挂、书包式侧挂与〈型；型号含 Kontakt-1（7.4 kg，破甲减伤 57%）、Kontakt-5（18 kg，破甲 65%、APFSDS 21%、APDS 19%、AP 13%）、Relikt（28.5 kg，破甲 73%、APFSDS 36%、APDS 32 <a href="MechReactiveArmorModules.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>主动防护系统</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>APS 目录与系统</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">APS 部件分外部感应设备、外部防御模块和车内电子设备三类，系统含鸫 Drozd（早期扇区式硬杀伤）、竞技场 Arena（塔顶全向雷达+多联装拦截弹）与战利品 Trophy（四面平板相控阵+旋转自动装填拦截炮塔），每套提供标准套装预设；全车最多 24 个部件，安装位置需满足挂点、朝向、遮挡与供电条件 <a href="MechApsSystems.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>附加结构</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">附加结构最多 32 项，承载到车体、炮塔、随动炮架或随动炮管；结构形式有标准方块、楔形斜块、八角塔座与横置圆桶，厚度 4~300 mm、单轴 0.08~4.5 m、最大斜面 62°、收分上限 0.72、偏移上限 1.2。 <a href="MechAdditionalStructures.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>附件树与吸附</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">附件树以车体、炮塔、摇摆上塔、炮盾、舱门、侧裙、外挂装甲、模块化装甲等为节点，最大深度 24，支持自动/手动/迁移/自由四种来源和螺栓、焊接、挂架、支架四种紧固方式；螺栓连接在局部受创后可由剩余螺栓维持偏斜悬挂并二次断裂，焊接刚性强但过载时整块脆断，挂架最轻且易松脱摆动，支架可跨间隙固定到主甲。 <a href="MechAttachmentTreeSnap.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>总体设计</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">总体设计以统一设计树管理车体、炮塔（含摇摆上/下塔）、炮架/炮管、基础装甲、附加结构、模块化装甲、附加板、复合装甲、反应装甲、外挂裙甲、舱门、车窗、内部隔板/衬层、动力、传动、行走、武器、供弹、火控、热管理、照明、APS 与乘员组。 <a href="MechHullOverallDesign.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>外部附件与装饰</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>附件与装饰</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车外附件与装饰分经典、二战、冷战、现代、维修工具、战场伪装、个性化物资七组，包含无线电天线、备用履带、圆木、拖缆、帆布卷、背包、木箱、金属工具箱、备用负重轮、工兵工具、外挂油桶、伪装网、烟幕发射器、光学/激光测距仪及多型二战瞄具等；还提供多种排气外观。 <a href="MechAttachmentsDecor.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>外观与内部</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>涂装</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">涂装目录分英、美、苏/俄、德、C系、法六系，覆盖二战早期至现代七个时代，区分出厂风格、制式复刻与战区外观复刻，提供出厂、轻度使用、长期服役、战场老兵四级磨损；磨损通道含褪色、掉漆、局部锈蚀、积灰和基础污渍。 <a href="MechLiveryPainting.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车内布置</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车内布置把舱室分为驾驶舱、战斗舱、动力舱、传动舱、弹药舱、燃油舱、电子设备舱与自定义区域，可放置 8 类隔板（普通钢、加强筋钢、平面装甲、异形装甲、防火、圆形舱门、矩形舱门、设备通孔）和 6 类衬层（基础织物、复合纤维、现代模块化、柔性曲面、拼接板式、带固定扣织物）。 <a href="MechCrewInteriorLayout.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模型与资源</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>模型与几何</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模型层把设计编译为车体/炮塔壳体、装甲板、复合层、外挂裙甲、内部设备和附件网格，统一使用材质与表面处理缓存（材质缓存上限 384、表面处理缓存上限 96）；按设计签名复用几何、网格与实例，输出涂装、装饰、窗体、内部设备和战斗内构的渲染批次。 <a href="MechModelGeometry.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>资源与批次</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模型与视觉合批按载具、场景与距离分层：同材质涂装件合并为顶点色批次；无贴图、无法线/粗糙金属贴图且无自发光的顶点色件，按金属度三档（阈值 0.2/0.62，代表值 0.05/0.4/0.82）与粗糙度三档（阈值 0.42/0.72，代表值 0.28/0.56/0.86）折叠为共享材质；支持从静态根节 <a href="MechModelResourceBatches.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>炮塔与炮盾</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">炮塔操纵与吊篮系统负责炮圈/座圈、吊篮形态和回转驱动：座圈有 9 种外观（经典、简约、传统、重型、标准、低矮、紧凑、包覆、模块化），吊篮有 8 类（简易平台、开放框架、轻型/加强圆筒全吊篮、弧形半开放、紧凑平台、局部框架、设备框架）。 <a href="MechTurretGunShield.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>炮膛与炮管</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">火炮循环与炮管呈现围绕闭闩、装填、开闩、击发、膛内、退壳、离膛等状态组织，炮管由身管、炮口、炮闩、后坐、抽烟、热护套和辅助设备组成；支持身管分段、轮廓、粗糙度、膛线、磨损与积碳，后坐行程/复进与热状态参与循环。 <a href="MechBreechBarrel.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>自动炮与机枪</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>自动炮</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">自动炮支持单联、双联、四联与转轮式四种布局，安装形式含传统内置、单侧外置、双侧外置、顶部、独立武器座、集中多联装与转轮座；供弹分弹匣、弹链、弹夹，默认容量 12，射击模式含同时、交替、仅左、仅右。 <a href="MechAutocannon.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>机枪</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">机枪支持车顶旋转架、车体球形座、火炮同轴座与自由支架四种安装，使用普通弹、穿甲弹、曳光弹三类弹种，弹链容量 120 发，可由炮手、车长、通讯员、驾驶员或装填手操作；提供多种二战/冷战/现代枪型外观，安装需匹配挂点与操作岗位。 <a href="MechMachineGun.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>供弹系统</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>供弹机构</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">供弹机构由待发弹、左右弹鼓/弹仓、取弹顺序、备用弹、层弹架、转运机构、驱动与推杆组成，运行状态分补充、就绪、装填、退弹、暂停补弹。 <a href="MechFeedMechanism.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>弹药与发射</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>弹药与战斗部</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹药种类含 AP、APCBC、APCR、APHE、APDS、APFSDS、HE、HEAT、HESH、SMOKE、AP_TRACER，可分组装填并兼容同族火炮/同口径；弹药架外形约 0.66×0.56×0.67 m，单轴可调 0.18~1.8 m，单车载弹上限 120 发。 <a href="MechAmmunitionWarhead.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>抛壳系统</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">抛壳系统最多 32 个抛壳口，可挂接车体、炮塔、模块化装甲、附加结构并自动适配武器口径；抛壳口与武器关联后，开口尺寸会按口径下限自动调整或保留自定义尺寸，解除关联后仅作静态外观。 <a href="MechCasingEjection.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>火控与观瞄</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>火控与瞄具</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">火控含方位稳定器与高低稳定器，测距设备含光学测距仪与激光测距仪；瞄具提供昼间、夜视与热像三种模式（昼间 6 型、夜视 3 型、热像 3 型），倍率缩放范围 0.55~1.65，各模式有视场/倍率限制。 <a href="MechFireControlSights.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>制导武器</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">制导武器按手动控制、瞄准跟随与红外制导三种模式分类，包含炮射导弹、手动导弹、瞄准跟随导弹和红外制导四组，按早期/冷战/现代分阶段，具备 M01~M20 等具体弹型与 SS.11、红箭-9、红箭-12、毒刺、西北风等代表；可挂到坦克炮管/发射架或直升机挂点，使用 opt02/03/04/05、nv01 <a href="MechGuidedWeapons.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>烟幕释放</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">烟幕发射器最多 16 管、单组最多 12 管，单发弹重 0.58 kg，烟云寿命约 60 秒、半径约 6.4 米；布局含并排双箍、紧凑簇式、扇形展开、快速烟幕箱、自由排列、早期支座，排列含单排/双排/上下错列/逐管自定义，发射组可按安装位置/左组/右组/指定组划分，模式含左右同时、左右交替、单组、齐 <a href="MechSmokeDischargers.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>发动机与排气</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">发动机涵盖直列汽油、V 型汽油/柴油、星型汽油、直列汽柴油与燃气轮机；气缸数直列 3/4/5/6/8、V 型 4/6/8/10/12/16、星型 5/7/9。 <a href="MechEngineExhaust.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>传动系统</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>传动总装与方案</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">传动总装为模块化传动网络，由动力合流器、分动箱、双流转向器、桥组离合、桥差速器、终传动、牵引发电机/控制器/电机、中间支承、转向齿轮箱与可控离合器 12 类有效节点构成；差速器分开放、限滑、锁止、自动锁止，连接形式含主传动轴、半轴、动力电缆和直接法兰；历史独立油冷器与冷却管仅保留外观、不参与模拟。 <a href="MechTransmissionAssembly.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>传动部件与适配</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">传动装配按动力路径校验：发动机/变速箱须固定于车体（活动炮塔内不可作固定动力），每个驱动端需形成有效动力路径；校验接口与连接形式（主传动轴、半轴、动力电缆、直接法兰），直接法兰间距超过 0.075 m 或轴线偏转即报错；电缆仅用于发电机/控制器/电机，牵引链须按发电机→控制器→电机顺序，多源输入须经 <a href="MechTransmissionPartsFit.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车载电网</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>电网与系统</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车载电网含发电、储电、配电和用电管理，输入/输出效率约 0.94/0.95；电池组要求同规格分组、串联缺块或电压不符会报错，支持隔离单元与重组，欠压时经转换器按约 0.91 效率输出。 <a href="MechElectricalGrid.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>电源与部件</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">电源部件含 5 类蓄电池（早期铅板、标准野战、大容量重型、紧凑密封、现代模块化，容量约 0.48~3.2 kWh、持续输出约 1.2~8.5 kW、每块约 3 秒峰值放电）、3 档附属发电机（约 3/8/18 kW）、辅助动力单元（约 6 kW）、牵引降压电源（约 12.5 kW）与低压隔离转换器； <a href="MechPowerSourcesParts.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>照明与信号</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>灯光与照明</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车灯与照明最多 64 个灯具、16 个照明组，类型含圆形/方形前照灯、尾灯、大型探照灯、小型射灯、LED 灯组与防空灯，分二战/冷战/现代风格；状态含已关闭、开启中、供电不可用、已损坏，尾灯有手动及自动行车/制动/倒车/制动+倒车模式。 <a href="MechLightingSignals.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>车架套件与挂点</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车架套件与挂点由左右侧成对轮位/负重轮位、轮组（传力、转向、制动）、履带与悬挂挂点组成；轮组缺件、轮位被占位或阻挡、履带接口不匹配、左右轮数不一致会阻止装配。 <a href="MechFrameKitsMounts.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>悬挂组件</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">悬挂类型含扭杆、弹簧转向架、板簧、克里斯蒂、双横臂/液气独立等，按二战/冷战/现代分代；行程、弹簧、阻尼调校范围均为 0.35~2.5 倍，姿态有标准、升高、降低、前倾、后倾五种。 <a href="MechSuspensionComponents.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>履带与车轮</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>履带系统</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">履带由名义长度、履带板长、板宽、销齿与左右带齿参数生成；履带板数按最大 16、名义长度除以履板长四舍五入计；单侧最多 32 块可见履带板，其余折叠为简化段。 <a href="MechTrackSystem.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车轮与布局</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">轮式与半履带布局最多 6 轴，轮胎含公路军用、全地形军用、重型越野等类型，轮毂有冲压、分体螺栓、加强三种，转向分固定、随前轴同向、反相转向；车轮半径 0.22~0.82 m、宽度 0.14~0.65 m、轮毂 0.38~0.82 m，轴位约 -6~6 m、高度 -2~1 m、轮距 0.9~5.8 m <a href="MechWheelsLayout.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>行驶与接地</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>行驶运动</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">行驶模型以 9.81 m/s² 重力计算接地与支撑，近似水平法线阈值 0.999，支撑荷重上限 4.5 倍，冲击区 0.12、冲击上限 0.3、冲击速率 2.4、压缩/回弹阻尼系数 0.8/1.2，轮胎穿刺系数约 0.34。 <a href="MechDrivingGroundContact.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>热网络与方案</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">热网络由换热芯体、风扇、循环泵与管路四类部件构成，芯体有 10 种预设（紧凑单排、大型平置、重型深层、分体双芯、细长侧装、双联并联、超厚重型、环形涡壳、机油散热、增压中冷），冷却模式含液冷、自然风冷、强制风冷和燃机进排，接口有正/背/右/左/顶五面，百叶有 9 型（空孔、防弹栅栏、固定/活动防弹百叶 <a href="MechThermalNetworkSchemes.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热系统硬件</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>散热硬件</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">散热硬件含芯体、风扇、泵、管路与百叶/检修盖，参数覆盖换热面积、芯体层数/排数、风量、泵流量、液量、功率与安装位置；风扇反转/停转、百叶关闭/净面积不足、进排风受阻、隔舱阻断、缺液、泵停转、管路失效或断电都会降低散热。 <a href="MechCoolingHardware.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热系统控制</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>通风与维护</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">热系统控制支持风扇自动温控、持续低速、强制高速与关闭，百叶/散热盖板开闭及检修盖操作；维护需车辆停稳、位于检修口外侧且无障碍、有可用乘员并满足供电，检修盖卡滞/锁定/脱落/未供电会阻止操作。 <a href="MechVentilationMaintenance.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员系统</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员岗位含驾驶员、车长、炮手、装填手、通讯员，另有车体机枪手职责；姿态含坐姿、站姿、半蹲、半躺、单膝跪姿、俯身观察、敞口靠沿站立与紧凑蜷坐，各姿态有不同空间占用与起身/操作效率。 <a href="MechCrewSystem.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员空间与体格</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员空间以车体内壁/炮塔内壁（含下塔/上塔/舱壁）为边界，保留约 0.024 m 体壁余量；需匹配乘员姿态、体格、座席与舱门/通道，校验站立高度、头部空间、座椅到舱门路径和炮塔吊篮/座圈边缘占用。 <a href="MechCrewSpaceStature.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>驾驶舱</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>座舱与车窗</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车窗/开口支持矩形、圆角矩形、圆形、椭圆、梯形、三角形、六边形和自定义多边形，可开孔、加窗框、分层玻璃、防弹盖板与雨刷；玻璃基质含浮法玻璃、钢化、PVB 夹层、PMMA、PC、透明陶瓷与空气间隔，成品有普通/钢化/夹层安全/有机/聚碳酸酯/轻型与多层防弹/重型透明装甲/透明陶瓷复合等。 <a href="MechCabinWindows.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>驾驶舱设备与布局</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">驾驶舱可布置 16 类设备：座轨支架、方向盘/转向柱、履带双操纵杆、制动/油门踏板、换挡杆、驻车杆、仪表板、机械指针表、军用组合仪表、数字仪表、故障告警灯、开关组、内外后视镜、顶灯与内拉手；仪表可显示车速、转速、挡位、燃料、发动机温度、供电、驻车、车灯、车门、车窗、故障等 11 类量（量程约 120 <a href="MechCockpitEquipmentLayout.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车内安全与救护</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车内布置与急救</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车内可布置灭火器（紧凑手提式 4.8 kg、长瓶带软管式 8.6 kg）与急救包（轻型 2 次、车组箱 5 次）；战斗维修仅能修复健康度低于 80% 的部件，按部件类型耗时约 4.2~14.5 秒并按受损程度在 34%~100% 间缩放，乘员健康大于 22 时贡献维修效率，维修倍率 0.62~1.6 <a href="MechInteriorLayoutFirstAid.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>仿真与观察</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">单车与交战模拟综合动力、传动、悬挂、接地、武器、装甲、热管理和乘员状态，提供自由、跟随、俯视与战斗内构观察；遥测显示车速、挡位、发动机温度、负载、左右履带线速度或轮胎接地数、滑移百分比和部件状态，可暂停/重置/切换目标。 <a href="MechSimulationObservation.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>性能与平衡</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">战斗权重按火力主轴（主炮、机枪、自动炮/转管高射速武器、反坦克导弹）、防护主轴（车体/炮塔装甲与附加防护）、双高主轴合成、火控与现代化加成、代差硬科技保底、机动性修正、生存与体量修正、结构延伸侧裙侧防和基础战车配置综合计算；结果用于分房匹配与界面展示，并受车辆质量、单位功率、估算车速、装甲与武器能力 <a href="MechPerformanceBalance.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>损伤系统</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>损伤与爆炸</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">损伤状态有完好、轻度受损、严重受损、失效，覆盖车体/装甲、炮塔与炮盾、火炮/炮闩/炮管、供弹/自动装填、火控/稳定器/测距/瞄具、发动机/变速箱/散热/热管理、履带/车轮/悬挂/终传动、电源/电驱、烟幕、舱门/指挥塔、APS、模块化装甲、观察窗与乘员；命中结算包含穿深、跳弹、转正、复合层路径、反应装 <a href="MechDamageExplosion.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>编辑器框架</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工作台支持快速、精细、专业建造三档，并带自动草稿、撤销重做、部件拖放、图层/分组、几何与涂装/内构模式切换；0.84.0 起草稿编译与报告改为后台线程异步计算并缓存结果，进入试车前自动校验；本地快速编辑可即时拖放，松开后再编译。 <a href="MechEditorFramework.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>部件面板</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">部件目录分 11 个顶层类别、58 个二级页面，覆盖车体与炮塔、动力系统、武器与弹药、车组乘员、装甲与防护、内部结构、火控与观瞄、辅助设备、涂装与装饰、传动系统、行走系统。 <a href="MechPartsPanel.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>载具结构与防护表单</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>车体结构</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车体表单管理基础外形、炮塔/摇摆塔、炮架与炮管、附加结构、外挂附件、模块化装甲和总体设计树；支持轻/中/重型与自由模板、母胚配平、镜像、吸附对齐和自动挂接。 <a href="MechHullStructureForm.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>装甲与防护</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">部件目录与详情面板采用统一目录：顶层分车体与炮塔、动力系统、武器与弹药、车组乘员、装甲与防护、内部结构、火控与观瞄、辅助设备、涂装与装饰、传动系统、行走系统共 11 类，内部含 58 个功能与部件页面。 <a href="MechArmorProtectionForm.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>武器与供弹表单</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>武器与炮塔</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">武器表单统一管理炮族与火药、炮管/膛线/炮口/炮闩、炮圈与吊篮、炮盾、烟幕/抛壳、自动炮与机枪、供弹机构、弹药组、火控稳定器和制导武器。 <a href="MechWeaponTurretForm.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>烟幕与抛壳</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">烟幕表单可配置 1~16 管、单组最多 12 管、布局、排列、分组、齐射/分批/交替模式和烟幕弹类型与调校，并预览发射方向、覆盖扇面与装填状态；发动机排烟口可单独开关。 <a href="MechSmokeCasingForm.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>动力行走与热控表单</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>动力传动</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">动力与传动页提供发动机、传动箱、传动网络、冷却/散热与工况测试；0.84.0 起传动页的 3D 视图可直接点选传动设备节点与传动轴支承点：拖动范围限 ±12 m、按 5 cm 网格吸附，可自动对齐传动中心线、上下游端口或轮毂中心，Delete 删除选中的设备/支承点，并支持捕捉 24 像素内的支承点 <a href="MechPowertrainForm.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>悬挂履带</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">悬挂履带页按左右独立轮位、负重轮/驱动轮/诱导轮/托带轮、成对负重轮、悬挂冲程与静载压缩组织；可一键生成交错式负重轮。 <a href="MechSuspensionTrackForm.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>散热热管理</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">冷却页按核心部件、液冷回路、发动机舱开口、百叶/盖板、风扇与线束组织，支持方案预设与动态热平衡测试。 <a href="MechCoolingThermalForm.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>乘员内饰与外观表单</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员与内饰</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员表单配置岗位、姿态、体格、武器控制方式与车组分工，校验座位空间、头部净空、上下车路径和舱门净尺寸，显示乘员健康/伤情与失能阈值。 <a href="MechCrewInteriorForm.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>外观与灯光</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">外观表单提供六系七时代涂装、72 项预设与 17 项底纹、四级磨损和掉漆/褪色/锈蚀/积灰通道，可继承涂装与徽标、绘制窗体/部件材质、编辑附件与涂装说明。 <a href="MechExteriorLightingForm.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>工程分析工具</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工程分析对车体、装甲、武器、动力传动、冷却、供电与乘员/空间给出诊断，输出错误、警告、建议与车辆预览，并可在不进入试车的情况下试算；0.84.0 起分析在后台线程分阶段求解（目录准备、设计求解、收尾）并缓存依赖结果，修改某项时只重算受影响部分，界面可继续操作并显示“更新中”；编辑拖放期间可延迟分析， <a href="MechEngineeringAnalysisTools.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>部件转换</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工程工具可将普通车体/炮塔、装甲面或工厂结构化部件转换为自由结构或 Pro 网格，也可反向生成规则结构；转换保留宿主、变换、尺寸、厚度、材质、装配关系与摇摆塔转轴。 <a href="MechPartConversion.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>Pro 建模</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>建模操作</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">专业建造支持顶点/边/面/体选择，挤出、倒角、细分、溶解、滑移、延伸、翻转法线、凹槽、凸起、通孔、平面化与镜像复制等网格操作。 <a href="MechModelingOperations.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>选择与历史</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">选择工具支持顶点、边、面、区域、连通块、同材质与镜像联动，可框选、反选、加选/减选、按属性过滤并隔离显示；镜像或对称编辑时同步修改对侧。 <a href="MechSelectionHistory.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>读取与视图</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">专业建造视图提供正交/透视、实体/半透明/线框、局部剖切与网格叠加。 <a href="MechReadingViews.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>分享文件</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">蓝图分享包以 AEV1 头标识，纯文本 JSON 上限约 8 MiB、压缩包约 2 MiB、单文件约 40 MiB，并带 64 位十六进制 SHA-256 校验；内嵌设计、作者、来源、说明、许可、缩略图与相机状态。 <a href="MechSharingFiles.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>分享卡片与缩略图</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">分享卡片提供 6 套模板与 1.0×/1.5×/2.0× 输出分辨率，基准 1280×720，卡片缩略图约 480×270，并保留 6 帧缓存避免重复渲染。 <a href="MechShareCardsThumbnails.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>工坊仓储与恢复</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>工坊存储</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工坊仓库以页面形式管理设计、航空器与舰船条目，每页 4 项，支持搜索、按类型/状态筛选与按最近修改、名称等排序。 <a href="MechWorkshopStorage.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>工坊恢复</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工坊档案以目录索引、车辆蓝图 JSON 与缩略图保存，支持归档、恢复、改型、重命名、覆盖与删除。 <a href="MechWorkshopRecovery.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>飞行控制</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">飞行控制采用 60 Hz 固定步长，分标准驾驶、专业驾驶、工程测试三模式：标准驾驶带自动增稳与操纵辅助，专业驾驶为直接操纵并可切换 SAS 关闭/阻尼/自动配平，工程测试用于台架与参数验证。 <a href="MechFlightControl.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>仪表与遥测</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">飞行仪表提供空速、地速、高度、垂直速度、升降率、航向、迎角、侧滑、过载、转子/发动机转速、总距/油门、燃油、温度、剩油时间与结构载荷，并分精简/常规/详细三档 HUD 密度。 <a href="MechInstrumentsTelemetry.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>机体结构与动力</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>气动结构</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">机体与翼面编辑支持固定翼/旋翼机体分段：机身与尾梁由多段截面给出长度、宽高、收分、上反与材质；翼面有矩形、梯形、后掠、前掠、三角、圆弧 6 种平面形状，按翼展、根弦/尖弦、后掠、上反、厚度比与圆度计算面积、质量与挂点容量；尾翼含 4 种平尾布局与 6 种垂尾布局，可设置单/双垂尾、端板、腹鳍与折叠； <a href="MechAerodynamicStructure.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>动力与旋翼</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空动力最多 8 台；提供 5 种成品动力（云雀 860、岩隼 1320、风燕 490、原野 310、北辰 680），分属涡轴与活塞两大类共 5 个族系，支持 6 种安装方式、3 种进气、3 种排气、2 种冷却布局、3 种支架/传动与 3 种外壳；可调长 0.65~1.65 米、直径 0.65~1. <a href="MechPowerRotors.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>挂载与武器</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>挂载管理</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">挂载管理最多 30 个挂点、50 种武器定义、30 类弹药/载荷，单挂点可组合 3 件外挂，覆盖炮荚、火箭巢、反坦克/制导导弹、炸弹、航炮、干扰弹与副油箱等。 <a href="MechPayloadManagement.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>武器与视觉</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空武器与视觉覆盖 7 类机载武器：航炮/炮荚、火箭弹、反坦克/空空导弹、制导炸弹、普通炸弹、干扰弹和挂架/吊舱；可设口径、射速、初速、弹种、弹药量、连射/点射、保险、引信、导引头、锁定角和尾焰。 <a href="MechWeaponsVisuals.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>航空工坊与试验</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>模型与检查</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空模型编译机体、翼面、尾翼、座舱、旋翼、发动机、挂架、武器与涂装，生成材质/网格缓存和动画段；工坊检查覆盖几何闭合、开放边、部件干涉、起落架净空、旋翼间隙、翼面/舵面缺失、挂载冲突、动力匹配、重心/重量、乘员与燃油、结构强度和控制面权限等。 <a href="MechModelInspection.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>机库与工坊</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空工坊分约 15 个标签页覆盖机体、升力面、尾梁/尾翼、座舱、动力、旋翼、挂载、武器、乘员、涂装、结构、检查、试验、预设与导出，提供部件库搜索、分类过滤、参考图/三视图、部件吸附（步长约 0.02/0.05/0.1 m）、角度/尺寸输入、爆炸图、隔离与剖面视图。 <a href="MechHangarWorkshop.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>总体设计</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">舰船设计以模块化船体、上层建筑、舱壁与甲板布局构成：可选 5 种船体材料（低碳钢、高强钢、铝合金 5083、舰用装甲钢、玻璃钢）和 4 套船型模板（尖艏鱼雷艇 18×4.2×2.35 米、巡逻艇 22×5.4×2.8 米、浅吃水运输艇 16.5×5.6×2.1 米、双体侦察艇 19×6.8×2.4  <a href="MechShipOverallDesign.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>内部空间</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">舱内通行按 3 种剖面约束：空手为 0.48 米宽、1.66 米高（门不小于 0.54×1.62 米、梯宽 0.42 米、速度 1.55 米/秒），携带工具箱为 0.62×1.70 米（门 0.66×1.68 米、梯宽 0.46 米、1.28 米/秒），搬运大货箱为 0.86×1.78 米（门 0. <a href="MechShipInternalSpace.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>港口与海域</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>港口地图</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">港口试航区以 8.4×8.4 千米地形与 6.8×4.82 千米可航行水域为范围，含 17×50 米干船坞（坞底 -5.2 米、码头面 +1.6 米、龙骨墩顶 -3.35 米）、多段防波堤、半径 115 米灯塔岛、半径 96 米西小岛、半径 130 米浅滩、靶区中心（1350，-1550）和 10  <a href="MechPortMaps.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试航与表现</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试航界面提供外观、舱室与航行 3 类查看以及 4 种相机模式（第三人称、舰桥、自由观察、工程调试），可切换 5 档海况、风浪、潮汐与时段；仪表显示车钟/转速、舵角、航速、吃水、纵倾、横摇与舱室进水/损管状态，支持推进与舵机操控、搁浅/碰撞/沉没提示，以及船体受波、尾迹、浪花、雨天与受损进水后的姿态变 <a href="MechSeaTrialsPresentation.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>指挥与决策</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">AI 与自动乘员共用感知—目标—机动—火炮控制管线，行为分乘员、车组、车辆三层，支持抢占车辆、自主乘员换岗、障碍/地形/水深/被毁载具/拖车限制、倒车脱困、风险规避、烟雾与射击纪律；可选真人风格或六种战术性格（激进、稳妥、侦察、火力、直觉、纪律），并按能力等级 0~4 调整反应、瞄准、决定间隔与战术 <a href="MechCommandDecision.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>感知与火力控制</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员通过视觉通道发现目标，按观察镜倍率、方位、雾/雨/夜、伪装、遮挡与运动判定可见性；默认目标记忆保留约 4.25 秒，离线 AI 按等级覆盖为 3.5~5.0 秒，可对最后已知方向做最多约 3 秒航向预测并采点搜索。 <a href="MechPerceptionFireControl.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>检查器</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">AI 检查器以可暂停的时间轴展示每个 AI 的编号、队伍、等级与性格、当前指令及剩余时间、角色分配、行动状态（搜索/转移/交战/规避/维修）、速度与路径点、记忆接触、感知来源与距离、交战对象、反应倒计时、装填/火控状态、生命与部件健康、车组状态和沟通记录；可切换选中车辆、跟随其视角、显示路径/目标点 <a href="MechInspector.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>遭遇战与部署</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>战斗定义</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">部署大厅设 4 个入口：快速遭遇战、自定义战斗、自由驾驶/试车场、联合作战（仅开发中预告，暂不可进入）。 <a href="MechBattleDefinition.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员安全与指令</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员在车内拥有独立座位、身体碰撞体与伤害模型，可在岗位/普通/车长 FPV 间切换；只有车辆停稳（地面线速度低于 0.48 m/s、角速度低于 0.21 rad/s、车体垂直度高于 0.83；航空器低于 0.49 m/s、滚转速率低于 0.18、放下起落架且至少两点接地）才允许安全离车/登车，否则提 <a href="MechCrewSafetyOrders.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>战斗界面与记录</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>界面与反馈</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">战斗界面提供占点区/时间/兵力/得分、小地图与目标、车辆状态、命令与通知；指挥轮盘和小队面板可下发跟车、进攻、固守、绕侧、集火、自由等指令并查看执行状态。 <a href="MechInterfaceFeedback.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>记录与观察</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">战后结算统计击毁、助攻、伤害、命中率、占点与存活，给出勋章、奖励与经验，并支持重新匹配或返回机库。 <a href="MechRecordsObservation.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>靶场设施</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试验场包含固定/移动靶位、武器射击区、装甲测试台、驾驶科目场、直升机悬停台和观测设施，起点位于坐标约 (0,0,40)，默认伤害测试靶位于约 (30,0.03,-37)，通用瞄准距离 280 m，弹着预览约 65 ms 刷新。 <a href="MechRangeFacilities.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>驾驶训练</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">驾驶训练提供 14 种科目：平整柏油路、平整水泥路、5°/10°/15° 坡道、连续起伏、单侧路肩、泥土、草地、沙地、湿泥、积水路面、低附着陡坡和路沿落差；标准路面宽约 18 m、长约 130 m，草地宽约 44 m，陡坡场约 176 m，低附着陡坡为 42°，连续起伏由 7 道高约 0.055/0 <a href="MechDrivingTraining.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>空地训练</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">空地训练场载入一架空白航空器，启用 60 Hz 飞行动力学、旋翼/机体模型和碰撞体，不接收玩家操纵，仅让机体在离地约 16 m 高度做 ±10 m 的缓慢横向摆动，用于验证悬停姿态、旋翼下洗、接触体更新、坠毁判定与销毁流程；出现坠毁后自动移除并重建，支持观察镜头与基础仪表，不构成任务或计分模式。 <a href="MechAirGroundTraining.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>观瞄与仪器</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">火炮观瞄含直射、辅助曲射、火炮俯视、手动四模式，缩放 0.65~18 倍，方位可 360°、俯仰显示范围约 -35°~85°，可在四种硬件样式间切换；火控计算目标点、弹道飞行时间、落点与射界，提示“火炮尚未转到位”“弹道受阻或超出射界”“无有效落点”等状态。 <a href="MechSightsInstruments.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>试验与诊断</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>装甲试验</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">装甲试验台可选择靶车、炮族/口径（约 30~上限 mm）、弹种、制导导弹、射击距离 5~220 m、方位 -180°~180°、俯仰 -15°~80°，并可切换装甲状态显示与 APS 开关；发射后生成完整穿深/跳弹/转正/复合层路径/ERA 触发/破片/爆压结算，显示各部件与乘员受损、弹道线、破片云 <a href="MechArmorTesting.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>状态与损伤</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">条件图按俯视/车体与乘员舱剖面拼装显示车体/炮塔装甲、发动机、传动、油料、弹药、散热、履带/轮组、武器、火控、供电、观察装置、舱门与乘员位置和健康比例，用绿/黄/橙/红四级表示正常、轻损、重损与失效，履带/轮组按左右侧单列，外置模块按实际三维位置投影并显示炮塔脱离、起火、风扇/百叶/液路状态。 <a href="MechStatusDamage.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>驾驶与观察设备</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>面板与视角</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试验场提供驾驶舱、车长、炮手瞄准镜、炮塔/车体自由环绕、跟随、俯视、火炮俯视与受击镜头等视角；驾驶面板按屏幕宽度自适应约 296~368 px，避开安全区并支持触摸/鼠标点击选择部件；环绕相机可缩放、旋转、平移并保存/恢复视角，炮手镜支持倍率/分划/测距，车长镜可开闭舱盖与切换潜望镜，火炮模式可拖拽 <a href="MechPanelsViews.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>气候模型</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">世界按地图、季节、云量、降水、雾、雪、风、湿度与时刻生成气候参数，并驱动光照、天空、雾、雨雪粒子、地表湿度、抓地力、能见度与热环境。 <a href="MechClimateModel.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>天气与气候面板</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">气象界面允许从地图可用列表选择 6 种天气（晴、阴天、大雨、雷雨、雾、雪）与 4 个时段（正午、黄昏、夜晚、黎明），并以冷暖/雨雪/雾/风滑块与随机种子做高级微调；共 11 页 29 个预设。 <a href="MechWeatherClimatePanel.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>地表与植被</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>地貌与地平线</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">远景使用 130×120 米半场、中心（0，-20）的地平线网格，缝步 2.5 米，共 27 个距离带（从 0 到 3950 米）并按低/中档 LOD 缩减采样；网格按中心距向上隆起形成近坡、低丘、中景山脊、背脊与远山：低丘约 24~70 米，中景山脊约 29~389 米，背脊约 124~263 米 <a href="MechTerrainHorizon.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>植被</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">林地与植被由 16 米一格的外围植被带和 7 类树木（P01~P07 及焦木/断桩外观）构成，树高约 4.7~12 米、树干半径 0.14~0.245 米；树木按撞击能量与材质阈值发生摇晃、折断、倒伏或连根拔起，倒木保留碰撞与可通行阻挡。 <a href="MechVegetation.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>抛射与散射</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹道采用固定重力 9.81 m/s²（可按弹种倍率缩放）、速度相关空气阻力与弹丸质量，逐帧积分位置/速度；飞行段以射线/胶囊追踪车辆、地形、建筑与树木，处理引信时间、触发/近炸、跳弹角、穿深、转正、复合层路径、ERA 与破片后效；子弹/霰弹按散布锥生成多射线并限制总射线条数，火炮/导弹可带燃烧、烟迹 <a href="MechBallisticsScattering.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>弹着与弹坑</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹痕按地表与弹种生成不同图案：软土、沙地和草地受高爆弹形成爆散斑，道路与砖石形成碎裂痕，尾翼/剥落弹形成拉长痕；跳弹痕沿入射方向拉长至 2.4 倍，箭形弹约 1.42 倍。 <a href="MechImpactsCraters.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>烟尘与火焰</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>烟尘与排气</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">弹坑以地块高度场编辑：按爆压估算坑半径（约 0.36+1.32×爆压^0.69，再乘土质软硬系数）与深度（约 0.28×半径×土质系数×法线竖向系数）；软泥、沙土更深，岩石与铺装几乎不成坑。 <a href="MechSmokeDustExhaust.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>火焰与爆炸</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车辆起火和残骸按画质档改变烟、焰、火星数量与可见距离（烟约 67/86/118/175 米、焰约 34/47/72/109 米）；普通起火用灰褐烟，残骸用浓黑烟，纯烟模式用于烟幕/冷却；带燃油或弹药时可触发二次爆燃、炮塔抛离与上升烟柱，火势随空气、风雨与燃料衰减，残骸阶段可被灭火后转为稳定烟柱而不叠 <a href="MechFireExplosions.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>反馈与资源</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>反馈与镜头</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">受击反馈含命中方向弧、击穿/跳弹/阻挡/击毁文字与颜色、伤害数值、乘员语音、屏幕震动、镜头冲击、准星偏移、装填与部件失效提示、音频低通/铃声（乘员失能时）；受击镜头有全部、仅主炮与导弹、关闭三档，主炮/导弹命中时自动拉近命中点、显示穿深路径与后效，延迟约 2~3 秒返回，支持手动切换慢动作与跳过。 <a href="MechFeedbackCamera.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>特效资源管理</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">特效资源按画质与距离分级：烟/火最多 8 个高细节体，远处使用简化粒子/公告板；弹痕、弹坑、烟团、碎片、贴花、光源与音源使用对象池、批处理和上传打包，超出预算时优先保留近处与战斗相关效果。 <a href="MechVfxResourceManagement.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>战场与路网</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">地图由地形高度/掩膜、路网折线与节点、建筑盒体、道具、战术节点及目标点组成，运行时按地形、建筑、路网与目标分步构建。 <a href="MechBattlefieldRoadNetwork.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试验地图工具</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">当前版本不提供独立的地图编辑工具，地图由预置场景与数据驱动；运行时加载器负责校验边长 50~4096 米、路网节点不超过 4096、道路不超过 8192、建筑和道具各不超过 512，并要求至少 2 个节点、2 个不重叠出生点与 1 个目标点。 <a href="MechTestMapTools.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>区域地图</strong><small>7 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>边境城镇</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">边境小镇 0.84.0 重做为 580×520 米（边界 -290~290 × -260~260）、约 301,600 平方米的欧洲历史老镇与冷战边境口岸战场：东西两侧各 5 条入城部署位，中央教堂集市广场（单点 A 据点半径 27 米，位于 0,-4），共有 56 座建筑（钟楼教堂、水塔、市政厅、 <a href="MechBorderTown.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>灰湾街区</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">灰湾城区为 247×247 米、约 61,009 平方米的城市战场，双方出生区位于北侧与南侧，中央新城大道十字口连接商业前广场，西侧为商业街，东侧为停车区与施工区，高楼与次路形成多条穿行路线；单点 A 据点半径 16.5 米。 <a href="MechGreyBayDistrict.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>军用机场</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">诺兰斯军事机场为 520×460 米、约 239,200 平方米的机场战场，双方出生点分列西侧机坪与东侧机坪，中心为主跑道中央坪，设 480 米主跑道、南北平行滑行道、拱形加固机堡群、可穿行钢架维修机库、指挥塔台与直升机停机坪，外围为丘陵空域；单点 A 据点半径 24 米。 <a href="MechMilitaryAirfield.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试验场</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试车场为 256.7×236.7 米、约 60,760.9 平方米的开阔试车区域，双方各 3 个出生位；设 5 组 28/55/78/110/148 毫米装甲靶、8 段起伏悬挂测试带、约 3.85 米高台与倾角约 0.235 弧度（约 13.5°）的上下坡道，并以道路、林带、围栏、棚屋和障碍路线划分 <a href="MechProvingGround.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>破碎前线</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">破碎前线为 242×290 米、约 70,180 平方米的炮火摧毁战场，双方出生点分列北侧与南侧，中央为无人地带；交战路线可沿焦木林侧翼突进、绕行密集弹坑或从碎石高地展开争夺，场内分布焦木、断墙、弹坑、残骸与掩体；单点 A 据点半径 17 米。 <a href="MechBrokenFrontline.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>冬季林地</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">凛冬林地为 242×290 米、约 70,180 平方米的雪地战场，双方出生点位于北部林缘与南部雪原，中心为林间岔路；弯曲乡道穿过针叶林与开阔雪原，岔路向南通往积雪木屋，远处为连绵雪山，场地有积雪、结冰路面、倒木与掩体；单点 A 据点半径 17 米。 <a href="MechWinterWoodland.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展会建筑</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展会建筑为约 84×144 米室内展厅加约 140×48 米室外铺装区：中央为带舞台、屏幕与玻璃幕墙的交流大厅，两侧 A/B 展翼各 5 个展位（共 10 个），展位含桁架、灯架、标识牌、背板、展牌和展示台；场内有入口、休息座位、室外低速展示道（标示 13 km/h）与动态展示区，并提供绿化景观。 <a href="MechExpoBuilding.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>公司架构与规则</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">生涯以公司账本统合现金、研发点、声望、员工、设施、合约、库存、样车与设计档案，时间由“第 N 日 + 8 个时段”推进（每时段为一次结算与排程刻度），合同期限、工资、交期与年龄都以此时段计。 <a href="MechCompanyStructureRules.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>人力与岗位</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">员工有设计、采购、制造、检验、试车、销售、管理、教员、顾问 9 类岗位，每岗对应日常职责与持续收益：设计降样车费、采购降材料价、制造加快加工、检验减少返工、试车负责台架验收、销售提高询价吸引力、管理降低维护、教员提高培训、顾问降低工装支出。 <a href="MechStaffingRoles.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>研发与产业</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>科技研发</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">科技树分车体与材料、防护技术、武器技术、弹药技术、动力与传动、行走机构、电子与观瞄 7 条主干，跨早期工业、二战工业、冷战早期、冷战中后期、现代工业、先进工业 6 个时代，共 76 个节点；每节点有前置节点、时代、分支/子类、资金与研发点成本、解锁的部件/材料/外形/功能，部分节点（如复合防护、反应 <a href="MechTechResearch.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>采购与市场</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">采购与市场分为公开市场、工业供应链、APS 主动防护采购、制导武器采购和模块化装甲采购：公开市场以约 8 天为开放周期刷新客户问询（询价受客户预算偏好、产品性能指标、价格/价值比、销售与声誉、产品覆盖度影响，单次约 1~6 辆，小型客户支付意愿约 1.03 倍、大型约 1.15 倍），可报价、还价、 <a href="MechProcurementMarket.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>生产与经营</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>工厂与工单</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">工厂以工位/产线、仓库存量、工单和质量检验组织生产：初始至少有 1 条总装线，产线可升级、暂停、切班次与排序；工单记录产品/部件、数量、材料清单、领料、工序、工时、人工费、设置/工装费、报废/返工与交期，缺料、待检或低资金时按规则暂停。 <a href="MechFactoryWorkOrders.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试验与竞赛</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">自主试验（台架、路试、涉水、爬坡、射击、装甲、环境）按首次通过、刷新纪录、常规完成发放现金/研发点/声望（如首次通过约 950/12/3、刷新约 540/9/1、常规约 240/3/0），以性能、可靠性和记录差值评分，失败可维修重试；正式战斗按有效参战、击毁/命中、占点和观测时长折算奖励，难度、时长 <a href="MechTrialsCompetitions.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>营区总控与日程</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">营区时钟按“第 N 日 + 8 个时段”推进：清晨 06:00（起床洗漱、早操点名、早餐与医疗早查）、上午 08:30（装备整备、简报、车辆维护、训练与检查）、午餐 12:00、下午 14:30（检修、训练、康复、退休散步与荣誉室）、傍晚 17:00（归营、整理装备、车旁交谈与纪念馆）、晚餐 18: <a href="MechCampSchedule.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>营区场景与角色</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">营区是可自由行走与环视的三维生活空间：集合区/展示位全时段开放并陈列当前地面载具与航空器，宿舍有 8 床位，装备室设整备台与储物柜，医疗室有病床、护理区与康复器材，荣誉室有荣誉簿/退役证书/历代编制墙，纪念馆为静默缅怀空间，食堂有餐桌、饮水区与公告板。 <a href="MechCampScenesCharacters.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>人员外观与工坊</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>服装与试衣</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">人物外观由 4 种体型基础、6 种基础配色、约 25 个外观/服装槽位和约 30 类选项组成，包括性别、体格、动作风格、头像角度、音调、肤色、瞳色、发型、发色、刘海/鬓角/发尾/挑染、胡须、伤疤、痣、二战/冷战/现代/航空上衣、裤装、头饰、内层、手套、面罩、背心、靴子、盔标、徽章、护目镜、耳机、护膝 <a href="MechClothingFitting.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>造型与表演</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">造型工坊包含名册、人物、面容、穿搭、车组、履历、退役、纪念、声音 9 页，可管理全员肖像、编成车组、查看出击/受伤/荣誉履历、退役与纪念档案、试听音色与语音风格；支持多人阵列合影、6 种陈列排布、5 种镜头机位、8 种场景背景、6 套灯光与表情/动作预览，可保存照片并更新人物头像。 <a href="MechStylingPerformance.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>纪念与铭文</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">纪念系统把阵亡、退役与长期服役纳入营区持久记录：阵亡者可保留床位进入“阵亡纪念陈列”或“封存床位”，设置纪念物、遗物、留言与纪念牌，姓名/肖像进入纪念馆纪念墙与荣誉簿；退役者可保留床位或转入退役生活区，生成退役证书、履历、合影与铭文；重要战役、试验纪录和车组事迹可制作纪念牌、铭文与纪念册。 <a href="MechCommemorationInscriptions.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>人员名册</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">人员档案记录姓名、年龄、性别、体格、外观/头像、音色、性格、背景、岗位适配、车组/车辆链接、加入与服役日、状态（在役、疗养、退役、阵亡）、伤情/部位后遗症、出击与里程、击毁/命中、勋章/纪念、关系与信任，状态变更会写入履历并触发营区日程、床位、对话和纪念逻辑。 <a href="MechPersonnelRoster.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>装备与装具</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">单兵装具使用 25 类槽位与 6 大分组：防护（背心、护肘、护膝）、携行（携行具、腰带）、头面（帽盔、耳机、护目镜、面罩、围巾/头套）、手部（左右手套、左右腕表、左右戒指）、挂件（左右胸挂、左右腰挂、导轨、令牌/夹扣）与配饰；分二战、冷战、现代、日常 4 个时代和多系列成品，按体积/重量计入总负荷和 <a href="MechEquipmentGear.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>出击与通信</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">出击前为每个座位选定乘员与着装、检查载具和弹药，记录计划与任务；登车按“走向踏点→抓稳扶手→攀爬/开舱→转身对准→俯身过舱→落座”流程完成，若离踏点过远、车门/舱盖受阻或车辆未停稳则拒绝并提示；上/下车过程中乘员暴露并会受伤害，落座后绑定座位、武器站与通信内话。 <a href="MechSortieCommunications.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>野战与医疗</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>野战行动</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车外行动按位置与状态切换：在车内、选择座位/出口、翻越、着地行走、失能倒地；离车后实体有站立/蹲/匍匐/倒地/翻越/攀爬/上下车等动作和上下车负重转移（基准约 82 kg）。 <a href="MechFieldOperations.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>医疗照护</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">受伤成员按健康值进入不同护理时长：约 ≥88 无需疗养，70~87 约 3 个时段，46~69 约 8 个时段，22~45 约 16 个时段，低于 22 约 24 个时段；疗养期时间以每日 8 时段计，记录受伤时段、预计归队时段、当前健康恢复进度（每天/时段回复健康）、护理与用药安排，康复约按每 1 <a href="MechMedicalCare.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>展示与交换</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展会支持展位车主对外提供五种内容：外观、内构、装甲、蓝图与基础参数；外观与蓝图可直接拷贝，其余需按权限授权。 <a href="MechDisplayExchange.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展会驱动</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展会为最多 10 人（含观战/讲解员）的多人展区，每人占一个展位，可布置展车、展位主题与讲解页，系统同步入场、展位、位置/朝向、速度、表情动作、展车公开数据、权限与讲解状态。 <a href="MechExpoDriver.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>军械展厅</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展厅装配与布局</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展厅以中央大厅与 10 个展位（每侧 5 个）构成，每个展位可自定义 8×8 网格上的展台模块（最多 6 个，含类型/槽位/朝向，槽位不可重复），并选择地面、主题、颜色、标志各约 5 档，以及灯光、栏杆、背景板、屏幕开关；展台模块类型约 8 种，朝向 4 档。 <a href="MechHallAssemblyLayout.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展厅演出与导播</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展厅与工坊提供演出/录制模式：可按时间轴播放车辆总装、拆解、换装/改型对比、车组登车和灯光/走位编排，支持影片模式、实时模式与混合模式、多机位、约 60 秒标准时长和 0.5×/1×/1.5×/2× 速度，镜头可手动漫游、编辑关键帧、切换机位、推拉摇移、景深与不同画面风格；导出 MP4 影片或 PN <a href="MechHallShowDirection.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>展示与整备空间</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展厅与整备</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">锻造展厅把车辆按全部系统、装甲、外部附件、行走机构、动力与散热、武器、弹药、观瞄与电气、驾驶室、内部结构 10 类浏览，支持剖切/隔离、直接操控（旋转、平移、缩放）、拆装、重装、喷漆/涂装、检查焊缝/铰链/转轴/履带片与装配顺序；编辑网格精度 0.001 m，可记录检修点、检查流程、可动机构（炮塔旋 <a href="MechExhibitionHallReadiness.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>机库界面</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">机库以可旋转/缩放/平移的 3D 展台展示当前载具：俯仰限约 0.04~1.12 rad，镜头距离约 5.5~24 m，焦点限制在约 x -15.5~15.5、y 0.8~8.3、z -18~18 m 的包围范围内，相机 FOV 约 51°、近裁 0.15 m/远裁 260 m；默认俯仰约 0.22 <a href="MechHangarInterface.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>引擎与车辆循环</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车辆与航空器声音由发动机、传动、行走和气流循环分层混合：发动机按转速、负载/油门、挡位、温度、进气增压、启动/熄火、故障（缺缸、回火、断油、过热）、是否冷启动和室内外位置调制音高、音量与滤波；电动/混动有电机啸叫与逆变器音，履带/轮式分别使用4类履带带片/销齿/橡胶/重型循环，按左右履带速度、负载、 <a href="MechEngineVehicleLoops.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>枪炮与战斗音效</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">射击音按 4 层（机械击发/炮口爆音/膛口燃气/尾部超压或回波）叠加，每层按口径、装药、初速、炮管长度、是否带制退器、室内/车内容积和距离混合，提供近距干声、远距低频延迟与多方向反射；不同武器（主炮、自动炮、机枪、迫击炮/榴弹炮、导弹发射、APS 拦截、弹着）各有独立音色与尾迹/破空/命中层。 <a href="MechGunBattleSounds.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>乘员语音</strong><small>3 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>通用与英语乘员</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员语音覆盖车长、驾驶员、炮手、装填手和无线电员 5 个角色，按事件表配置角色、优先级（0~3）、情绪（平静/警觉/紧张/激烈）、冷却与是否允许打断；含就绪 4 类、变化台词约 14 类、命中结果 5 类及战斗开始、发现/丢失目标、装填/弹药、受损/起火、部件故障、APS、击毁/胜负、请求支援等约  <a href="MechCrewVoiceEnglish.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>日语语音</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">日语乘员库含 8 个音色（4 个女声、4 个男声），每名角色可设置音色、基准音高、手动/自动年龄音高、音调 -3~+3、情感强度 0~2（克制/标准/外露）、说话习惯 0~2（自然/简练/主动回应）、年龄感 -2~+2 与是否冻结年龄。 <a href="MechJapaneseVoice.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>俄语语音</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">俄语车组采用左/中/右三声道总线分离车长、炮手/装填与驾驶员/无线电的座位声像。 <a href="MechRussianVoice.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>环境音频</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>雨声音频</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">雨声由基础雨幕、阵风、按地面材质切换的雨滴纹理与雨刷/车顶/车窗/水洼/排水等附加层组成：基础雨幕按降雨强度调音量与亮度，阵风风速将风速÷13 限幅在 0~1.2，车辆移动时路面/雨滴层按(|车速|-3)×0.035（限 0~1）放大并随离观察点约 32 m 衰减；地面分软土、硬地、金属/车顶、植被 <a href="MechRainAudio.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>HUD 组件</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">战斗 HUD 以约 1260×700 为参考、可缩放 0.75~1.5 倍并避开刘海/安全区；触控与仪表布局共约 22 个可重排控件（雨刷、行驶摇杆、开火、瞄准镜、自由视角、制动、发动机、弹药、切炮、齐射、机枪、维修、灭火、舱门、烟幕、烟幕组、测距、直射/曲射、导弹架展开、悬挂姿态、自主车组、命中回 <a href="MechHudComponents.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>桌面 HUD</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">桌面 HUD 采用深墨绿底与暖金强调色（底 #151c1e、轨道 #1b2426、面板 #222d2e、边框 #40504d、正文 #f0f0e8、次要 #b6c0b9、强调 #dbb273、半透明 HUD #192222e8），行高 31、仪表留白 74；支持鼠标/键盘快捷键（视角复位、驾驶员/车 <a href="MechDesktopHud.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>移动 HUD</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">移动端采用横屏全屏与安全区布局，默认隐藏系统栏并拦截返回键避免误退；提供虚拟摇杆、开火/瞄准/视角/制动/烟幕等可重排触控键、双指平移/缩放镜头、自动/手动观察与紧凑仪表，适配小屏/刘海/圆角/不同 DPI 与 UI 缩放。 <a href="MechMobileHud.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>菜单与流程界面</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>主菜单与启动</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">启动流程含约 584×312 的入场舞台（心电/心跳与标题动效）、版本修订与授权/隐私政策提示，随后进入主菜单，入口包括生涯模式、自由模式、试车/训练、工坊/兵工厂、军营、展会/联机、设置、模组管理与退出；显示登录/授权状态、版本号、更新公告、未保存草稿/恢复提示、首次进入工坊的引导和外部分享文件提 <a href="MechMainMenuStartup.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>设置与偏好</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">设置按图形、显示、音频、操作、界面、游戏组织，并以可折叠分组显示；音频默认音乐 1.0、车辆 0.9、武器 0.93、环境 0.72、界面 0.78，乘员语音上限 1.3；灵敏度 0.45~1.8；桌面分辨率含 1280×720、1600×900、1920×1080、2560×1440、3840×2 <a href="MechSettingsPreferences.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>主题、皮肤与平台</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>主题与皮肤</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">界面主题按桌面/移动共用的深色工业风：背景 #141618、面板 #202326、接缝 #3a3d40、正文 #f0efe9、次要 #aeb2b2、强调 #e6bb78、良好 #a7c5a4、警告 #f3aa79、失败 #e77f74，并配成套图标字形与控件皮肤。 <a href="MechThemesSkins.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>平台兼容</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">当前主力平台为 Windows 与 Android，桌面/移动共用逻辑但 UI 与渲染策略分层：Android 启动全屏/沉浸、处理安全区与返回键、自动识别 ABI（arm64-v8a/armeabi-v7a/x86_64/x86）与 Vulkan 特性、在自动推荐/Mobile Vulkan/Co <a href="MechPlatformCompatibility.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>服务器发现</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">联机房间有局域网广播与公开目录两条发现路径：局域网约每 1.8 秒发一次广播/查询（标记 armored-engineer-lan），约 5.5 秒无响应即从列表移除，单包不超过约 1200 字节，可发现等待、加载、战斗、结算、开放参观 5 种状态；公开目录约每 12 秒轮询一次、约 20 秒租约、 <a href="MechServerDiscovery.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>协议与传输</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>协议与内容签名</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">联机协议版本约 6（展会房间类型 3），默认游戏端口 27180、发现端口 27179，单房最多 10 个连接；观察者席位记为 -1，随机环境/地图选项记为 -1，房间分享前缀为 ae-room:。 <a href="MechProtocolContentSignature.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>传输与队列</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">传输支持 UDP 直连、局域网广播发现与云中继转发；中继单包上限约 1400 字节、约 3 秒保活、访客约 30 秒无数据回收，房间标识/密钥由约 16 字节哈希派生，中继按房间转发并做限流/心跳。 <a href="MechTransportQueues.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>大厅与对战</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>大厅与聊天</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">大厅支持创建房间、刷新目录、加入/输入地址/密码房、观战席与重连，房主可设模式（3v3/4 人混战/4v4）、3 次出击编成、地图/天气/时段（随机 -1）、吨位上限、初始积分、时间、分房、AI 等级/风格/数量、开始条件与观战人数；每个席位完成 3 辆载具/车组/涂装选择与合规校验（重量不超过上限 <a href="MechLobbyChat.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>同步与观战</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">联机战斗以主机权威模拟 AI、环境、弹道、森林/倒木与弹坑，客户端上传输入并按约 45 ms 输入周期、65 ms 姿态周期、75 ms 野战姿态、150 ms 状态周期同步，输入有效约 400 ms（超时视为松开/中性），首次选车/部署约 20 秒倒计时，阶段依次为房间、加载、选车/部署、倒计时、 <a href="MechSyncSpectating.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>包格式</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模组包支持 json/png/jpg/webp/ogg/wav/mp3/glb/gltf 9 类文件，安装到用户模组目录；清单必须声明 API 与 Schema 版本（只能 1 或 2 且两者一致），API 1 包不允许脚本或权限，API 2 可声明脚本与权限，脚本必须放在 scripts/ 下且为 <a href="MechPackageFormat.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模组运行时</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>运行时与目录</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模组运行时支持 device、launcher、component、event、service 5 类扩展对象，内置 switch、rotate、sensor、display、audio、particles、output 7 种设备；每辆车最多约 32 个活动设备/事件注册，每物理帧每车约处理 8  <a href="MechRuntimeCatalog.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>存档兼容</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">自定义设计/车辆/航空器/生涯/草稿存档记录所依赖的模组 ID、版本、加载链、设备参数与扩展字段，新增历史兼容与占位机制：缺少模组、模组被禁用或版本不满足时，把原始数据保留为“缺失模组草稿/占位”，在界面提示缺少哪些模组并阻止直接进入战斗或提供替换/忽略/修复选项，绝不静默丢失原始设计。 <a href="MechSaveCompatibility.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模组战场与模板</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>模组战场</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模组可提供自定义战场，地图边长约 50~4096 m，路网节点最多约 4096、道路约 8192、建筑约 512、道具约 512；至少需要 2 个路网节点、双方各 1 个不重叠出生点、3 个目标点。 <a href="MechModBattlefield.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>模板</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">模组模板可在兵工厂/编辑器添加新的地面或航空器部件（车体/炮塔/炮/发动机/行走/装甲/观瞄/附件/外观等），也可在复制草稿后对官方或已有部件打补丁、改数值、替换模型、增加挂点/装甲/乘员站位/弹药类型。 <a href="MechTemplates.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>战斗预算</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">优化系统以约 60 FPS 的 16,667 微秒帧预算为基准，把常规工作分为约 320/75/95/145/145/65 微秒六类（日常 AI、乘员准备、乘员美术、环境、远距特效、HUD）；记录物理步与渲染帧耗时，压力取物理耗时 8500~15000 微秒与渲染间隔 21500~41500 微秒的 <a href="MechBattleBudget.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>运行诊断</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">运行诊断缓存最近约 2400 帧统计，按 33/50/100/250/500 ms 分档记录卡顿尖峰、最慢帧、平均/累计耗时、帧间隔与峰值内存，保留约 96 条事件与启动阶段记录；7 个受保护区段为天气覆层与降水、天气高度射线、单车物理逻辑、弹道与命中结算、出击车辆装配、备车分帧装配、命中回放构建。 <a href="MechRuntimeDiagnostics.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>批处理作业</strong><small>2 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>命中计算</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">车体装甲命中/磨损几何支持按路线图批量计算，路线图少于约 48 条边时直接串行；边数足够且同时挂起请求 ≥3 时并行，并行 lane 数在 CPU 少于 8 核时为 2、否则最多 4，高核且挂起 ≥6 时启用 2 条装甲路线 lane；履带姿态单 lane 仅在有待处理项且启用 2 lane 或实例 <a href="MechHitCalculation.md">查看完整条目 →</a></p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>齐射计算</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">齐射计算先筛选可开火炮位，只有当前战场炮弹/齐射弹丸数量 ≥3、且为存活/非演示/非制导等可批量条件时才尝试并行；用车辆包围盒与射线/线段求交筛出候选炮塔与炮位，再按炮塔/火炮安装点、射界、射程、当前指向、装填与后坐回收状态确定可发炮位，多炮塔分别使用各自变换。 <a href="MechSalvoCalculation.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>乘员套件</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">乘员套件把人物外观、装备槽、动作/表情与场景预设统一为可复用配置：包含 25 类装备槽（背心、携行具、腰带、帽盔、护目镜、面罩、围巾、耳机、左右手套、左右腕表/戒指、胸挂、腰挂、导轨、护膝/护肘、配饰等）、4 个时代、6 组防护/携行/头面/手部/挂件/配饰，以及 7 个编辑分组（人物档案、头部与面 <a href="MechCrewKits.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>开发工具</strong><small>1 个细分机制</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>目录生成</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">官方样车目录由 31 辆样车（ID 从 -10 至 -59，非连续）生成，包含重型突击坦克、安全坦克 A/B/C、进攻坦克、突击坦克、通用突击坦克及其 BV/B/BVM 改型、支援坦克歼击车、突破坦克 AV/AVM、T-72B/BV/B4A、便携战斗车、驯犬员 A/B/BM、柴犬/E/EM、T-62 <a href="MechCatalogGeneration.md">查看完整条目 →</a></p>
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
<summary><span class="mech-tree-kind">细分机制</span><strong>主循环</strong><small>独立条目</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">主入口负责全局初始化与场景切换：先读取设置/平台能力、配置渲染后端与窗口/全屏策略、检测上次异常退出或渲染失败并弹出安全模式（可临时用安全画质启动且保留原设置），再按提示进入主菜单、生涯终端、自由模式、工坊/兵工厂、军营、试验场、机库、舰船/航空、联机大厅、网络战斗与设置等场景。 <a href="MechMainLoop.md">查看完整条目 →</a></p>
</div>
</details>
</div>
</details>
</div>
</details>
