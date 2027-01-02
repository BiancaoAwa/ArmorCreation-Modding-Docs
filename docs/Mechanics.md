# 机制界面

本页按系统汇总《装甲工程师》（ArmorCreation，简称 AC）的机制分类与专题入口，对应游戏 `0.81.1`。当前共 **30 个系统**、**165 个细分机制**与 **14 篇机制专题**。

本页与各细分机制只说明**机制结果、数值口径、接口效果与模组可见行为**，不公开反编译源码、内部函数、内部调用链、脚本路径或逐脚本条目；完整反编译产物只在本地保留，用于版本变化核对与差异比较。本页已按 `0.81.1` 汇总全部细分机制的机制结果，后续版本按实际变更脚本逐项核对后回填。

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
<p class="mech-subcategory-note">基础装甲覆盖车体 11 个面（顶、底、左右侧、首上/首下、尾上/尾下、台阶底面、左下/右下侧）及炮塔各面（顶、底、左、右、正面、背面），单面 8~300 mm，材料为均质轧制钢/铸造钢（密度 7850/7700、防护系数 1.0/0.91），焊接/铆接/螺栓边缘系数 0.95/0.72/0.81，方向双向、仅向外或仅向内。附加板最大 150 mm，含 5 种预设与矩形/梯形/六边形/自定义轮廓。复合装甲支持矩形/楔形/梯形/圆弧/椭圆/多边形、贴面/支座/双轨/四角支柱、最多 32 点与 4 切口、间隙上限 0.6 m、蒙皮间隙 0.0025 m；分层材料 2~150 mm、最多 12 层，含钢、陶瓷、纤维、铝、弹性层与空气间隔。模块化装甲最多 48 项、9 种母胚（方块/长方/梯/楔/多边/圆及平面/斜面/多边形贴合），轴 0.08~4.8 m、厚 4~280 mm、最多 12 层，提供正常/半透明/空壳/内部编辑四种视图；外挂裙甲单板宽上限 7.1 m、全长上限 16 m，全长侧裙 6 类、3 区段、4 种材料，结构延伸式耐久 ×2.15、质量 ×1.12。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>碰撞与磨损</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">碰撞与磨损覆盖基础装甲面、复合/分层装甲、附加板、模块化装甲、外挂裙甲、全长侧裙与车体结构；命中按厚度、材料、层序、连接边系数、安装方向与间隙计算防护，并把受击记录为表面磨损。磨损以约 0.28 m 单元索引，每单元最多 12 个痕迹、每网格 24 个、最多 3 组疤痕网格、待处理痕迹上限 32，移动端/桌面每帧分别最多提交 6/12 个；烧蚀、弹孔、剥落与残骸热状态会叠加到外观和耐久表现。</p>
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
<p class="mech-subcategory-note">反应装甲布局有单块、四联组、板式侧挂、书包式侧挂与〈型；型号含 Kontakt-1（7.4 kg，破甲减伤 57%）、Kontakt-5（18 kg，破甲 65%、APFSDS 21%、APDS 19%、AP 13%）、Relikt（28.5 kg，破甲 73%、APFSDS 36%、APDS 32%、AP 23%、HESH 42%）、ARAT I/II、利刃和反应5（24.2 kg，破甲 70%、APFSDS 29%、APDS 25%、AP 18%）。最小背衬 25 mm，侧挂范围约 0.1×0.06~8.5×3.9 m；状态含完好、轻损、重损、结构失效未爆、已触发、脱落，触发来源含直击起爆、直接冲击起爆、连带、范围、爆压与破片，并会出现承载件带落、挂架断裂和外壳受击。</p>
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
<p class="mech-subcategory-note">APS 部件分外部感应设备、外部防御模块和车内电子设备三类，系统含鸫 Drozd（早期扇区式硬杀伤）、竞技场 Arena（塔顶全向雷达+多联装拦截弹）与战利品 Trophy（四面平板相控阵+旋转自动装填拦截炮塔），每套提供标准套装预设；全车最多 24 个部件，安装位置需满足挂点、朝向、遮挡与供电条件，并通过部件/电池/发动机资格检查。运行状态含关闭、开启、待机、恢复中、库存耗尽、供电不足、模块损坏与配置不完整。</p>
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
<p class="mech-subcategory-note">涂装目录分英、美、苏/俄、德、C系、法六系，覆盖二战早期至现代七个时代，区分出厂风格、制式复刻与战区外观复刻，提供出厂、轻度使用、长期服役、战场老兵四级磨损；磨损通道含褪色、掉漆、局部锈蚀、积灰和基础污渍。0.81.1 含 72 项预设涂装与 17 项底纹，支持涂装色/徽标继承、窗体/部件材质绘制、保存与套用。</p>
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
<p class="mech-subcategory-note">模型层把设计编译为车体/炮塔壳体、装甲板、复合层、外挂裙甲、内部设备和附件网格，统一使用材质与表面处理缓存（材质缓存上限 384、表面处理缓存上限 96）；按设计签名复用几何、网格与实例，输出涂装、装饰、窗体、内部设备和战斗内构的渲染批次。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>资源与批次</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">资源存储按设计编译结果缓存模型、材质、纹理和实例，并按材料/顶点/批次合并视觉批次；支持资源复用、失效清理、按视角与距离分批提交，减少重复实例和运行时构建开销。</p>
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
<p class="mech-subcategory-note">支持固定/旋转炮塔、摇摆上/下塔、炮盾、炮圈与炮塔吊篮：炮圈有 9 种外观，吊篮有 7 类（平台/开放框架/圆筒全吊篮/半开放/紧凑/局部框架），旋转驱动分手动、发动机与电力，手动/助力/电力各有多种型号。炮盾有无炮盾、平板、弧形、宽幅整体、铸造猪鼻、内嵌铸造六型，按 24 段曲面装配；放置时校验炮口轴线落在有效装甲面、炮盾边缘不超出塔面、与炮口/观察设备/舱门间隙。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>炮膛与炮管</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">火炮循环与炮管呈现围绕闭闩、装填、开闩、击发、膛内、退壳、离膛等状态组织，炮管由身管、炮口、炮闩、后坐、抽烟、热护套和辅助设备组成；支持身管分段、轮廓、粗糙度、膛线、磨损与积碳，后坐行程/复进与热状态参与循环。炮口/炮尾/抽烟装置既可换外观也会影响热与装填表现。</p>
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
<p class="mech-subcategory-note">供弹机构由待发弹、左右弹鼓/弹仓、取弹顺序、备用弹、层弹架、转运机构、驱动与推杆组成，运行状态分补充、就绪、装填、退弹、暂停补弹。可模拟炮闩失效、炮塔脱离、装填手离岗/失能、共用转运卡滞、断电暂停、隔离门卡滞、左右鼓驱动失效和当前弹种耗尽；支持人工接管并记录卡滞/驱动/隔离门故障。</p>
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
<p class="mech-subcategory-note">制导武器按手动控制、瞄准跟随与红外制导三种模式分类，包含炮射导弹、手动导弹、瞄准跟随导弹和红外制导四组，按早期/冷战/现代分阶段，具备 M01~M20 等具体弹型与 SS.11、红箭-9、红箭-12、毒刺、西北风等代表；可挂到坦克炮管/发射架或直升机挂点，使用 opt02/03/04/05、nv01/03、th01/02 等瞄具制导。红外弹需锁定热源，否则提示无法发射；控制模式决定飞行修正、尾迹与命中方式。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>烟幕释放</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">烟幕发射器最多 16 管、单组最多 12 管，单发弹重 0.58 kg，烟云寿命约 60 秒、半径约 6.4 米；布局含并排双箍、紧凑簇式、扇形展开、快速烟幕箱、自由排列、早期支座，排列含单排/双排/上下错列/逐管自定义，发射组可按安装位置/左组/右组/指定组划分，模式含左右同时、左右交替、单组、齐射、分批和自定义顺序。烟幕类型含持续发烟、快速爆散、多光谱与复合成幕，调校含均衡、宽幅覆盖与延长留烟；另可由发动机主动排烟口开启/关闭，发射受岗位、已装弹管和控制编排限制。</p>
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
<p class="mech-subcategory-note">传动总装由动力合流器、分动箱、双流转向器、桥组离合、桥差速器、终传动、牵引发电机/控制器/电机、中间支承、转向齿轮箱、可控离合器与独立油冷器等部件构成；差速器分开放、限滑、锁止、自动锁止，连接形式含主传动轴、半轴、动力电缆、直接法兰与冷却管。方案按左右/前后/组输入组织，输出各桥扭矩与转速、换挡及转向关系。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>传动部件与适配</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">传动部件需与发动机输出端、行走轮轴/履带主动轮、冷却与电气接口匹配，安装校验接口类型、功率/扭矩、尺寸、质量与油冷需求；各部件按输入/输出接口、冷却管、动力电缆或直接法兰连接，并支持差速锁、转向离合、双流转向和终传动减速比配置。</p>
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
<p class="mech-subcategory-note">车载电网含发电、储电、配电和用电管理，输入/输出效率约 0.94/0.95；电池组要求同规格分组、串联缺块或电压不符会报错，支持隔离单元与重组。运行状态含基础发电、已隔离、燃油耗尽、APU 停机、停机、缺少牵引发电机；按负载优先级供电，显示功率不足、降功率、限载、亏电剩余分钟和回充功率，断电会影响炮塔、APS、灯光、仪表、热管理与模组设备。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>电源与部件</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">电源部件含 5 类蓄电池（早期铅板、标准野战、大容量重型、紧凑密封、现代模块化）、3 档附属发电机（约 3/8/18 kW）、辅助动力单元（约 6 kW）、牵引降压电源（约 12.5 kW）与低压隔离转换器；电压支持 12/24/48 V，具有容量、充放电功率、质量与接口限制。</p>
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
<p class="mech-subcategory-note">车灯与照明最多 64 个灯具、16 个照明组，类型含圆形/方形前照灯、尾灯、大型探照灯、小型射灯、LED 灯组与防空灯，分二战/冷战/现代风格；状态含已关闭、开启中、供电不可用、已损坏，尾灯有手动及自动行车/制动/倒车/制动+倒车模式。灯具受电网供电、开关分组、损坏与舱门/战斗状态控制，并影响夜间可视距离。</p>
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
<p class="mech-subcategory-note">底盘套件可保存为完整底盘、单侧履带组、独立轮组、悬挂与安装座四类范围；包含悬挂型号/偏移/调校、弹簧刚度、阻尼、自动 K/C、静载车高、行程、姿态 trim、弹簧缩放与垫块位置等字段，挂载到车体轴位/负重轮支架，决定轮距、轴距、离地间隙与重量分布。</p>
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
<p class="mech-subcategory-note">履带分传统钢制、加强防滑、橡胶衬垫、现代重型四型，节距分别约 0.148/0.168/0.158/0.184 m，质量倍率 1.0/1.14/1.10/1.28、附着力倍率 1.0/1.08/1.04/1.07；履带板长度 0.10~0.36 m，装配间隙约 0.006 m。轮组含负重轮/主动轮/诱导轮/托带轮（最多 4 个托带轮），排列有随轴对齐、履带居中、重叠双排、交错三排，轮间距 0.18~0.48 m、橡胶参数 0.65~1.4。履带宽度/节距/松紧与地面材质共同影响牵引、接地压力、速度、扬尘/泥雪附着与损毁/脱落。</p>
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
<p class="mech-subcategory-note">热网络由换热芯体、风扇、循环泵与管路四类部件构成，芯体有 10 种预设（紧凑单排、大型平置、重型深层、分体双芯、细长侧装、双联并联、超厚重型、环形涡壳、机油散热、增压中冷），冷却模式含液冷、自然风冷、强制风冷和燃机进排，接口有正/背/右/左/顶五面，百叶有 9 型（空孔、防弹栅栏、固定/活动防弹百叶、重型防弹百叶、防雨防尘百叶、重型防护百叶、翻盖检修百叶、平齐装甲检修盖）。热方案可自动补齐泵与双管形成闭环（槽位不足时提示），并显示部件温度、输出百分比、有效风量、功耗、回路液量与泵/风扇转速。</p>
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
<p class="mech-subcategory-note">散热硬件含芯体、风扇、泵、管路与百叶/检修盖，参数覆盖换热面积、芯体层数/排数、风量、泵流量、液量、功率与安装位置；风扇反转/停转、百叶关闭/净面积不足、进排风受阻、隔舱阻断、缺液、泵停转、管路失效或断电都会降低散热。求解输出各发动机温度、输出百分比、有效气流 m³/s、功耗 kW、回路液量与泵/风扇状态，并触发过热降功率与故障。</p>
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
<p class="mech-subcategory-note">单车与交战模拟综合动力、传动、悬挂、接地、武器、装甲、热管理和乘员状态，提供自由、跟随、俯视与战斗内构观察；遥测显示车速、挡位、发动机温度、负载、左右履带线速度或轮胎接地数、滑移百分比和部件状态，可暂停/重置/切换目标。悬挂姿态调整需低速、车轮接地且悬挂完整，维修/灭火阶段禁止移动。</p>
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
<p class="mech-subcategory-note">损伤状态有完好、轻度受损、严重受损、失效，覆盖车体/装甲、炮塔与炮盾、火炮/炮闩/炮管、供弹/自动装填、火控/稳定器/测距/瞄具、发动机/变速箱/散热/热管理、履带/车轮/悬挂/终传动、电源/电驱、烟幕、舱门/指挥塔、APS、模块化装甲、观察窗与乘员；命中结算包含穿深、跳弹、转正、复合层路径、反应装甲削减、破片和爆压，可触发部件损坏、弹药/燃料殉爆、乘员伤亡、车辆失效与残骸。维修基础耗时约 4.2~14.5 秒，部件起火会中断维修。</p>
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
<p class="mech-subcategory-note">工作台提供快速建造、精细建造、专业建造三档，拾取粒度分部件、结构面、顶点，可切换内构视图、正交/透视、自由/跟随/俯视等相机并聚焦选中件。撤销/重做最多保留 50 步且总内存上限约 64 MB；拖拽预览约每 135 毫秒刷新，悬停高亮约 24~32 毫秒节流。所有表单通过统一校验清单列出错误与警告并可直接定位；车辆摘要显示核心指标，支持新建空白底盘、选用母胚并自动配平、保存草稿与恢复上次会话。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>部件面板</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">部件目录分 11 个顶层类别、约 53 个二级页面，覆盖车体与炮塔、动力、武器与弹药、车组、装甲防护、内部结构、火控观瞄、辅助设备、涂装装饰、传动与行走。目录支持独立展开/收起、关键词搜索型号与分类、悬停/选中高亮、快速安装候选和安装点预览；部件按宿主过滤，已占用挂点、尺寸不合或缺少前置条件的部件会灰显或给出原因。</p>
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
<p class="mech-subcategory-note">装甲表单按基础装甲面、附加板、复合/分层装甲、模块化装甲、反应装甲、外挂/全长侧裙和 APS 分组，支持材料与连接方式选择、逐层铺叠、方向与间隙调整、阵列复制和贴合轮廓绘制。界面实时显示覆盖率、总质量与防护变化，并校验层厚/层数超限、安装间隙不足、间距过大、悬空与重叠、ERA 背衬不足 25 mm、APS 缺挂点或供电等错误。</p>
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
<p class="mech-subcategory-note">动力表单编辑发动机族、气缸数与布局、尺寸/功率/排量倍率、增压形式、排气外观和发动机数，并提供质量、功率、排量与散热需求即时读数。传动表单按主传动轴、半轴、动力电缆、直接法兰和冷却管建立连接，可配分动箱、双流转向、桥离合、差速器与终传动；界面校验接口类型、功率扭矩、尺寸、质量与冷却接口，并提示缺变速箱、轮端未连接或传动路线冲突。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>悬挂履带</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">行走表单以底盘套件组织悬挂、主动轮/负重轮/诱导轮/托带轮、履带板和轮轴，可保存完整底盘、单侧履带、独立轮组或悬挂安装座四类范围。支持悬挂类型、行程/弹簧/阻尼倍率、五种姿态、履带节距/宽度/松紧、轮组排列、最多 6 轴轮式布局及轮胎/轮毂/转向组合；实时显示轴距、轮距、离地间隙、轴荷与接地状态，并校验轮轴悬空、轮组穿插、履带与车体干涉。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>散热热管理</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">热管理表单按芯体、风扇、泵、管路与百叶/检修盖搭建热网络，提供 10 种芯体预设、4 种冷却模式和 9 型百叶，可自动补齐泵与双管形成闭环并在槽位不足时提示。界面显示各发动机温度、输出百分比、有效风量、功耗、回路液量、泵/风扇转速及漏液/卡滞/断电状态，并校验管路未闭合、百叶净面积不足、进排风受阻、隔舱阻断与检修盖被占用。</p>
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
<p class="mech-subcategory-note">工程分析提供静态与行驶平衡视图，重心检查以 0.75/0.9/1.0 为质量分布提醒阈值，接地支承以 0.995 为满载支承与 0.72/0.81 为警告/严重阈值；逐轮负荷超过名义 3.05 倍或预设接地超过 4.15 倍判为异常，悬挂回弹/压缩余量不足 5 cm 或触底提醒。界面还显示轴距、轮距、离地间隙、离地角、接近/离去角、单位功率、估算车速、装甲/质量/热/电/乘员预算及错误定位。</p>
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
<p class="mech-subcategory-note">Pro 建模以顶点/边/面编辑自由网格，支持挤出、内插、环切、桥接、切割、倒角、延伸、焊接、开孔、板片生成、分割、镜像与合并；截面由 3~256 个点构成，最小面面积约 2e-5 m²，并检测自交、开放边、非流形边与重复顶点。自由结构最多 16,000 个顶点，截面间距约 6 cm、最小装甲间距约 12 cm、几何缓存 18 项；镜像按 3 mm 容差合并重叠，按 1 mm 容差判定中线，网格清理/焊接容差分别约 5 mm 与 12 mm。</p>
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
<p class="mech-subcategory-note">可读取设计草稿、部件模板、Pro 网格与参考几何，切换正视、侧视、顶视、底视、正交/透视、线框/实体/半透明/X 光与隔离模式。视图可叠加热力/装甲/质量中心、法线方向、开放边、非流形顶点、尺寸标注与错误列表，并支持显示/隐藏单件、剖面查看和聚焦选中区域。</p>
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
<p class="mech-subcategory-note">蓝图分享包以 AEV1 头标识，纯文本 JSON 上限约 8 MiB、压缩包约 2 MiB、单文件约 40 MiB，并带 64 位十六进制 SHA-256 校验；内嵌设计、作者、来源、说明、许可、缩略图与相机状态。支持设计、车辆副本、车组和蓝图复制，可禁止二次分享或附带模组信息；解析时校验版本、签名、文本/长度、资源引用与嵌入内容，超限或畸形包会被拒绝并提示具体原因。</p>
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
<p class="mech-subcategory-note">启动与载入时会扫描设计、航空器、生涯草稿与分享缓存，校验文件头、版本、哈希、资源引用和模组依赖。检测到缺失/禁用模组、版本不符或损坏文件时，会将条目转为占位或草稿并提示缺失项，保留原始数据副本与来源信息；可修复引用或重新指定依赖后恢复，无法恢复则隔离到恢复目录，不静默覆盖另一份设计。</p>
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
<p class="mech-subcategory-note">航空结构以翼面、机身、尾梁/尾翼、短舱和挂架组成，支持平直/梯形/后掠/三角/椭圆等平面形状，按翼展、根弦/尖弦、后掠角、上反角、安装角、厚度比计算参考面积、展弦比、梯形比、平均气动弦与结构质量。机身和尾梁可分段设置截面、长度、宽度、高度、收分和装甲/材质；机翼可设 0~8 个挂点、副翼/襟翼/升降舵/方向舵/扰流板，并实时给出空重、翼载、展弦比、燃油容积、重心与惯性矩。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>动力与旋翼</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">航空动力最多 8 台发动机，包含活塞、星型、涡桨、涡轴、涡扇与电动等族系，支持 3 种安装方式、额定功率多档倍率（约 0.45~1.55）、单发/双发/多发布置及标准 1850 kW/重型 2750 kW 传动箱。发动机质量随功率、尺寸、气缸数增长，燃油消耗与热负荷随转速、油门和环境密度变化；旋翼可设 2~8 片桨叶、1.4~14 m 半径、0.12~1.6 m 弦长、-20°~+20° 扭转，桨尖速度限幅约 120~330 m/s，尾桨 2~8 片、0.7~4.5 m，界面显示盘载、推重比、悬停/前飞需用功率、油量和失效状态。</p>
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
<p class="mech-subcategory-note">舰船总体设计以船体、甲板层、舱室/区域、上层建筑、动力、武器、观瞄、雷达、烟幕、干扰、救生、起重机、锚泊与舱门组成，提供约 8 种船体类型、4 个初始模板、18 个舱室上限、8 类设备与 6 档推进预设（约 2×2500 kW 至 2×12000 kW 及核动力档）。船体可设长度、型宽、型深、吃水、方型系数、球鼻艏、舷弧、外飘、甲板层与船壳板；材料按 8 mm 阵列布板并计算质量、浮心、重心、装甲与结构强度。可配置 13 种涂装、15 项设施、14 种隔墙、走廊最小/标准/最大宽度约 0.6/1.2/2.4 m、7 类开口（高度约 0.32~2.0 m）及 60° 梯道，并检查舱室越界、干舷/稳性、动力与武器接口。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>内部空间</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">内部空间将船体沿甲板层剖分为舱室，支持隔墙与开口、梯道、门和舱口，计算各舱面积、净面积、体积、核心区、设备数与功率负载，以及浮力、稳性、干舷和载员条件。通行剖面设 0.6 m 步行、0.8 m 通道、1.8 m 车辆三种，最小门宽约 0.45 m、最小门高约 0.32 m、舱口面积约 0.96 m²；按甲板层和区域统计占用，校验舱室越界、重叠、无入口、设备超容、通道不足与上下层不连通。</p>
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
<p class="mech-subcategory-note">港口试航区覆盖约 1.8×1.2 km 水域，主港池约 676×554 m，设计水位约 1.4~8.2 m、浪高上限约 7.88 m，水底地形按约 5 m 网格生成，深水航道宽约 38 m，泊位与码头前沿以约 4.2 m 靠泊宽度布设，岸线、防波堤、灯塔、浮标、栈桥与吊机组成港区。水面网格按 2,120 个船壳面片计算浮力，沿船长取 16 个横截面采样，提供干舷、吃水、横稳心高、横摇/纵摇、推进、舵效、浅水搁浅、碰撞与尾迹表现。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试航与表现</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试航支持外观、舱室、航行三种查看模式及 10 个相机机位，可切换自由环绕、跟随、舰桥/甲板/舱内视角并显示航速、车钟、舵角、主机转速、吃水、纵倾、横摇、舱室进水与损管状态。航行按潮汐/海况、风浪方向、附着力与推进功率计算加速、回转、倒车、失速、搁浅、碰撞和拖带；船体有 378 个水密舱与 172 个水密盖、约 26,780 m² 船壳，破损进水按 7 级发展，可关闭舱门/水密门控制进水，沉没或失稳后进入残骸/救援提示。</p>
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
<p class="mech-subcategory-note">战场 AI 在占领、防守、支援、侧翼四种角色间按载具防护、机动、火力、健康度、到目标距离、既有任务与性格权重评分分配；六种战术性格为激进型、谨慎型、防守型、游走型、支援型与均衡型，各自给出推进速度、反应时间、攻击性、探测距离、连射倾向、技巧、谨慎、守点、游走和支援 10 项权重。队长可下达原地警戒、前往指定点、跟随、返回、请求支援、前往此处、守住此处、集中/分散行动、跟随我、掩护我、优先攻击、撤回与恢复自由行动等指令，个人指令 TTL 约 45~120 秒或无限期，编队抵达半径默认 4.2 m，守点容差约 2.3 m；AI 还会按目标点覆盖度动态补位并避免全队挤在同侧。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>感知与火力控制</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">AI 分新兵、普通、熟练、精英、老兵五级，等级每差一级以 ±0.5 难度修正反应时间（约 ±24%）、技巧（约 ±0.13）与决策间隔（0.27~0.39 秒并随等级缩短）。目标选择综合 110 分基准、距离扣分（0.27/米）、朝向对准 16 分、风险、清晰度 11 分、目标宽度与既有交战惩罚；记忆目标保留约 3.2+0.85×等级 秒、有效距离约 92+18×等级 米。反应延迟由性格与随机扰动决定，开火前检查炮口、射界、装填、弹药、稳定、测距与遮挡；命中确认分红字未击穿、击穿、跳弹、阻挡与击毁，并据此反馈乘员语音和后续决策。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>检查器</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">AI 检查器以可暂停的时间轴展示每个 AI 的编号、队伍、等级与性格、当前指令及剩余时间、角色分配、行动状态（搜索/转移/交战/规避/维修）、速度与路径点、记忆接触、感知来源与距离、目标评分拆解、交战对象、反应倒计时、装填/火控状态、生命与部件健康、车组状态、沟通记录和最近决策原因；可切换选中车辆、跟随其视角、显示路径/目标点/射界扇面、过滤队伍与导出快照，不向玩家战斗 HUD 暴露调试字段。</p>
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
<p class="mech-subcategory-note">自定义战斗与遭遇战支持 3v3 团队战、4 人自由混战、4v4 团队战，每名玩家最多 3 次出击并可编成载具、乘员组、AI 等级/性格/数量、地图、天气、时段、权重区间（±1.0 或自定义）、吨位上限与据点分数。团队战初始积分为 1000，占领耗时 20 秒并按每秒 2 分扣减对方积分，时间上限 900 秒；自由混战 600 秒。胜负按全部载具被消灭、积分耗尽、时间到积分/击毁数与剩余载具、或自由混战最后存活及得分判定，平局显示原因；部署阶段预留出生点、进入倒计时并处理准备与加载同步。</p>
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
<p class="mech-subcategory-note">战斗界面以 1260×700 参考布局按 0.75~1.5 倍缩放，提供精简/标准/工程监测三档 HUD，可在全部/仅主炮与导弹/关闭之间切换受击镜头；HUD 含方位、转速/车速、炮塔与火炮姿态、测距、弹药、装填、稳定器、油量/温度、车组与模块状态、积分/时间、击杀与伤害流水、无线电和占领提示。战斗内以红/黄/白标记跳弹、阻挡、击穿、击毁与致命部件，显示来袭方向、弹道轨迹/破片、后效与部件损坏；地图与小队面板支持下达命令、标记目标、查看集结点与占领区，辅助显示与语音可分别关闭，避免遮挡视野。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>记录与观察</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">任务记录统计每辆车与每名乘员的出击次数、行驶里程、开火数、命中/击穿/跳弹/阻挡、击毁、伤害、受伤/阵亡、完成指令、占据点和耗时，并写入战后结算与乘员履历；观察模式支持自由飞行、跟随存活车辆、俯视和切换多目标，飞行速度分 8/18/36 m/s 并可按 1.8 倍加速，显示观察 HUD 中的剩余载具、双方队伍、比分、计时、目标信息和切换目标/上一人按钮；车辆被毁后保留约 4 秒残骸视角再提示切换，防止镜头卡在失效载具上。</p>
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
<p class="mech-subcategory-note">火炮观瞄含直射、辅助曲射、火炮俯视、手动四模式，缩放 0.65~18 倍，方位可 360°、俯仰显示范围约 -35°~85°，可在四种硬件样式间切换；火控计算目标点、弹道飞行时间、落点与射界，提示“火炮尚未转到位”“弹道受阻或超出射界”“无有效落点”等状态。车长 FPV 支持可调基准视场 70°~95°、6× 望远镜、潜望镜切换、露头高度 0~100%（5% 步进）、开舱/闭舱与方向指示；驾驶面板显示车速、转速、挡位、油量、水温、蓄电池、气压、各灯/舱门状态和故障灯，支持构件视线点击检查。</p>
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
<p class="mech-subcategory-note">气候系统区分 6 种天气（晴天、大雨、雷雨、阴天、雾天、降雪）与 4 个时段（正午、黄昏、夜晚、清晨），并扩张为 29 项气候预设，组合云量、云高、降雨、降雪、空气雾、局部雾、风速、阵风、雷电、扬尘、湿润、积雪、雾墙等约 15 个字段；参数范围包括云高 180~2800 m、风速 0~30 m/s、阵风周期 1~20 秒、雷电 0~18、降水/积雪/湿润 0~1。地表随降雨变湿、积水、泥泞，随降雪覆盖和压实，并影响附着力、滚动阻力、植被摆动、车辙/脚印、雨刷、车窗水滴、排烟与热信号。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>天气与气候面板</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">气象与光影面板分常用、时间、天空、降水、风场、雾气、地表、雷电、音效、时间轴、个人预设 11 页，可调时刻 0~1439 分钟、天气预设、云量/云高、雨/雪/尘、风速/来向/阵风/周期、空气雾/局部雾、初始湿润/积雪及雷电强度。支持 0~3 种时间轴模式、逐帧关键帧序列、循环/轴暂停/冻结、4 个场景预设（试车场金色黄昏、机场雨夜、雪林清晨、雨后初晴）和两套自动演变节目；配置保存到用户环境文件，并可分享长文本参数或恢复默认。</p>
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
<p class="mech-subcategory-note">地貌由试验场/各区域地图高度场、远景山脊、农场/林地/建筑轮廓组成，地平线模型以中心 (0,-20)、半场 130×120 m 铺设，接缝步长 2.5 m，按 0/8/18/32/48/67/93/123/159/202… 米等 10 个距离带混合高度，分近坡、低丘陵(约 24~70 m)、中山(约 100~270 m)和雪线山脊(约 360~800 m)四级，远处地形逐渐汇入全景底图。天气与时间驱动雾、能见度、云影、湿润/积雪着色和风场；地图边界、高地高度、山脊走向与雾色共同决定狙击/观察视野和弹道遮蔽。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>植被</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">林地约 16 m 分区，含 7 种乔木（高度约 6.2~12 m、干径约 0.14~0.245 m），按风、雨湿、积雪、撞击和爆炸驱动弯曲；树干有断裂/连根拔起阈值（约 21~44）与根部力矩（约 144~249），倒木寿命约 30 秒、淡出 2 秒，可被切割并在约 0.36 强度处折断，枯树/烧焦树进入残骸池并可在小地图/观察中标记。草甸按 8 级画质分出 0~16 片草叶、8 级中/远景层、喷雾密度与上传带宽（约 7~25），支持生长阶段、冬季枯黄、踩踏/车辙、踩倒与恢复；爆炸、车灯、热源会驱动草/烟/雪飞散并产生落叶、木屑与烟尘。</p>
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
<p class="mech-subcategory-note">弹着系统按材质产生尘土、金属火花、混凝土碎屑、木屑、水花、雪雾与弹孔，并在表面记录弹痕/烧蚀/剥落；弹痕上限约 6000 个、128 个区块、384 个批次实例，同一位置约 0.02 m 内只保留一枚，单区块最多约 1024 个，约 16 m 合并、约 32 m 分块流式卸载。地形弹坑场以约 260 m 范围、4096 px 高度/遮罩贴图和约 0.35 m 采样步长更新，最多约 74 个局部坑体、每坑 4×4 分块避免接缝，同屏最多保留约 3 组大弹坑网格，并将地形凹坑、植被倒伏和车辆通过性同步到物理与寻路。</p>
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
<p class="mech-subcategory-note">烟尘系统使用 512 个烟团预算、同时最多 8 个活跃烟团、每团 64 个粒子打包提交，支持固定、漂移、膨胀、消散、受风/雨/雪影响和遮挡探测（约 0.23 浓度阈值）。烟幕弹生成 60 秒、半径约 6.4 m 的持续/爆散/多光谱/复合烟云，并阻挡光学/热像视线；发动机排气随负荷、温度、挡位、冷启动、油门突增、磨损与受损产生黑烟/蓝烟/白烟，排气口朝向、风、雨和舱室密封决定是否倒灌乘员舱。履带/轮胎产生地面尘、泥水、雪雾与尾流，车辆涉水/泥地留下轮辙与水花。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>火焰与爆炸</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">火焰与爆炸分车辆起火、燃料/弹药殉爆、发动机回火、炮口焰、导弹尾焰和烟幕爆散：车辆起火点最多 8 处，按火源位置、强度、风与供氧蔓延，产生热、光、烟、爆裂声与持续伤害，可被灭火器、断电/断油和舱盖密闭影响；爆炸使用冲击波球形/锥形范围、破片射线、闪光与音爆，计算爆压、破片初速、距离衰减、遮挡和地表反射。燃料/弹药舱被引燃时按存量与舱室压力触发二次爆炸/抛塔；火焰熄灭后留下烧焦、烟痕、残骸与热余温。</p>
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
<p class="mech-subcategory-note">受击反馈含命中方向弧、击穿/跳弹/阻挡/击毁文字与颜色、伤害数值、乘员语音、屏幕震动、镜头冲击、准星偏移、装填与部件失效提示、音频低通/铃声（乘员失能时）；受击镜头有全部、仅主炮与导弹、关闭三档，主炮/导弹命中时自动拉近命中点、显示穿深路径与后效，延迟约 2~3 秒返回，支持手动切换慢动作与跳过。炮口后坐、炮塔震动、悬挂冲击、履带扬尘、雨刷/玻璃雨滴、车身脏污/磨损和燃烧热浪均按距离与可见性分级播放，关闭受击镜头不关闭伤害提示。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>特效资源管理</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">特效资源按画质与距离分级：烟/火最多 8 个高细节体，远处使用简化粒子/公告板；弹痕、弹坑、烟团、碎片、贴花、光源与音源使用对象池、批处理和上传打包，超出预算时优先保留近处与战斗相关效果。粒子默认关闭或降级阴影、限制同屏数量、合并实例缓冲、对不可见对象停更；车辆残骸/倒木/大弹坑定期裁剪并保留碰撞与视觉一致性。设置中可独立调雨、烟、影、粒子、视距、反射、贴地/植被等质量档，诊断会统计活跃粒子、批次与预算溢出。</p>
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
<p class="mech-subcategory-note">战场框架统一加载地图描述、地形/高度、地表材质、道路/可通行网格、建筑/掩体、水面、植被、天气、出生点、目标点、边界、小地图和可破坏物。地表至少区分柏油/水泥/土路/草地/泥地/雪地/沙地等 7 类，对应滚动阻力约 1.0/1.12/1.35/1.55/1.78/2.25/2.8、附着力约 1.0/0.94/0.82/0.68/0.52/0.44/0.34，并影响车速、转向、扬尘、印痕、陷车和爬坡。路网约含 1,133 个节点、1,898 条边，AI 用 A* 或缓存路径寻路，按路面代价、坡度、障碍和车辆宽度筛路，提供高度采样、视线/遮挡、最近道路、随机点与区域查询。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试验地图工具</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">地图工具提供地图选取、高度/地表刷、平整、坡度、道路绘制、植被/建筑/道具放置、出生点/目标点、边界/小地图、资源统计、校验与保存等编辑流程，并复用同一战场描述生成小地图/预览、缩略图和元数据。校验地图边长约 50~4096 m、高差/坡度、路网连通、双方出生点与至少 3 个目标点、坐标与尺寸越界、建筑/道具/道路/节点数量预算（节点 4096、道路 8192、建筑 512、道具 512）与资源大小；不合格的地图不能进入战斗或发布，保存前自动生成可读预览。</p>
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
<p class="mech-subcategory-note">边境城镇约 242×290 m、面积约 70,180 m²，3 个据点，4 种天气与 4 个时段，支持 3v3 团队战与 4v4；地形以南北向主街、广场、集市棚、砖石/木结构低层住宅、院墙、窄巷、壕沟与低矮土坡组成，外围为开阔田野与树线。小地图标出主街、广场、据点、河沟与边缘道路；步兵/载具可利用建筑拐角、围墙与弹坑，重炮可穿透木门/砖墙、在广场形成瓦砾与烟尘，城镇边缘设置出生点与补给线。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>灰湾街区</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">灰湾街区约 200×250 m、面积约 50,000 m²，3 个据点，4 种天气，支持 3v3 与 4v4；以滨海港口、集装箱堆场、仓库、码头、狭窄街道、工业厂房、油罐和起重机组成，临水区域有驳岸、栈桥与浅水/障碍。街道与堆场形成多条近距离交火线，集装箱/厂房可阻挡视线与弹道，部分油罐/车辆可殉爆；小地图标出码头、仓库、广场与狭窄巷口，出生点位于街区两端，适合巷战、伏击与侧翼绕行。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>军用机场</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">军用机场约 420×380 m、面积约 159,600 m²，5 个据点，4 种天气与 4 个时段，占地最大；包含主/副跑道、滑行道、停机坪、机库、塔台、油库、弹药库、机堡、雷达到反射/掩体与外围草地，跑道表面平整但侧风/横风显著。5 个据点分摊在塔台/机库/油库/跑道两端，可形成远距离狙击、快速穿插与机场争夺；油库和弹药库可被引爆，机库/机堡提供遮蔽，跑道/滑行道边缘与排水沟影响车辆越界和悬挂，气象影响能见度与空中/远射。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>试验场</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">试验场约 272×340 m、面积约 92,480 m²，2 个目标点，4 种天气与 4 个时段，用于载具测试与自由练习；区域含起降/射击区、装甲测试台、靶标群、驾驶科目场、土坡、草地、泥地、低矮障碍和观测建筑。可在同一地图切换科目场、天气与车型并快速重置，默认出生点/靶位布置支持校炮、装甲穿透和驾驶通过性试验；小地图标出靶场边界、靶区、驾驶科目和出生点。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>破碎前线</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">破碎前线约 380×360 m、面积约 136,800 m²，4 个据点，4 种天气与 4 个时段，支持 3v3 与 4v4；以弹坑密布的无人地带、战壕、残破村庄、被毁工厂、断墙、弹坑群、散落树桩与泥泞道路组成。大量瓦砾/弹坑改变地面高度和可通行性，战壕/断墙提供遮蔽但会阻挡车体与履带，木结构可破坏；4 个据点由战壕串联形成多路争夺，远距离炮击与近距巷战交替，雨/雾会显著降低能见度并增加泥地陷车风险。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>冬季林地</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">冬季林地约 230×220 m、面积约 50,600 m²，2 个目标点，4 种天气与 2 个时段，支持 3v3 与 4v4；以雪丘、针叶/落叶混交林、林间道路、开辟地、冻湖/水塘、木屋/猎棚、倒木与雪堆组成。积雪覆盖压暗地表，车辆可留下履带/轮辙并降低附着力，树木可被碰撞/炮击折断或连根拔起，林间视线短且雪地/雾天视野受限；两个据点分居林缘/开阔地，适合伏击、侧翼包抄与近战，深雪区会明显降低车速并增加悬挂负担。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>展会建筑</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">展会建筑为金湾工业博览中心，含中央大厅、舞台、6 组展馆、通道、餐饮区、入口、照明、休息座位和 42 个展位编号；展馆间设展位/展牌/车辆展示台与参观动线，支持 6 个展位模块的定制布局（地面、主题、颜色、标志、灯光、栏杆、背景板、屏幕）。地图提供 5 个分区和 5 个固定展位/生成点，支持最多 10 人进场、参观路线、展位讲解、登车/内构/装甲/蓝图/基础参数展示权限、外观/车展蓝图交换与合影；舞台/屏幕/灯光可用于导播和演出，场景限制大幅改装与意外碰撞，确保观众动线不被车辆/展位堵塞。</p>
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
<p class="mech-subcategory-note">科技树分车体与材料、防护技术、武器技术、弹药技术、动力与传动、行走机构、电子与观瞄 7 条主干，跨早期工业、二战工业、冷战早期、冷战中后期、现代工业、先进工业 6 个时代，共约 145 个节点；每节点有前置节点、时代、分支/子类、资金与研发点成本、解锁的部件/材料/外形/功能，部分节点（如复合防护、反应装甲、主动防御、模块化结构、制导武器）需同时满足技术与设施条件。初始开放约 9 个基础节点，玩家可投入资金与研发点逐项解锁，或通过自主科研项目、装备研发和制造线积累研究进度；节点解锁后开放对应母胚、材料、APS、制导弹药、模块化装甲和招标资格，节点进度会作为合同和竞赛的技术门槛。</p>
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
<p class="mech-subcategory-note">车外行动按位置与状态切换：在车内、选择座位/出口、翻越、着地行走、失能倒地；离车后实体有站立/蹲/匍匐/倒地/翻越/攀爬/上下车等动作和上下车负重转移（基准约 82 kg）。步行速度由姿态、负重、伤势和地形决定，能上下斜坡/台阶/梯子、涉水、翻越低矮障碍、俯身通过舱口，进入舱门需检查出口宽度、扶手、踏点、装甲隔断与碰撞，车辆移动中离车会被拒绝；暴露角色可被枪弹、破片、爆压、火焰与车辆碰撞伤害，命中按头、颈、胸、腹、左右上臂/前臂/手、左右大腿/小腿/脚等 12 个肢体段判断（半径约 0.05~0.16 m），近距命中阈值约 0.12 m，口径/速度决定创伤严重度；失血、疼痛、休克与治疗会改变行动能力，倒地后可由他人拖拽/背上车。</p>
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
<p class="mech-subcategory-note">展厅与工坊提供演出/录制模式：可按时间轴播放车辆总装、拆解、换装/改型对比、车组登车和灯光/走位编排，支持影片模式、实时模式与混合模式、多机位、约 60 秒标准时长和 0.5×/1×/1.5×/2× 速度，镜头可手动漫游、编辑关键帧、切换机位、推拉摇移、景深与不同画面风格；导出 MP4 影片或 PNG 静帧，可选车间实景、透明 PNG、深色纯净、浅色工程图等背景，支持自动隐藏界面、字幕、署名、配乐/音效开关。改型对比把左右两辆车按系统/位置匹配，差异评分为中心距离 + 0.31×尺寸差 + 类型差 0.76 + 父子差 0.23，可用滑动擦除过渡与高亮显示新增/移除/改动部件。</p>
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
<p class="mech-subcategory-note">车辆与航空器声音由发动机、传动、行走和气流循环分层混合：发动机按转速、负载/油门、挡位、温度、进气增压、启动/熄火、故障（缺缸、回火、断油、过热）、是否冷启动和室内外位置调制音高、音量与滤波；电动/混动有电机啸叫与逆变器音，履带/轮式分别使用4类履带带片/销齿/橡胶/重型循环，按左右履带速度、负载、轮位、地面材质和悬挂冲击驱动，换挡音高约 0.94+0.028×挡位，悬挂冲击冷却由约 0.75 秒缩至 0.23 秒、强冲击才播放闯障声，弱冲击为吱响。外部循环最远约 68 m，座舱内使用独立内耳混音并叠加结构共振、座椅/舱壁隔音、头盔低通和呼吸，车辆受损后增加金属摩擦、漏气与异响，语音/爆炸等瞬态事件会让循环侧链压低。</p>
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
<p class="mech-subcategory-note">战斗 HUD 以约 1260×700 为参考、可缩放 0.75~1.5 倍并避开刘海/安全区；触控与仪表布局共约 22 个可重排控件（雨刷、行驶摇杆、开火、瞄准镜、自由视角、制动、发动机、弹药、切炮、齐射、机枪、维修、灭火、舱门、烟幕、烟幕组、测距、直射/曲射、导弹架展开、悬挂姿态、自主车组、命中回放窗），提供标准触控与模拟仪表两套位置/尺寸和旧版几何。HUD 三档（精简/标准/工程监测）控制显示密度；组件涵盖车辆与炮塔方位、车速/转速/挡位、油电/温度、弹药类型与余量、装填进度、测距/倍率、瞄准分划、目标/友军标记、小地图与出生/占领区、车组与模块健康、受损/起火/失衡警告、得分/时间/观战信息；命中回放窗可按比例缩放并支持触控按钮/长按/滚动与键位提示。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>桌面 HUD</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">桌面 HUD 采用深墨绿底与暖金强调色（底 #151c1e、轨道 #1b2426、面板 #222d2e、边框 #40504d、正文 #f0f0e8、次要 #b6c0b9、强调 #dbb273、半透明 HUD #192222e8），行高 31、仪表留白 74；支持鼠标/键盘快捷键（视角复位、驾驶员/车长观察、循环观察方向、观察动作、炮手镜/自由视角切换、弹着提示、测距与清除、直射/曲射、舱门、发动机、车灯、部件视图、主动防御开关/待机、双联射击方式、自动武器重新供弹、命中间距）。界面分驾驶/车长/炮手/装填/无线电面板、分格燃油与弹药槽、装填细线、车况清单（13/15/26/27 等检查项）、目标/测距/火控读数、罗盘/角度、交战记录与提示；全局快捷菜单可切天气/时间/画质/观察与乘员自主，信息可折叠或按 HUD 档位隐藏。</p>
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
<p class="mech-subcategory-note">设置分图形、音频、操作、界面、游戏 5 页：音频默认音乐 1.0、车辆 0.9、武器 0.93、环境 0.72、界面 0.78，乘员语音上限 1.3；帧率限 0/30/45/60/90/120，桌面另有 144 与不限；灵敏度 0.45~1.8；桌面分辨率含 1280×720、1600×900 等及三檔窗口模式、垂直同步、鼠标 Y 方向、水平/垂直 FOV 50/59/65/72/80；界面可选 UI 缩放小/标准/大、字体缩放、命中镜三档（全部/仅主炮导弹/关闭）、HUD 三档、字幕/乘员语音/字幕背景与语言；装填后进弹模式可选预约下一发或切弹即刻退弹；图形有质量档与自动降档策略（至少采样 120 帧、卡顿 ≥50 ms 触发、允许卡顿率 2%、关键阶段为地图/六车行驶/BVM 转塔/集中交火）。偏好保存到用户设置文件，支持恢复默认、重启确认和平台相关默认值。</p>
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
<p class="mech-subcategory-note">当前主力平台为 Windows 与 Android，桌面/移动共用逻辑但 UI 与渲染策略分层：Android 启动全屏/沉浸、处理安全区与返回键、自动识别 ABI（arm64-v8a/armeabi-v7a/x86_64/x86）与 Vulkan 特性、在自动推荐/Mobile Vulkan/Compatibility 间选择并支持诊断回退；低内存设备采用更小的蓝图缓存（低于 6 GiB 约 4/16 项，否则 8/32 项），桌面 ≥8 GiB 用 16/72 项、否则 8/32 项。Windows 维护渲染器配置与恢复锁，支持 Forward+、Mobile 或 Compatibility 三种后端并在启动/崩溃后记录或回退，检测上次异常退出弹安全模式/恢复选择；窗口模式支持窗口、全屏、无边框全屏与分辨率/VSYNC/DPI 适配。无头模式跳过转场动画与 UI（并按约定关闭声音），移动端处理休眠/恢复、音频焦点、触控与横屏切换；启动阶段、渲染后端、内存/线程与设备能力写入诊断。</p>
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
<p class="mech-subcategory-note">联机房间有局域网广播与公开目录两条发现路径：局域网每秒约 1.8 秒发一次广播/查询（标记 armored-engineer-lan），约 5.5 秒无响应即从列表移除，单包不超过约 1200 字节，可发现等待、加载、战斗、结算、开放参观 5 种状态；公开目录约每 12 秒轮询一次、约 20 秒租约、请求超时 5 秒、响应上限约 384 KiB，公开/私人房间可控制是否列出，目录项含名称、主机、地图/模式/人数、状态、密码标记、延迟、版本/模组兼容、观战与 AI 补齐信息。房间容量约 10 人，战斗容量兼容旧协议为 4 或 6、否则 6，观战与 AI 补齐受总席位/战斗上限约束；中继与目录地址由发布配置提供，LAN 与中继连接会定期刷新并过滤过期、版本不符或被防火墙阻断的条目，玩家可手动输入地址/端口或从历史房间重连。</p>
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
<p class="mech-subcategory-note">联机协议版本约 6（展会房间类型 3），默认游戏端口 27180、发现端口 27179，单房最多 10 个连接；观察者席位记为 -1，随机环境/地图选项记为 -1，房间分享前缀为 ae-room:。房间最多 3 次出击、吨位预设 50/100 吨、最大 1000 吨，分房模式有无限制、标准 ±1.0、自定义区间三种，开始条件有未满员可开始、所有可用席位满员、AI 补齐后开始三种，模式含 3v3、4 人自由混战、4v4，房间状态 5 种。蓝图压缩包上限约 1 MiB、打包数据上限 256 KiB，简报包约 4 KiB、控制包约 48 KiB；开火/机枪/齐射等战斗事件带编号。兼容校验同时比对游戏版本、设计/协议版本、启用的模组及内容签名：部件、地图、规则三类各自生成 SHA-256 摘要，任何不匹配会阻止加入或要求同步；车辆还需通过吨位上限、分房区间与模组完整性检查。</p>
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
<p class="mech-subcategory-note">大厅支持创建房间、刷新目录、加入/输入地址/密码房、观战席与重连，房主可设模式（3v3/4 人混战/4v4）、3 次出击编成、地图/天气/时段（随机 -1）、吨位上限、初始积分、时间、分房、AI 等级/风格/数量、开始条件与观战人数；每个席位完成 3 辆载具/车组/涂装选择与合规校验（重量不超过上限、分房在区间、模组与内容签名匹配、设计可编译），准备/取消准备、切换出击次序、更换观战/队伍。房主可踢人、移交主机、修改设置（未开局前）、补 AI、强制开始/返回大厅/重开，游戏阶段含等待、加载、选车/部署、倒计时、战斗、结算、开放参观；同步房间聊天，展会分全体/附近/展位/讲解 4 频道，战斗中分全体/队伍（队伍仅己方可见），单条最多 180 字，支持 System 提示、静音、隐藏聊天与举报。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>同步与观战</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">联机战斗以主机权威模拟 AI、环境、弹道、森林/倒木与弹坑，客户端上传输入并按约 45 ms 输入周期、65 ms 姿态周期、75 ms 野战姿态、150 ms 状态周期同步，输入有效约 400 ms（超时视为松开/中性），首次选车/部署约 20 秒倒计时，阶段依次为房间、加载、选车/部署、倒计时、战斗、结算与开放参观；主机按批次同步最多约 12 个弹坑/批、倒木与 AI 状态，客户端复制车辆约 21 项物理字段并做插值/预测修正，明显偏差时回弹到权威位置。掉线保留席位约 25 秒并允许持票据接管，主机离房/超时进入恢复或回退大厅；观战支持自由、跟随、俯视与多目标切换，速度 8/18/36 m/s（慢/标准/快，可加速），显示蓝红剩余载具、比分与计时，被毁目标约保留 4 秒残骸视角，观察 HUD 可切目标/上一人、隐藏界面并记录战斗数据。</p>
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
<p class="mech-subcategory-note">模组运行时支持 device、launcher、component、event、service 5 类扩展对象，内置 switch、rotate、sensor、display、audio、particles、output 7 种设备；每辆车最多约 32 个活动设备/事件注册，每物理帧每车约处理 8 个设备，设备收件箱上限约 8 条，每个动作最多约 8 个输出/服务调用，事件队列上限约 32，射线查询每帧约 8 次。脚本沙箱按权限提供受控输入/输出，动作参数限制字典约 24 项、序列化约 4096 字节、文本约 128~160 字，设备延迟/间隔约 0.05~10 秒、组件最多约 12 个；错误会隔离并写回设备状态/HUD，不直接中断主机。数据目录含模板/语音/音频/音乐/乘员外观/头部/主题/涂装/贴花/特效等类型，部件与烟雾字段可扩展，设备/组件 schema 由包声明并校验文本长度、数值范围、默认值与字段数；音频最大约 60 m，事件按订阅者分发，服务/设备输出按所属包权限校验。</p>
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
<p class="mech-subcategory-note">优化系统以约 60 FPS 的 16,667 微秒帧预算为基准，把常规工作分为约 400/75/95/145/145/65 微秒六类（日常 AI、乘员准备、乘员美术、环境、远距特效、HUD）；记录物理步与渲染帧耗时，计算 0~1 压力（由物理平均耗时与渲染间隔反推）。每物理步可用额度为：把“帧预算-物理平均耗时-(移动端 4700/桌面 3900 微秒)”限幅到 500~4200 微秒，再乘以随压力从 1 线性降到 0.4 的系数，单步上限约 12,000 微秒；每帧视觉额度从移动端 2200/桌面 3300 随压力降到约 650，单帧上限约 5000 微秒。任务按费用扣减额度，额度不足则延后/跳过，过期任务可强制准入；单帧物理步最多 3 步，压力大于 0.45 时标记受保护帧，AI 常规间隔按 1+取整(压力×2.9)+距离修正（未轮转且小于 0.125 秒则跳过，年龄≥0.125 秒可过期执行），移动端和低配优先保物理与战斗结算。</p>
</div>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">细分机制</span><strong>运行诊断</strong><small>已汇总</small></summary>
<div class="mech-tree-body">
<p class="mech-subcategory-note">运行诊断缓存最近约 2400 帧统计，按 33/50/100/250/500 ms 分档记录卡顿尖峰、最慢帧、平均/累计耗时、帧间隔与峰值内存，保留约 96 条事件与启动阶段记录；7 个受保护区段为天气覆层与降水、天气高度射线、单车物理逻辑、弹道与命中结算、出击车辆装配、备车分帧装配、命中回放构建。逐帧剖析涵盖 7 段：车辆、悬挂、履带接地、行走视觉、武器变换、AI、弹道，窗口约 600 帧、事件上限约 4096；网络侧记录 RTT、丢包、抖动、收发字节、上下行、队列、控制包、线程耗时与收包/解包最大耗时，内存采样包含进程与引擎峰值；上次异常退出会留下截断轨迹供下次启动安全模式提示。诊断可在调试配置/命令行打开，配置与日志保存在用户目录，界面可按开关导出报告。</p>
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
<p class="mech-subcategory-note">官方样车目录由约 30 辆车（ID -10 至 -59）生成，包括重型突击坦克、安全坦克 A/B/C、进攻坦克、突击坦克、支援坦克歼击车、BV/BVM、突破坦克 AV/AVM、T-72B/BV/B4A、便携战斗车、驯犬员 A/B/BM、柴犬/E/EM、T-62H、Havoc E-199、M117-124MF、Tiger I、刺蛇 HJ12 等；生成工具要求启用的模组不超过约 3 个以隔离非官方内容，否则报错退出。工具读取各预设 JSON 生成摘要/缩略图，索引包含规则版本、条目名、摘要、车辆 ID、SHA-256 修订、外观信息与记录，写入预置索引文件；运行时优先读取轻量索引，若条目 ID 不符、编辑器修改导致摘要/哈希不符或索引缺失则按需重建该条并缓存。缩略图异步加载/缓存，样车选择优先仓库就绪车辆，否则回退到 T-72BV 或随机/首个可用样车，目录与模组车辆隔离。</p>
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
<p class="mech-subcategory-note">主入口负责全局初始化与场景切换：先读取设置/平台能力、配置渲染后端与窗口/全屏策略、检测上次异常退出或渲染失败并弹出安全模式（可临时用安全画质启动且保留原设置），再按提示进入主菜单、生涯终端、自由模式、工坊/兵工厂、军营、试验场、机库、舰船/航空、联机大厅、网络战斗与设置等场景。切换前记录诊断阶段、释放旧场景、挂起缩略图与背景缓存，显示分阶段加载屏并在完成时平滑转场，返回时恢复焦点与相机/侧栏状态；无头模式跳过转场与 UI（并按约定关闭声音）。蓝图缓存按平台/内存分档（Android 低于 6 GiB 约 4/16 项，否则 8/32 项；桌面 ≥8 GiB 约 16/72 项，否则 8/32 项）；全局管理免费/生涯 scope、草稿自动保存与恢复、未保存退出确认、外部分享文件与首次工坊引导、网络事件连接、版本/模组不兼容/断线提示和错误清理。启动阶段、主线程/渲染线程、物理与绘制初始化、内存压力写入性能轨迹；Android 全屏并拦返回键不退出，桌面窗口恢复/三后端回退与异常保存均有兜底。</p>
</div>
</details>
</div>
</details>
</div>
</details>
