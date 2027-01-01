# 机制界面

本页是《装甲工程师》（ArmorCreation，简称 AC）机制与反编译脚本条目的树状总览，对应游戏 `0.81.1`。全部条目按**系统 → 分类 → 子分类 → 条目**聚合：专题机制文档保留在对应系统下，游戏当前反编译出的每个 `*.gd` 脚本都单列为条目并链接到独立页面（允许正文待写）。

- 当前共 **30 个系统**、**651 个反编译脚本条目**、**14 篇专题机制文档**。
- 脚本条目页只记录源路径、继承关系、规模等自动提取信息，正文等待后续补充；未发现强关联的脚本仍保留独立页面，不强行合并为同一篇。
- 字段、默认值与校验限制查[条目类型与字段速查](ReferenceFields.md)；模组制作流程见[文档目录](Directory.md)；AI Agent 入口见 [AI Agent 界面](AgentSupport.md)。

## 系统速查

- [1. 军械库与枪械工坊](#system-1)（21 条脚本）
- [2. 装甲与防护](#system-2)（18 条脚本 · 2 篇专题）
- [3. 车体结构、模型与附件](#system-3)（32 条脚本）
- [4. 武器、火控与供弹](#system-4)（51 条脚本 · 1 篇专题）
- [5. 动力、传动与电力](#system-5)（24 条脚本 · 2 篇专题）
- [6. 行走与悬挂](#system-6)（16 条脚本）
- [7. 散热与热管理](#system-7)（10 条脚本 · 1 篇专题）
- [8. 乘员与车内系统](#system-8)（23 条脚本 · 1 篇专题）
- [9. 载具模拟、损伤与平衡](#system-9)（11 条脚本）
- [10. 载具设计工作台](#system-10)（59 条脚本）
- [11. 工程分析与 Pro 建模](#system-11)（19 条脚本）
- [12. 蓝图分享与工坊仓储](#system-12)（9 条脚本）
- [13. 航空系统](#system-13)（32 条脚本）
- [14. 舰船与港口](#system-14)（21 条脚本）
- [15. 战斗与战术](#system-15)（27 条脚本）
- [16. 试验场与测试设备](#system-16)（22 条脚本）
- [17. 天气、气候与植被](#system-17)（16 条脚本）
- [18. 战斗特效与弹道表现](#system-18)（21 条脚本）
- [19. 世界地图与场景](#system-19)（19 条脚本 · 1 篇专题）
- [20. 生涯与企业经营](#system-20)（35 条脚本 · 3 篇专题）
- [21. 营区与人员生活](#system-21)（33 条脚本 · 1 篇专题）
- [22. 乘员装备与野战](#system-22)（21 条脚本）
- [23. 展会与展示空间](#system-23)（21 条脚本）
- [24. 音频与语音](#system-24)（16 条脚本 · 1 篇专题）
- [25. 界面与平台](#system-25)（37 条脚本）
- [26. 网络与联机](#system-26)（15 条脚本）
- [27. 模组与数据扩展](#system-27)（12 条脚本）
- [28. 性能优化](#system-28)（7 条脚本）
- [29. 资源与开发工具](#system-29)（2 条脚本 · 1 篇专题）
- [30. 游戏入口与主控](#system-30)（1 条脚本）

## 1. 军械库与枪械工坊 {: #system-1 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>军械库与枪械工坊</strong><small>21 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>枪械设计与装配</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>枪械工作台</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalGunComponentArt.md">arsenal/gun_component_art.gd</a><small>arsenal/gun_component_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalGunComponentCatalog.md">arsenal/gun_component_catalog.gd</a><small>arsenal/gun_component_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalGunPreview.md">arsenal/gun_preview.gd</a><small>arsenal/gun_preview.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalGunProduct.md">arsenal/gun_product.gd</a><small>arsenal/gun_product.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalGunStudio.md">arsenal/gun_studio.gd</a><small>arsenal/gun_studio.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalGunWorkshop.md">arsenal/gun_workshop.gd</a><small>arsenal/gun_workshop.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>供弹与枪管工具</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>供弹工作台</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalFeedBench.md">arsenal/feed_bench.gd</a><small>arsenal/feed_bench.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalFeedLibrary.md">arsenal/feed_library.gd</a><small>arsenal/feed_library.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalFeedStudio.md">arsenal/feed_studio.gd</a><small>arsenal/feed_studio.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>枪管与部件</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalBoreDemo.md">arsenal/bore_demo.gd</a><small>arsenal/bore_demo.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalBoreTools.md">arsenal/bore_tools.gd</a><small>arsenal/bore_tools.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalComponentArt.md">arsenal/component_art.gd</a><small>arsenal/component_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalComponentCatalog.md">arsenal/component_catalog.gd</a><small>arsenal/component_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalLibrary.md">arsenal/library.gd</a><small>arsenal/library.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>展示与试射</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>产品与规格</strong><small>7 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalPreview.md">arsenal/preview.gd</a><small>arsenal/preview.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalProduct.md">arsenal/product.gd</a><small>arsenal/product.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalScreen.md">arsenal/screen.gd</a><small>arsenal/screen.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalSpecSheet.md">arsenal/spec_sheet.gd</a><small>arsenal/spec_sheet.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalTrial.md">arsenal/trial.gd</a><small>arsenal/trial.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalVisual.md">arsenal/visual.gd</a><small>arsenal/visual.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ArsenalWorkshop.md">arsenal/workshop.gd</a><small>arsenal/workshop.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 2. 装甲与防护 {: #system-2 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>装甲与防护</strong><small>18 条脚本 · 2 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="ArmorCompositePlate.md">护甲、复合装甲与附加板</a><small>`armor`、`composite`、`plate` 的字段、数值口径、选型与示例。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ArmorBallistics.md">装甲与弹道结算逻辑</a><small>穿深预算、等效厚度、转正与跳弹、复合层路径、耐久磨损与反应装甲。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>装甲材料与结构</strong><small>11 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>装甲板与材料</strong><small>8 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleArmorMaterials.md">vehicle/armor_materials.gd</a><small>vehicle/armor_materials.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleArmorPlate.md">vehicle/armor_plate.gd</a><small>vehicle/armor_plate.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCompositeArmor.md">vehicle/composite_armor.gd</a><small>vehicle/composite_armor.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleExternalArmor.md">vehicle/external_armor.gd</a><small>vehicle/external_armor.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleLongSkirt.md">vehicle/long_skirt.gd</a><small>vehicle/long_skirt.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleModularArmor.md">vehicle/modular_armor.gd</a><small>vehicle/modular_armor.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleModularLibrary.md">vehicle/modular_library.gd</a><small>vehicle/modular_library.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleStructuralArmor.md">vehicle/structural_armor.gd</a><small>vehicle/structural_armor.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>碰撞与磨损</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleArmorCollision.md">vehicle/armor_collision.gd</a><small>vehicle/armor_collision.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleArmorWear.md">vehicle/armor_wear.gd</a><small>vehicle/armor_wear.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleProtectionClearance.md">vehicle/protection_clearance.gd</a><small>vehicle/protection_clearance.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>反应装甲</strong><small>5 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>反应装甲组件</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleReactiveArmor.md">vehicle/reactive_armor.gd</a><small>vehicle/reactive_armor.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleReactiveArt.md">vehicle/reactive_art.gd</a><small>vehicle/reactive_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleReactiveChevron.md">vehicle/reactive_chevron.gd</a><small>vehicle/reactive_chevron.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleReactiveDamage.md">vehicle/reactive_damage.gd</a><small>vehicle/reactive_damage.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleReactiveMounts.md">vehicle/reactive_mounts.gd</a><small>vehicle/reactive_mounts.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>主动防护系统</strong><small>2 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>APS 目录与系统</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleApsCatalog.md">vehicle/aps_catalog.gd</a><small>vehicle/aps_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleApsSystem.md">vehicle/aps_system.gd</a><small>vehicle/aps_system.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 3. 车体结构、模型与附件 {: #system-3 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>车体结构、模型与附件</strong><small>32 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>结构与装配</strong><small>9 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>附加结构</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAdditionalStructure.md">vehicle/additional_structure.gd</a><small>vehicle/additional_structure.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFreeStructure.md">vehicle/free_structure.gd</a><small>vehicle/free_structure.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleStructureOperations.md">vehicle/structure_operations.gd</a><small>vehicle/structure_operations.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>附件树与吸附</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAttachmentMigration.md">vehicle/attachment_migration.gd</a><small>vehicle/attachment_migration.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAttachmentSnap.md">vehicle/attachment_snap.gd</a><small>vehicle/attachment_snap.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAttachmentTree.md">vehicle/attachment_tree.gd</a><small>vehicle/attachment_tree.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleMounts.md">vehicle/mounts.gd</a><small>vehicle/mounts.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>总体设计</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleDesign.md">vehicle/design.gd</a><small>vehicle/design.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleHullProfile.md">vehicle/hull_profile.gd</a><small>vehicle/hull_profile.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>外部附件与装饰</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>附件与装饰</strong><small>8 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAccessoryArt.md">vehicle/accessory_art.gd</a><small>vehicle/accessory_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAccessoryParts.md">vehicle/accessory_parts.gd</a><small>vehicle/accessory_parts.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleDecorationArt.md">vehicle/decoration_art.gd</a><small>vehicle/decoration_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleDecorationCatalog.md">vehicle/decoration_catalog.gd</a><small>vehicle/decoration_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleHatchArt.md">vehicle/hatch_art.gd</a><small>vehicle/hatch_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleHatchClearance.md">vehicle/hatch_clearance.gd</a><small>vehicle/hatch_clearance.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleHatchLayout.md">vehicle/hatch_layout.gd</a><small>vehicle/hatch_layout.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleMirrorAudit.md">vehicle/mirror_audit.gd</a><small>vehicle/mirror_audit.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>外观与内部</strong><small>4 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>涂装</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleLiveryArt.md">vehicle/livery_art.gd</a><small>vehicle/livery_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleLiveryCatalog.md">vehicle/livery_catalog.gd</a><small>vehicle/livery_catalog.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>车内布置</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleInteriorArt.md">vehicle/interior_art.gd</a><small>vehicle/interior_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleInteriorLayout.md">vehicle/interior_layout.gd</a><small>vehicle/interior_layout.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模型与资源</strong><small>11 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>模型与几何</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCompiler.md">vehicle/compiler.gd</a><small>vehicle/compiler.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleGeometry.md">vehicle/geometry.gd</a><small>vehicle/geometry.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleMeshGeometry.md">vehicle/mesh_geometry.gd</a><small>vehicle/mesh_geometry.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleModel.md">vehicle/model.gd</a><small>vehicle/model.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleProTopology.md">vehicle/pro_topology.gd</a><small>vehicle/pro_topology.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleProValidation.md">vehicle/pro_validation.gd</a><small>vehicle/pro_validation.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>资源与批次</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBattleLod.md">vehicle/battle_lod.gd</a><small>vehicle/battle_lod.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBlueprintCache.md">vehicle/blueprint_cache.gd</a><small>vehicle/blueprint_cache.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleResourceStore.md">vehicle/resource_store.gd</a><small>vehicle/resource_store.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSampleCatalog.md">vehicle/sample_catalog.gd</a><small>vehicle/sample_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleVisualBatches.md">vehicle/visual_batches.gd</a><small>vehicle/visual_batches.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 4. 武器、火控与供弹 {: #system-4 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>武器、火控与供弹</strong><small>51 条脚本 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="WeaponFireControl.md">武器、装填与火控逻辑</a><small>炮族与口径倍径上限、弹种表与弹药缩放、装填与自动装填、火控与射击判定。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>主炮与炮塔</strong><small>18 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>炮塔与炮盾</strong><small>12 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAutoloaderModel.md">vehicle/autoloader_model.gd</a><small>vehicle/autoloader_model.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCastTurret.md">vehicle/cast_turret.gd</a><small>vehicle/cast_turret.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleGunAssets.md">vehicle/gun_assets.gd</a><small>vehicle/gun_assets.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleGunClearance.md">vehicle/gun_clearance.gd</a><small>vehicle/gun_clearance.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleGunModel.md">vehicle/gun_model.gd</a><small>vehicle/gun_model.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleMantlet.md">vehicle/mantlet.gd</a><small>vehicle/mantlet.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleOscillatingArt.md">vehicle/oscillating_art.gd</a><small>vehicle/oscillating_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleOscillatingClearance.md">vehicle/oscillating_clearance.gd</a><small>vehicle/oscillating_clearance.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleOscillatingTurret.md">vehicle/oscillating_turret.gd</a><small>vehicle/oscillating_turret.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTurretFittingArt.md">vehicle/turret_fitting_art.gd</a><small>vehicle/turret_fitting_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTurretFittings.md">vehicle/turret_fittings.gd</a><small>vehicle/turret_fittings.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleWeaponLayout.md">vehicle/weapon_layout.gd</a><small>vehicle/weapon_layout.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>炮膛与炮管</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBoreArt.md">vehicle/bore/art.gd</a><small>vehicle/bore/art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBoreClearance.md">vehicle/bore/clearance.gd</a><small>vehicle/bore/clearance.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBoreContact.md">vehicle/bore/contact.gd</a><small>vehicle/bore/contact.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBoreCycle.md">vehicle/bore/cycle.gd</a><small>vehicle/bore/cycle.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBoreTube.md">vehicle/bore/tube.gd</a><small>vehicle/bore/tube.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBoreTurned.md">vehicle/bore/turned.gd</a><small>vehicle/bore/turned.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>自动炮与机枪</strong><small>9 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>自动炮</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAutocannon.md">vehicle/autocannon.gd</a><small>vehicle/autocannon.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAutocannonBelt.md">vehicle/autocannon_belt.gd</a><small>vehicle/autocannon_belt.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAutocannonExterior.md">vehicle/autocannon_exterior.gd</a><small>vehicle/autocannon_exterior.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAutocannonHardware.md">vehicle/autocannon_hardware.gd</a><small>vehicle/autocannon_hardware.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAutocannonModel.md">vehicle/autocannon_model.gd</a><small>vehicle/autocannon_model.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAutocannonSupply.md">vehicle/autocannon_supply.gd</a><small>vehicle/autocannon_supply.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>机枪</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleHeavyMgArt.md">vehicle/heavy_mg_art.gd</a><small>vehicle/heavy_mg_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleMachineGun.md">vehicle/machine_gun.gd</a><small>vehicle/machine_gun.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleMachineGunModel.md">vehicle/machine_gun_model.gd</a><small>vehicle/machine_gun_model.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>供弹系统</strong><small>10 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>供弹机构</strong><small>10 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedArt.md">vehicle/feed/art.gd</a><small>vehicle/feed/art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedCarriage.md">vehicle/feed/carriage.gd</a><small>vehicle/feed/carriage.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedCycle.md">vehicle/feed/cycle.gd</a><small>vehicle/feed/cycle.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedDamage.md">vehicle/feed/damage.gd</a><small>vehicle/feed/damage.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedLayout.md">vehicle/feed/layout.gd</a><small>vehicle/feed/layout.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedLedger.md">vehicle/feed/ledger.gd</a><small>vehicle/feed/ledger.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedMotion.md">vehicle/feed/motion.gd</a><small>vehicle/feed/motion.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedPath.md">vehicle/feed/path.gd</a><small>vehicle/feed/path.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedRoof.md">vehicle/feed/roof.gd</a><small>vehicle/feed/roof.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFeedStock.md">vehicle/feed/stock.gd</a><small>vehicle/feed/stock.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>弹药与发射</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>弹药与战斗部</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleAmmunition.md">vehicle/ammunition.gd</a><small>vehicle/ammunition.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCasingManager.md">vehicle/casing_manager.gd</a><small>vehicle/casing_manager.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleShotFeedback.md">vehicle/shot_feedback.gd</a><small>vehicle/shot_feedback.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleWarhead.md">vehicle/warhead.gd</a><small>vehicle/warhead.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>抛壳系统</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleEjectionCatalog.md">vehicle/ejection_catalog.gd</a><small>vehicle/ejection_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleEjectionSystem.md">vehicle/ejection_system.gd</a><small>vehicle/ejection_system.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>火控与观瞄</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>火控与瞄具</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleArmament.md">vehicle/armament.gd</a><small>vehicle/armament.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleFireControl.md">vehicle/fire_control.gd</a><small>vehicle/fire_control.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSightDevices.md">vehicle/sight_devices.gd</a><small>vehicle/sight_devices.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>制导武器</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleGuidedCatalog.md">vehicle/guided_catalog.gd</a><small>vehicle/guided_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleGuidedReference.md">vehicle/guided_reference.gd</a><small>vehicle/guided_reference.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleGuidedVisual.md">vehicle/guided_visual.gd</a><small>vehicle/guided_visual.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>烟幕释放</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSmokeControl.md">vehicle/smoke_control.gd</a><small>vehicle/smoke_control.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSmokeLauncher.md">vehicle/smoke_launcher.gd</a><small>vehicle/smoke_launcher.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 5. 动力、传动与电力 {: #system-5 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>动力、传动与电力</strong><small>24 条脚本 · 2 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="MobilityPowertrain.md">动力、传动与机动逻辑</a><small>动力配置与多机权重、变速箱与主减速比、牵引转向、悬挂与履带接地。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ElectricalPowerSystem.md">电力、蓄电池与辅助动力</a><small>车载直流电网、蓄电池与转换器、发电/APU、负载优先级与降级。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>动力总成</strong><small>3 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>发动机与排气</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleExhaust.md">vehicle/exhaust.gd</a><small>vehicle/exhaust.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehiclePowertrain.md">vehicle/powertrain.gd</a><small>vehicle/powertrain.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehiclePowertrainArt.md">vehicle/powertrain_art.gd</a><small>vehicle/powertrain_art.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>传动系统</strong><small>10 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>传动总装与方案</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionAssembly.md">vehicle/transmission/assembly.gd</a><small>vehicle/transmission/assembly.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionGraph.md">vehicle/transmission/graph.gd</a><small>vehicle/transmission/graph.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionPlan.md">vehicle/transmission/plan.gd</a><small>vehicle/transmission/plan.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionRuntime.md">vehicle/transmission/runtime.gd</a><small>vehicle/transmission/runtime.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>传动部件与适配</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionCasting.md">vehicle/transmission/casting.gd</a><small>vehicle/transmission/casting.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionClearance.md">vehicle/transmission/clearance.gd</a><small>vehicle/transmission/clearance.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionFit.md">vehicle/transmission/fit.gd</a><small>vehicle/transmission/fit.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionKits.md">vehicle/transmission/kits.gd</a><small>vehicle/transmission/kits.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionParts.md">vehicle/transmission/parts.gd</a><small>vehicle/transmission/parts.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTransmissionStock.md">vehicle/transmission/stock.gd</a><small>vehicle/transmission/stock.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车载电网</strong><small>9 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>电网与系统</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleElectrical.md">vehicle/electrical.gd</a><small>vehicle/electrical.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleElectricalArt.md">vehicle/electrical_art.gd</a><small>vehicle/electrical_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleElectricalCatalog.md">vehicle/electrical_catalog.gd</a><small>vehicle/electrical_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehiclePowerGrid.md">vehicle/power/grid.gd</a><small>vehicle/power/grid.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehiclePowerSystem.md">vehicle/power/system.gd</a><small>vehicle/power/system.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>电源与部件</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehiclePowerApu.md">vehicle/power/apu.gd</a><small>vehicle/power/apu.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehiclePowerArt.md">vehicle/power/art.gd</a><small>vehicle/power/art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehiclePowerFit.md">vehicle/power/fit.gd</a><small>vehicle/power/fit.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehiclePowerParts.md">vehicle/power/parts.gd</a><small>vehicle/power/parts.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>照明与信号</strong><small>2 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>灯光与照明</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleLightingCatalog.md">vehicle/lighting_catalog.gd</a><small>vehicle/lighting_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleLightingSystem.md">vehicle/lighting_system.gd</a><small>vehicle/lighting_system.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 6. 行走与悬挂 {: #system-6 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>行走与悬挂</strong><small>16 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车架与悬挂</strong><small>5 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>车架套件与挂点</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleChassisKits.md">vehicle/chassis/kits.gd</a><small>vehicle/chassis/kits.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleChassisMounts.md">vehicle/chassis/mounts.gd</a><small>vehicle/chassis/mounts.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSmartChassis.md">vehicle/smart_chassis.gd</a><small>vehicle/smart_chassis.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>悬挂组件</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSuspensionArt.md">vehicle/suspension_art.gd</a><small>vehicle/suspension_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSuspensionCatalog.md">vehicle/suspension_catalog.gd</a><small>vehicle/suspension_catalog.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>履带与车轮</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>履带系统</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTrackGroups.md">vehicle/track_groups.gd</a><small>vehicle/track_groups.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTrackProfiles.md">vehicle/track_profiles.gd</a><small>vehicle/track_profiles.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTrackWheelArt.md">vehicle/track_wheel_art.gd</a><small>vehicle/track_wheel_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTrackWheelCatalog.md">vehicle/track_wheel_catalog.gd</a><small>vehicle/track_wheel_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleTrackWheelSetup.md">vehicle/track_wheel_setup.gd</a><small>vehicle/track_wheel_setup.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>车轮与布局</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleWheelClearance.md">vehicle/wheel_clearance.gd</a><small>vehicle/wheel_clearance.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleWheelLayout.md">vehicle/wheel_layout.gd</a><small>vehicle/wheel_layout.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>行驶与接地</strong><small>4 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>行驶运动</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleGroundContact.md">vehicle/ground_contact.gd</a><small>vehicle/ground_contact.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleRoadGear.md">vehicle/road_gear.gd</a><small>vehicle/road_gear.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleRoadMotion.md">vehicle/road_motion.gd</a><small>vehicle/road_motion.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleRunningSide.md">vehicle/running_side.gd</a><small>vehicle/running_side.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 7. 散热与热管理 {: #system-7 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>散热与热管理</strong><small>10 条脚本 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CoolingThermalManagement.md">散热、液冷回路与热管理</a><small>发动机产热与冷却、换热芯体/风扇/水泵/管路/百叶、液冷回路与热平衡。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热网络与求解</strong><small>3 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>热网络与方案</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalNetwork.md">vehicle/thermal/network.gd</a><small>vehicle/thermal/network.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalPlan.md">vehicle/thermal/plan.gd</a><small>vehicle/thermal/plan.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalSolver.md">vehicle/thermal/solver.gd</a><small>vehicle/thermal/solver.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热系统硬件</strong><small>3 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>散热硬件</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalHardware.md">vehicle/thermal/hardware.gd</a><small>vehicle/thermal/hardware.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalLouvers.md">vehicle/thermal/louvers.gd</a><small>vehicle/thermal/louvers.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalParts.md">vehicle/thermal/parts.gd</a><small>vehicle/thermal/parts.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>热系统控制</strong><small>4 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>通风与维护</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalAutoVent.md">vehicle/thermal/auto_vent.gd</a><small>vehicle/thermal/auto_vent.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalEffects.md">vehicle/thermal/effects.gd</a><small>vehicle/thermal/effects.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalService.md">vehicle/thermal/service.gd</a><small>vehicle/thermal/service.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleThermalVentSampling.md">vehicle/thermal/vent_sampling.gd</a><small>vehicle/thermal/vent_sampling.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 8. 乘员与车内系统 {: #system-8 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>乘员与车内系统</strong><small>23 条脚本 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CrewStationsCasualtyCare.md">乘员、车组与战伤救护</a><small>乘员岗位、姿态工效、站位与效率、伤情失血、急救包、自救互救与换岗。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车组管理</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>乘员系统</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCrewAutonomy.md">vehicle/crew_autonomy.gd</a><small>vehicle/crew_autonomy.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCrewChange.md">vehicle/crew_change.gd</a><small>vehicle/crew_change.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCrewLife.md">vehicle/crew_life.gd</a><small>vehicle/crew_life.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCrewSystem.md">vehicle/crew_system.gd</a><small>vehicle/crew_system.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>乘员空间与体格</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCrewAnatomy.md">vehicle/crew_anatomy.gd</a><small>vehicle/crew_anatomy.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCrewRig.md">vehicle/crew_rig.gd</a><small>vehicle/crew_rig.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCrewSpace.md">vehicle/crew_space.gd</a><small>vehicle/crew_space.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>驾驶舱</strong><small>13 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>座舱与车窗</strong><small>8 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinAperture.md">vehicle/cabin/aperture.gd</a><small>vehicle/cabin/aperture.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinCockpit.md">vehicle/cabin/cockpit.gd</a><small>vehicle/cabin/cockpit.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinDoor.md">vehicle/cabin/door.gd</a><small>vehicle/cabin/door.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinGlass.md">vehicle/cabin/glass.gd</a><small>vehicle/cabin/glass.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinReflection.md">vehicle/cabin/reflection.gd</a><small>vehicle/cabin/reflection.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinWindowArt.md">vehicle/cabin/window_art.gd</a><small>vehicle/cabin/window_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinWindows.md">vehicle/cabin/windows.gd</a><small>vehicle/cabin/windows.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinWiper.md">vehicle/cabin/wiper.gd</a><small>vehicle/cabin/wiper.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>驾驶舱设备与布局</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinDriverView.md">vehicle/cabin/driver_view.gd</a><small>vehicle/cabin/driver_view.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinEquipment.md">vehicle/cabin/equipment.gd</a><small>vehicle/cabin/equipment.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinFormat.md">vehicle/cabin/format.gd</a><small>vehicle/cabin/format.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinInstruments.md">vehicle/cabin/instruments.gd</a><small>vehicle/cabin/instruments.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleCabinLayout.md">vehicle/cabin/layout.gd</a><small>vehicle/cabin/layout.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>车内安全与救护</strong><small>3 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>车内布置与急救</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBattleInterior.md">vehicle/battle_interior.gd</a><small>vehicle/battle_interior.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleExtinguisher.md">vehicle/extinguisher.gd</a><small>vehicle/extinguisher.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleMedkit.md">vehicle/medkit.gd</a><small>vehicle/medkit.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 9. 载具模拟、损伤与平衡 {: #system-9 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>载具模拟、损伤与平衡</strong><small>11 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>综合模拟</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>仿真与观察</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleInspectionShell.md">vehicle/inspection_shell.gd</a><small>vehicle/inspection_shell.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleObservation.md">vehicle/observation.gd</a><small>vehicle/observation.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSimulation.md">vehicle/simulation.gd</a><small>vehicle/simulation.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSpawnSupport.md">vehicle/spawn_support.gd</a><small>vehicle/spawn_support.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>性能与平衡</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBattleRating.md">vehicle/battle_rating.gd</a><small>vehicle/battle_rating.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBattleWork.md">vehicle/battle_work.gd</a><small>vehicle/battle_work.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBvmPerformance.md">vehicle/bvm_performance.gd</a><small>vehicle/bvm_performance.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleEngineeringBalance.md">vehicle/engineering_balance.gd</a><small>vehicle/engineering_balance.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>损伤系统</strong><small>3 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>损伤与爆炸</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleBlast.md">vehicle/blast.gd</a><small>vehicle/blast.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleDamage.md">vehicle/damage.gd</a><small>vehicle/damage.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="VehicleSurfaceHistory.md">vehicle/surface_history.gd</a><small>vehicle/surface_history.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 10. 载具设计工作台 {: #system-10 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>载具设计工作台</strong><small>59 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>编辑框架与部件库</strong><small>19 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>编辑器框架</strong><small>13 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageDesignLibrary.md">garage/design_library.gd</a><small>garage/design_library.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageDetailDrawer.md">garage/detail_drawer.gd</a><small>garage/detail_drawer.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageEditParts.md">garage/edit_parts.gd</a><small>garage/edit_parts.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageEditor.md">garage/editor.gd</a><small>garage/editor.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageFormScroll.md">garage/form_scroll.gd</a><small>garage/form_scroll.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageGeometrySelection.md">garage/geometry_selection.gd</a><small>garage/geometry_selection.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageHullPicker.md">garage/hull_picker.gd</a><small>garage/hull_picker.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GaragePartCatalog.md">garage/part_catalog.gd</a><small>garage/part_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GaragePartGizmo.md">garage/part_gizmo.gd</a><small>garage/part_gizmo.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GaragePartSnap.md">garage/part_snap.gd</a><small>garage/part_snap.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageRelated.md">garage/related.gd</a><small>garage/related.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageSamplePicker.md">garage/sample_picker.gd</a><small>garage/sample_picker.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageWindowTools.md">garage/window_tools.gd</a><small>garage/window_tools.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>部件面板</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageAttachmentPanel.md">garage/attachment_panel.gd</a><small>garage/attachment_panel.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageChassisActions.md">garage/chassis_actions.gd</a><small>garage/chassis_actions.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageChassisPanel.md">garage/chassis_panel.gd</a><small>garage/chassis_panel.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageLiftControls.md">garage/lift_controls.gd</a><small>garage/lift_controls.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageLiftMechanism.md">garage/lift_mechanism.gd</a><small>garage/lift_mechanism.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageWorkLamps.md">garage/work_lamps.gd</a><small>garage/work_lamps.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>载具结构与防护表单</strong><small>14 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>车体结构</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageAdditionalStructureForm.md">garage/additional_structure_form.gd</a><small>garage/additional_structure_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageApertureForm.md">garage/aperture_form.gd</a><small>garage/aperture_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageCockpitForm.md">garage/cockpit_form.gd</a><small>garage/cockpit_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GaragePlateOutlineEdit.md">garage/plate_outline_edit.gd</a><small>garage/plate_outline_edit.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProfileView.md">garage/profile_view.gd</a><small>garage/profile_view.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageRingEditor.md">garage/ring_editor.gd</a><small>garage/ring_editor.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>装甲与防护</strong><small>8 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageApsForm.md">garage/aps_form.gd</a><small>garage/aps_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageArmorSection.md">garage/armor_section.gd</a><small>garage/armor_section.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageCompositeForm.md">garage/composite_form.gd</a><small>garage/composite_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageModularArmorForm.md">garage/modular_armor_form.gd</a><small>garage/modular_armor_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProtectionForm.md">garage/protection_form.gd</a><small>garage/protection_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProtectionLayout.md">garage/protection_layout.gd</a><small>garage/protection_layout.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageReactiveForm.md">garage/reactive_form.gd</a><small>garage/reactive_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageReactiveLayout.md">garage/reactive_layout.gd</a><small>garage/reactive_layout.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>武器与供弹表单</strong><small>9 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>武器与炮塔</strong><small>7 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageAutocannonForm.md">garage/autocannon_form.gd</a><small>garage/autocannon_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageFeedForm.md">garage/feed_form.gd</a><small>garage/feed_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageGuidedAmmoForm.md">garage/guided_ammo_form.gd</a><small>garage/guided_ammo_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageGuidedArmory.md">garage/guided_armory.gd</a><small>garage/guided_armory.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageGuidedForm.md">garage/guided_form.gd</a><small>garage/guided_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageGunPreview.md">garage/gun_preview.gd</a><small>garage/gun_preview.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageTurretFittingsForm.md">garage/turret_fittings_form.gd</a><small>garage/turret_fittings_form.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>烟幕与抛壳</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageEjectionForm.md">garage/ejection_form.gd</a><small>garage/ejection_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageSmokeForm.md">garage/smoke_form.gd</a><small>garage/smoke_form.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>动力行走与热控表单</strong><small>9 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>动力传动</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GaragePowerForm.md">garage/power_form.gd</a><small>garage/power_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageRoadDiagram.md">garage/road_diagram.gd</a><small>garage/road_diagram.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageRoadForm.md">garage/road_form.gd</a><small>garage/road_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageRunningForm.md">garage/running_form.gd</a><small>garage/running_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageTransmissionForm.md">garage/transmission_form.gd</a><small>garage/transmission_form.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>悬挂履带</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageSuspensionForm.md">garage/suspension_form.gd</a><small>garage/suspension_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageTrackWheelForm.md">garage/track_wheel_form.gd</a><small>garage/track_wheel_form.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>散热热管理</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageThermalForm.md">garage/thermal_form.gd</a><small>garage/thermal_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageThermalView.md">garage/thermal_view.gd</a><small>garage/thermal_view.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>乘员内饰与外观表单</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>乘员与内饰</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageCrewPreview.md">garage/crew_preview.gd</a><small>garage/crew_preview.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageInteriorDisplay.md">garage/interior_display.gd</a><small>garage/interior_display.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageInteriorGeometry.md">garage/interior_geometry.gd</a><small>garage/interior_geometry.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageInteriorTools.md">garage/interior_tools.gd</a><small>garage/interior_tools.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageInteriorView.md">garage/interior_view.gd</a><small>garage/interior_view.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>外观与灯光</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageDecorationForm.md">garage/decoration_form.gd</a><small>garage/decoration_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageLightingForm.md">garage/lighting_form.gd</a><small>garage/lighting_form.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageLiveryForm.md">garage/livery_form.gd</a><small>garage/livery_form.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 11. 工程分析与 Pro 建模 {: #system-11 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>工程分析与 Pro 建模</strong><small>19 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>工程分析</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>工程分析工具</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageEngineeringAnalysis.md">garage/engineering_analysis.gd</a><small>garage/engineering_analysis.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageEngineeringAnalysisMode.md">garage/engineering_analysis_mode.gd</a><small>garage/engineering_analysis_mode.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageEngineeringLayers.md">garage/engineering_layers.gd</a><small>garage/engineering_layers.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageEngineeringPlan.md">garage/engineering_plan.gd</a><small>garage/engineering_plan.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageEngineeringTools.md">garage/engineering_tools.gd</a><small>garage/engineering_tools.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageTransmissionTrial.md">garage/transmission_trial.gd</a><small>garage/transmission_trial.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>部件转换</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageOscillatingConverter.md">garage/oscillating_converter.gd</a><small>garage/oscillating_converter.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageOscillatingPanel.md">garage/oscillating_panel.gd</a><small>garage/oscillating_panel.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>Pro 建模</strong><small>11 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>建模操作</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProConstraints.md">garage/pro/constraints.gd</a><small>garage/pro/constraints.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProModeling.md">garage/pro/modeling.gd</a><small>garage/pro/modeling.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProStructures.md">garage/pro/structures.gd</a><small>garage/pro/structures.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProSurface.md">garage/pro/surface.gd</a><small>garage/pro/surface.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>选择与历史</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProHistory.md">garage/pro/history.gd</a><small>garage/pro/history.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProReference.md">garage/pro/reference.gd</a><small>garage/pro/reference.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProSelection.md">garage/pro/selection.gd</a><small>garage/pro/selection.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>读取与视图</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProDepthBuffer.md">garage/pro/depth_buffer.gd</a><small>garage/pro/depth_buffer.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProStaticReader.md">garage/pro/static_reader.gd</a><small>garage/pro/static_reader.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProView.md">garage/pro/view.gd</a><small>garage/pro/view.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageProWorkspace.md">garage/pro/workspace.gd</a><small>garage/pro/workspace.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 12. 蓝图分享与工坊仓储 {: #system-12 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>蓝图分享与工坊仓储</strong><small>9 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>蓝图分享</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>分享文件</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageShareBlueprint.md">garage/share_blueprint.gd</a><small>garage/share_blueprint.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageShareCenter.md">garage/share_center.gd</a><small>garage/share_center.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageShareFiles.md">garage/share_files.gd</a><small>garage/share_files.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>分享卡片与缩略图</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageShareCard.md">garage/share_card.gd</a><small>garage/share_card.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageSharePng.md">garage/share_png.gd</a><small>garage/share_png.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageThumbnail.md">garage/thumbnail.gd</a><small>garage/thumbnail.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>工坊仓储与恢复</strong><small>3 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>工坊存储</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageWarehouse.md">garage/warehouse.gd</a><small>garage/warehouse.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageWorkshopSpace.md">garage/workshop_space.gd</a><small>garage/workshop_space.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>工坊恢复</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageWorkshopRecovery.md">garage/workshop_recovery.gd</a><small>garage/workshop_recovery.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 13. 航空系统 {: #system-13 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>航空系统</strong><small>32 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>飞行控制与仪表</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>飞行控制</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAero.md">aviation/aero.gd</a><small>aviation/aero.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirCondition.md">aviation/air_condition.gd</a><small>aviation/air_condition.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationFlight.md">aviation/flight.gd</a><small>aviation/flight.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationFlightSim.md">aviation/flight_sim.gd</a><small>aviation/flight_sim.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationSmartAssist.md">aviation/smart_assist.gd</a><small>aviation/smart_assist.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>仪表与遥测</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AviationFlightHud.md">aviation/flight_hud.gd</a><small>aviation/flight_hud.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationTelemetry.md">aviation/telemetry.gd</a><small>aviation/telemetry.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>机体结构与动力</strong><small>10 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>气动结构</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirframe.md">aviation/airframe.gd</a><small>aviation/airframe.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationStructure.md">aviation/structure.gd</a><small>aviation/structure.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>动力与旋翼</strong><small>8 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AviationBladeExposure.md">aviation/blade_exposure.gd</a><small>aviation/blade_exposure.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationDeck.md">aviation/deck.gd</a><small>aviation/deck.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationDownwash.md">aviation/downwash.gd</a><small>aviation/downwash.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationEngineFit.md">aviation/engine_fit.gd</a><small>aviation/engine_fit.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationMirrorOps.md">aviation/mirror_ops.gd</a><small>aviation/mirror_ops.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationPowerplant.md">aviation/powerplant.gd</a><small>aviation/powerplant.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationRotorRig.md">aviation/rotor_rig.gd</a><small>aviation/rotor_rig.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationWakePool.md">aviation/wake_pool.gd</a><small>aviation/wake_pool.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>挂载与武器</strong><small>10 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>挂载管理</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirContact.md">aviation/air_contact.gd</a><small>aviation/air_contact.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirLoadout.md">aviation/air_loadout.gd</a><small>aviation/air_loadout.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirMount.md">aviation/air_mount.gd</a><small>aviation/air_mount.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirStores.md">aviation/air_stores.gd</a><small>aviation/air_stores.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationStoreArt.md">aviation/store_art.gd</a><small>aviation/store_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationStoreHud.md">aviation/store_hud.gd</a><small>aviation/store_hud.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>武器与视觉</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirDamage.md">aviation/air_damage.gd</a><small>aviation/air_damage.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirSight.md">aviation/air_sight.gd</a><small>aviation/air_sight.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationFlareEffect.md">aviation/flare_effect.gd</a><small>aviation/flare_effect.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationRocketTrail.md">aviation/rocket_trail.gd</a><small>aviation/rocket_trail.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>航空工坊与试验</strong><small>5 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>模型与检查</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirInspector.md">aviation/air_inspector.gd</a><small>aviation/air_inspector.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationAirModel.md">aviation/air_model.gd</a><small>aviation/air_model.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationTestRunner.md">aviation/test_runner.gd</a><small>aviation/test_runner.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>机库与工坊</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AviationWarehouse.md">aviation/warehouse.gd</a><small>aviation/warehouse.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AviationWorkshop.md">aviation/workshop.gd</a><small>aviation/workshop.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 14. 舰船与港口 {: #system-14 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>舰船与港口</strong><small>21 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>舰船设计</strong><small>13 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>总体设计</strong><small>8 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NavalDesign.md">naval/design.gd</a><small>naval/design.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalGeometry.md">naval/geometry.gd</a><small>naval/geometry.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalHullGizmo.md">naval/hull_gizmo.gd</a><small>naval/hull_gizmo.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalMarineArt.md">naval/marine_art.gd</a><small>naval/marine_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalMarineDrive.md">naval/marine_drive.gd</a><small>naval/marine_drive.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalMarineSystem.md">naval/marine_system.gd</a><small>naval/marine_system.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalPhysics.md">naval/physics.gd</a><small>naval/physics.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalPlateStructure.md">naval/plate_structure.gd</a><small>naval/plate_structure.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>内部空间</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NavalArchive.md">naval/archive.gd</a><small>naval/archive.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalInspectionShell.md">naval/inspection_shell.gd</a><small>naval/inspection_shell.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalInteriorArt.md">naval/interior_art.gd</a><small>naval/interior_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalInteriorSpace.md">naval/interior_space.gd</a><small>naval/interior_space.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalWalkthrough.md">naval/walkthrough.gd</a><small>naval/walkthrough.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>港口与海域</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>港口地图</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NavalHarbor.md">naval/harbor.gd</a><small>naval/harbor.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalHarborMap.md">naval/harbor_map.gd</a><small>naval/harbor_map.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalOcean.md">naval/ocean.gd</a><small>naval/ocean.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>试航与表现</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NavalAudio.md">naval/audio.gd</a><small>naval/audio.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalShipyard.md">naval/shipyard.gd</a><small>naval/shipyard.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalShipyardTrialHud.md">naval/shipyard_trial_hud.gd</a><small>naval/shipyard_trial_hud.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalShipyardUi.md">naval/shipyard_ui.gd</a><small>naval/shipyard_ui.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NavalWakeFx.md">naval/wake_fx.gd</a><small>naval/wake_fx.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 15. 战斗与战术 {: #system-15 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>战斗与战术</strong><small>27 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>战术 AI 与指挥</strong><small>13 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>指挥与决策</strong><small>7 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="BattleAiCapabilities.md">battle/ai_capabilities.gd</a><small>battle/ai_capabilities.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleAiCommand.md">battle/ai_command.gd</a><small>battle/ai_command.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleAiPositions.md">battle/ai_positions.gd</a><small>battle/ai_positions.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleAiProgress.md">battle/ai_progress.gd</a><small>battle/ai_progress.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleFormation.md">battle/formation.gd</a><small>battle/formation.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleTactics.md">battle/tactics.gd</a><small>battle/tactics.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleTeamCommand.md">battle/team_command.gd</a><small>battle/team_command.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>感知与火力控制</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="BattleAiFireControl.md">battle/ai_fire_control.gd</a><small>battle/ai_fire_control.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattlePerception.md">battle/perception.gd</a><small>battle/perception.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleRadioLink.md">battle/radio_link.gd</a><small>battle/radio_link.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleSectorSearch.md">battle/sector_search.gd</a><small>battle/sector_search.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleTankAi.md">battle/tank_ai.gd</a><small>battle/tank_ai.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>检查器</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="BattleAiInspector.md">battle/ai_inspector.gd</a><small>battle/ai_inspector.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>遭遇战与部署</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>战斗定义</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="BattleCustomBattle.md">battle/custom_battle.gd</a><small>battle/custom_battle.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleCustomPlan.md">battle/custom_plan.gd</a><small>battle/custom_plan.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleDeployment.md">battle/deployment.gd</a><small>battle/deployment.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleEncounter.md">battle/encounter.gd</a><small>battle/encounter.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleEncounterRules.md">battle/encounter_rules.gd</a><small>battle/encounter_rules.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleQualityScenario.md">battle/quality_scenario.gd</a><small>battle/quality_scenario.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>乘员安全与指令</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="BattleCrewSafety.md">battle/crew_safety.gd</a><small>battle/crew_safety.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleOrderMap.md">battle/order_map.gd</a><small>battle/order_map.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>战斗界面与记录</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>界面与反馈</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="BattleBattleUi.md">battle/battle_ui.gd</a><small>battle/battle_ui.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleEncounterHud.md">battle/encounter_hud.gd</a><small>battle/encounter_hud.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleHitConfirmation.md">battle/hit_confirmation.gd</a><small>battle/hit_confirmation.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleTargetHighlight.md">battle/target_highlight.gd</a><small>battle/target_highlight.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>记录与观察</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="BattleMissionRecord.md">battle/mission_record.gd</a><small>battle/mission_record.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="BattleOfflineObserver.md">battle/offline_observer.gd</a><small>battle/offline_observer.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 16. 试验场与测试设备 {: #system-16 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>试验场与测试设备</strong><small>22 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>靶场与训练</strong><small>11 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>靶场设施</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeBaseFacilities.md">range/base_facilities.gd</a><small>range/base_facilities.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeRange.md">range/range.gd</a><small>range/range.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>驾驶训练</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeDrivingCourse.md">range/driving_course.gd</a><small>range/driving_course.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeTravelGround.md">range/travel_ground.gd</a><small>range/travel_ground.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>空地训练</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeAirPractice.md">range/air_practice.gd</a><small>range/air_practice.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeDeploymentMap.md">range/deployment_map.gd</a><small>range/deployment_map.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>观瞄与仪器</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeArtillerySight.md">range/artillery_sight.gd</a><small>range/artillery_sight.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeSightDisplay.md">range/sight_display.gd</a><small>range/sight_display.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeSightReticle.md">range/sight_reticle.gd</a><small>range/sight_reticle.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeTerminalStyle.md">range/terminal_style.gd</a><small>range/terminal_style.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeThermalSight.md">range/thermal_sight.gd</a><small>range/thermal_sight.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>试验与诊断</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>装甲试验</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeArmorLab.md">range/armor_lab.gd</a><small>range/armor_lab.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeReactiveAnalysis.md">range/reactive_analysis.gd</a><small>range/reactive_analysis.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeXrayMaterial.md">range/xray_material.gd</a><small>range/xray_material.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>状态与损伤</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeConditionMap.md">range/condition_map.gd</a><small>range/condition_map.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeDamageView.md">range/damage_view.gd</a><small>range/damage_view.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeReplayProxy.md">range/replay_proxy.gd</a><small>range/replay_proxy.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeVehiclePhysicsDebug.md">range/vehicle_physics_debug.gd</a><small>range/vehicle_physics_debug.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>驾驶与观察设备</strong><small>4 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>面板与视角</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeCommanderFpv.md">range/commander_fpv.gd</a><small>range/commander_fpv.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeDriverPanel.md">range/driver_panel.gd</a><small>range/driver_panel.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeFleetPanel.md">range/fleet_panel.gd</a><small>range/fleet_panel.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeOrbitCamera.md">range/orbit_camera.gd</a><small>range/orbit_camera.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 17. 天气、气候与植被 {: #system-17 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>天气、气候与植被</strong><small>16 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>气候系统</strong><small>9 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>气候模型</strong><small>7 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeClimateCover.md">range/climate/cover.gd</a><small>range/climate/cover.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeClimateDeposition.md">range/climate/deposition.gd</a><small>range/climate/deposition.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeClimateLibrary.md">range/climate/library.gd</a><small>range/climate/library.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeClimateLight.md">range/climate/light.gd</a><small>range/climate/light.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeClimatePrecipitation.md">range/climate/precipitation.gd</a><small>range/climate/precipitation.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeClimateSequence.md">range/climate/sequence.gd</a><small>range/climate/sequence.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeClimateStorm.md">range/climate/storm.gd</a><small>range/climate/storm.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>天气与气候面板</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeClimatePanel.md">range/climate/panel.gd</a><small>range/climate/panel.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeFieldWeather.md">range/field_weather.gd</a><small>range/field_weather.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>地表与植被</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>地貌与地平线</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeHorizon.md">range/horizon.gd</a><small>range/horizon.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeLandscape.md">range/landscape.gd</a><small>range/landscape.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>植被</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeVegetationBlades.md">range/vegetation/blades.gd</a><small>range/vegetation/blades.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeVegetationImprints.md">range/vegetation/imprints.gd</a><small>range/vegetation/imprints.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeVegetationMeadow.md">range/vegetation/meadow.gd</a><small>range/vegetation/meadow.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeVegetationTimberFx.md">range/vegetation/timber_fx.gd</a><small>range/vegetation/timber_fx.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeVegetationWoodland.md">range/vegetation/woodland.gd</a><small>range/vegetation/woodland.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 18. 战斗特效与弹道表现 {: #system-18 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>战斗特效与弹道表现</strong><small>21 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>弹道与抛射</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>抛射与散射</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeProjectile.md">range/projectile.gd</a><small>range/projectile.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeScatterRays.md">range/scatter_rays.gd</a><small>range/scatter_rays.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>弹着与弹坑</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeCraterField.md">range/crater_field.gd</a><small>range/crater_field.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeImpactAnchor.md">range/impact_anchor.gd</a><small>range/impact_anchor.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeImpactEmitters.md">range/impact_emitters.gd</a><small>range/impact_emitters.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeImpactMarks.md">range/impact_marks.gd</a><small>range/impact_marks.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeImpactSurface.md">range/impact_surface.gd</a><small>range/impact_surface.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>烟尘与火焰</strong><small>8 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>烟尘与排气</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeExhaustStream.md">range/exhaust_stream.gd</a><small>range/exhaust_stream.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeSmokeField.md">range/smoke_field.gd</a><small>range/smoke_field.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeSmokeRound.md">range/smoke_round.gd</a><small>range/smoke_round.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeWeaponSmokeManager.md">range/weapon_smoke_manager.gd</a><small>range/weapon_smoke_manager.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>火焰与爆炸</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeBattleEffects.md">range/battle_effects.gd</a><small>range/battle_effects.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeBlastColumn.md">range/blast_column.gd</a><small>range/blast_column.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeFireEffect.md">range/fire_effect.gd</a><small>range/fire_effect.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeReactiveFx.md">range/reactive_fx.gd</a><small>range/reactive_fx.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>反馈与资源</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>反馈与镜头</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeGunFeedback.md">range/gun_feedback.gd</a><small>range/gun_feedback.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeHitCam.md">range/hit_cam.gd</a><small>range/hit_cam.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeTrackFeedback.md">range/track_feedback.gd</a><small>range/track_feedback.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>特效资源管理</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeEffectMeshPool.md">range/effect_mesh_pool.gd</a><small>range/effect_mesh_pool.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeFxBudget.md">range/fx_budget.gd</a><small>range/fx_budget.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="RangeFxPuffs.md">range/fx_puffs.gd</a><small>range/fx_puffs.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 19. 世界地图与场景 {: #system-19 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>世界地图与场景</strong><small>19 条脚本 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="MapAuthoring.md">地图与布局</a><small>`map` 条目、布局 JSON、资源要求、坐标规则与排错。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>地图框架与路网</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>战场与路网</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsBattlefield.md">maps/battlefield.gd</a><small>maps/battlefield.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsRoadGraph.md">maps/road_graph.gd</a><small>maps/road_graph.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>试验地图工具</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsTrialsBattle.md">maps/trials/battle.gd</a><small>maps/trials/battle.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsTrialsConsole.md">maps/trials/console.gd</a><small>maps/trials/console.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsTrialsGrounds.md">maps/trials/grounds.gd</a><small>maps/trials/grounds.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsTrialsInstruments.md">maps/trials/instruments.gd</a><small>maps/trials/instruments.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsTrialsWorks.md">maps/trials/works.gd</a><small>maps/trials/works.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>区域地图</strong><small>12 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>边境城镇</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsBorderTownBorderTown.md">maps/border_town/border_town.gd</a><small>maps/border_town/border_town.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsBorderTownMinimap.md">maps/border_town/minimap.gd</a><small>maps/border_town/minimap.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>灰湾街区</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsGreybayDistrictGreybayDistrict.md">maps/greybay_district/greybay_district.gd</a><small>maps/greybay_district/greybay_district.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>军用机场</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsMilitaryAirbaseAirbaseAssets.md">maps/military_airbase/airbase_assets.gd</a><small>maps/military_airbase/airbase_assets.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsMilitaryAirbaseMilitaryAirbase.md">maps/military_airbase/military_airbase.gd</a><small>maps/military_airbase/military_airbase.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>试验场</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsProvingGroundProvingGround.md">maps/proving_ground/proving_ground.gd</a><small>maps/proving_ground/proving_ground.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>破碎前线</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsShatteredFrontlineShatteredFrontline.md">maps/shattered_frontline/shattered_frontline.gd</a><small>maps/shattered_frontline/shattered_frontline.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>冬季林地</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsWinterWoodlandMeshBuilder.md">maps/winter_woodland/mesh_builder.gd</a><small>maps/winter_woodland/mesh_builder.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsWinterWoodlandVillageArt.md">maps/winter_woodland/village_art.gd</a><small>maps/winter_woodland/village_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsWinterWoodlandWinterWoodland.md">maps/winter_woodland/winter_woodland.gd</a><small>maps/winter_woodland/winter_woodland.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="MapsWinterWoodlandWoodlandArt.md">maps/winter_woodland/woodland_art.gd</a><small>maps/winter_woodland/woodland_art.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>展会建筑</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="MapsExpoArchitecture.md">maps/expo/architecture.gd</a><small>maps/expo/architecture.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 20. 生涯与企业经营 {: #system-20 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>生涯与企业经营</strong><small>35 条脚本 · 3 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="CareerResearchEconomy.md">生涯、科技树与经济</a><small>每日时段、企业等级、经营规则、科技树与型号研发费用、经济边界。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="ProductionContractsMarket.md">生产、合同与市场经营</a><small>样车登记、工厂产线与材料、工单、合同交付结算、公开市场与兵工供货。</small></li>
<li><span class="mech-tree-leaf">专题</span><a href="TrialsExposCompetitionsResearch.md">试验、展会、竞赛与自主科研</a><small>试车任务与记录、展会与设计评选、企业竞赛、自主科研与经营里程碑。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>企业治理</strong><small>11 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>公司架构与规则</strong><small>10 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="CareerActivityPages.md">career/activity_pages.gd</a><small>career/activity_pages.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerAssessment.md">career/assessment.gd</a><small>career/assessment.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerCompany.md">career/company.gd</a><small>career/company.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerEvaluation.md">career/evaluation.gd</a><small>career/evaluation.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerGrowthRules.md">career/growth_rules.gd</a><small>career/growth_rules.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerOperatingRules.md">career/operating_rules.gd</a><small>career/operating_rules.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerOperationsUi.md">career/operations_ui.gd</a><small>career/operations_ui.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerStorage.md">career/storage.gd</a><small>career/storage.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerTerminal.md">career/terminal.gd</a><small>career/terminal.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerVisuals.md">career/visuals.gd</a><small>career/visuals.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>人力与岗位</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="CareerWorkforce.md">career/workforce.gd</a><small>career/workforce.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>研发与产业</strong><small>17 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>科技研发</strong><small>9 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="CareerCatalog.md">career/catalog.gd</a><small>career/catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerDevelopment.md">career/development.gd</a><small>career/development.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerIndustryCatalog.md">career/industry_catalog.gd</a><small>career/industry_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerModelResearch.md">career/model_research.gd</a><small>career/model_research.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerResearchCatalog.md">career/research_catalog.gd</a><small>career/research_catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerResearchEquipment.md">career/research_equipment.gd</a><small>career/research_equipment.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerResearchGraph.md">career/research_graph.gd</a><small>career/research_graph.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerResearchScreen.md">career/research_screen.gd</a><small>career/research_screen.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerShowcases.md">career/showcases.gd</a><small>career/showcases.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>采购与市场</strong><small>8 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="CareerApsProcurement.md">career/aps_procurement.gd</a><small>career/aps_procurement.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerArmaments.md">career/armaments.gd</a><small>career/armaments.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerAutocannonProcurement.md">career/autocannon_procurement.gd</a><small>career/autocannon_procurement.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerGuidedProcurement.md">career/guided_procurement.gd</a><small>career/guided_procurement.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerIndustryMarket.md">career/industry_market.gd</a><small>career/industry_market.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerModularProcurement.md">career/modular_procurement.gd</a><small>career/modular_procurement.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerPublicMarket.md">career/public_market.gd</a><small>career/public_market.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerSuspensionProcurement.md">career/suspension_procurement.gd</a><small>career/suspension_procurement.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>生产与经营</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>工厂与工单</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="CareerFactory.md">career/factory.gd</a><small>career/factory.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerWorks.md">career/works.gd</a><small>career/works.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerWorkshopOrder.md">career/workshop_order.gd</a><small>career/workshop_order.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>试验与竞赛</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="CareerRewardView.md">career/reward_view.gd</a><small>career/reward_view.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerTournamentBracket.md">career/tournament_bracket.gd</a><small>career/tournament_bracket.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerTournaments.md">career/tournaments.gd</a><small>career/tournaments.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="CareerTrial.md">career/trial.gd</a><small>career/trial.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 21. 营区与人员生活 {: #system-21 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>营区与人员生活</strong><small>33 条脚本 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="WorkforceCampMedical.md">员工、军营与医疗</a><small>员工岗位与排班、聘任培训、营区时段与房间、伤情疗养与退役返聘。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>营区日常</strong><small>17 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>营区总控与日程</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCalendar.md">personnel/calendar.gd</a><small>personnel/calendar.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCamp.md">personnel/camp.gd</a><small>personnel/camp.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampClock.md">personnel/camp_clock.gd</a><small>personnel/camp_clock.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampPages.md">personnel/camp_pages.gd</a><small>personnel/camp_pages.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampRecords.md">personnel/camp_records.gd</a><small>personnel/camp_records.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampSchedule.md">personnel/camp_schedule.gd</a><small>personnel/camp_schedule.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>营区场景与角色</strong><small>11 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampDialogue.md">personnel/camp_dialogue.gd</a><small>personnel/camp_dialogue.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampDorm.md">personnel/camp_dorm.gd</a><small>personnel/camp_dorm.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampGallery.md">personnel/camp_gallery.gd</a><small>personnel/camp_gallery.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampGround.md">personnel/camp_ground.gd</a><small>personnel/camp_ground.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampLife.md">personnel/camp_life.gd</a><small>personnel/camp_life.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCampPortraits.md">personnel/camp_portraits.gd</a><small>personnel/camp_portraits.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelGroundMotion.md">personnel/ground_motion.gd</a><small>personnel/ground_motion.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelServiceArt.md">personnel/service_art.gd</a><small>personnel/service_art.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelServiceMotion.md">personnel/service_motion.gd</a><small>personnel/service_motion.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelWalkControls.md">personnel/walk_controls.gd</a><small>personnel/walk_controls.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelYard.md">personnel/yard.gd</a><small>personnel/yard.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>人员外观与工坊</strong><small>16 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>服装与试衣</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelAtelier.md">personnel/atelier.gd</a><small>personnel/atelier.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelFabric.md">personnel/fabric.gd</a><small>personnel/fabric.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelFittingRoom.md">personnel/fitting_room.gd</a><small>personnel/fitting_room.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelOutfit.md">personnel/outfit.gd</a><small>personnel/outfit.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelWardrobe.md">personnel/wardrobe.gd</a><small>personnel/wardrobe.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>造型与表演</strong><small>9 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelAttachmentRig.md">personnel/attachment_rig.gd</a><small>personnel/attachment_rig.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelExpression.md">personnel/expression.gd</a><small>personnel/expression.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelHairRig.md">personnel/hair_rig.gd</a><small>personnel/hair_rig.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelPerformance.md">personnel/performance.gd</a><small>personnel/performance.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelPoseBook.md">personnel/pose_book.gd</a><small>personnel/pose_book.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelProportions.md">personnel/proportions.gd</a><small>personnel/proportions.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelSecondaryMotion.md">personnel/secondary_motion.gd</a><small>personnel/secondary_motion.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelShowroom.md">personnel/showroom.gd</a><small>personnel/showroom.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelStudio.md">personnel/studio.gd</a><small>personnel/studio.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>纪念与铭文</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelInscription.md">personnel/inscription.gd</a><small>personnel/inscription.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelKeepsake.md">personnel/keepsake.gd</a><small>personnel/keepsake.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 22. 乘员装备与野战 {: #system-22 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>乘员装备与野战</strong><small>21 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>乘员管理与装备</strong><small>14 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>人员名册</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCrewUi.md">personnel/crew_ui.gd</a><small>personnel/crew_ui.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelMenuCrew.md">personnel/menu_crew.gd</a><small>personnel/menu_crew.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelRoster.md">personnel/roster.gd</a><small>personnel/roster.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelVoicePanel.md">personnel/voice_panel.gd</a><small>personnel/voice_panel.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>装备与装具</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelEquipmentPanel.md">personnel/equipment_panel.gd</a><small>personnel/equipment_panel.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelIssue.md">personnel/issue.gd</a><small>personnel/issue.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelLoadout.md">personnel/loadout.gd</a><small>personnel/loadout.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelPreparation.md">personnel/preparation.gd</a><small>personnel/preparation.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelProtection.md">personnel/protection.gd</a><small>personnel/protection.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelVehicleOrders.md">personnel/vehicle_orders.gd</a><small>personnel/vehicle_orders.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>出击与通信</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelBoarding.md">personnel/boarding.gd</a><small>personnel/boarding.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelCommsRehearsal.md">personnel/comms_rehearsal.gd</a><small>personnel/comms_rehearsal.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelSortie.md">personnel/sortie.gd</a><small>personnel/sortie.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelTacticalClips.md">personnel/tactical_clips.gd</a><small>personnel/tactical_clips.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>野战与医疗</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>野战行动</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelField.md">personnel/field.gd</a><small>personnel/field.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelFieldBody.md">personnel/field_body.gd</a><small>personnel/field_body.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelFieldHud.md">personnel/field_hud.gd</a><small>personnel/field_hud.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelFieldMotion.md">personnel/field_motion.gd</a><small>personnel/field_motion.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelFieldRoute.md">personnel/field_route.gd</a><small>personnel/field_route.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>医疗照护</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelMedicine.md">personnel/medicine.gd</a><small>personnel/medicine.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="PersonnelWard.md">personnel/ward.gd</a><small>personnel/ward.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 23. 展会与展示空间 {: #system-23 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>展会与展示空间</strong><small>21 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>展会运行</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>展示与交换</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ExpoDisplay.md">expo/display.gd</a><small>expo/display.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ExpoExchange.md">expo/exchange.gd</a><small>expo/exchange.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ExpoVisit.md">expo/visit.gd</a><small>expo/visit.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>展会驱动</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ExpoDriver.md">expo/driver.gd</a><small>expo/driver.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ExpoGeometry.md">expo/geometry.gd</a><small>expo/geometry.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ExpoSession.md">expo/session.gd</a><small>expo/session.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>军械展厅</strong><small>11 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>展厅装配与布局</strong><small>7 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeAssembly.md">garage/forge/assembly.gd</a><small>garage/forge/assembly.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeBay.md">garage/forge/bay.gd</a><small>garage/forge/bay.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeDirector.md">garage/forge/director.gd</a><small>garage/forge/director.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeExhibit.md">garage/forge/exhibit.gd</a><small>garage/forge/exhibit.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeLayout.md">garage/forge/layout.gd</a><small>garage/forge/layout.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeRefit.md">garage/forge/refit.gd</a><small>garage/forge/refit.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeRig.md">garage/forge/rig.gd</a><small>garage/forge/rig.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>展厅演出与导播</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeBoarding.md">garage/forge/boarding.gd</a><small>garage/forge/boarding.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeSound.md">garage/forge/sound.gd</a><small>garage/forge/sound.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeStudio.md">garage/forge/studio.gd</a><small>garage/forge/studio.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageForgeWriter.md">garage/forge/writer.gd</a><small>garage/forge/writer.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>展示与整备空间</strong><small>4 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>展厅与整备</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="GarageIndustrialHall.md">garage/industrial_hall.gd</a><small>garage/industrial_hall.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="GarageServiceBay.md">garage/service_bay.gd</a><small>garage/service_bay.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>机库界面</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="HangarHangarHall.md">hangar/hangar_hall.gd</a><small>hangar/hangar_hall.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="HangarHangarScreen.md">hangar/hangar_screen.gd</a><small>hangar/hangar_screen.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 24. 音频与语音 {: #system-24 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>音频与语音</strong><small>16 条脚本 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="VisualsAudioLocale.md">视觉、音频与本地内容</a><small>`theme`、`audio`、`music`、`voice`、`crew_look`、`crew_head`、`livery` 与 LOCAL。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>载具与战斗音频</strong><small>9 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>引擎与车辆循环</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AudioEngineAudio.md">audio/engine_audio.gd</a><small>audio/engine_audio.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioVehicleLoops.md">audio/vehicle_loops.gd</a><small>audio/vehicle_loops.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>枪炮与战斗音效</strong><small>7 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AudioGameAudio.md">audio/game_audio.gd</a><small>audio/game_audio.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioRangeAudio.md">audio/range_audio.gd</a><small>audio/range_audio.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioReportBank.md">audio/report_bank.gd</a><small>audio/report_bank.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioShotLayers.md">audio/shot_layers.gd</a><small>audio/shot_layers.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioShotSpace.md">audio/shot_space.gd</a><small>audio/shot_space.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioSmokeAudio.md">audio/smoke_audio.gd</a><small>audio/smoke_audio.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioSoundBank.md">audio/sound_bank.gd</a><small>audio/sound_bank.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>乘员语音</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>通用与英语乘员</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AudioCrewLanguages.md">audio/crew_languages.gd</a><small>audio/crew_languages.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioCrewVoice.md">audio/crew_voice.gd</a><small>audio/crew_voice.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>日语语音</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AudioJaCrewDirector.md">audio/ja_crew_director.gd</a><small>audio/ja_crew_director.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioJaVoiceBank.md">audio/ja_voice_bank.gd</a><small>audio/ja_voice_bank.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="AudioJaVoiceCatalog.md">audio/ja_voice_catalog.gd</a><small>audio/ja_voice_catalog.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>俄语语音</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AudioRussianCrew.md">audio/russian_crew.gd</a><small>audio/russian_crew.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>环境音频</strong><small>1 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>雨声音频</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="RangeRainAudio.md">range/rain_audio.gd</a><small>range/rain_audio.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 25. 界面与平台 {: #system-25 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>界面与平台</strong><small>37 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>战斗 HUD 与仪表</strong><small>17 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>HUD 组件</strong><small>9 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="UiAutonomyHud.md">ui/autonomy_hud.gd</a><small>ui/autonomy_hud.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiCombatLayout.md">ui/combat_layout.gd</a><small>ui/combat_layout.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiCombatLayoutScreen.md">ui/combat_layout_screen.gd</a><small>ui/combat_layout_screen.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiCrewStatusPanel.md">ui/crew_status_panel.gd</a><small>ui/crew_status_panel.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiCrewSubtitle.md">ui/crew_subtitle.gd</a><small>ui/crew_subtitle.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiDirectionPad.md">ui/direction_pad.gd</a><small>ui/direction_pad.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiHitFeedback.md">ui/hit_feedback.gd</a><small>ui/hit_feedback.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiStick.md">ui/stick.gd</a><small>ui/stick.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiTouchAction.md">ui/touch_action.gd</a><small>ui/touch_action.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>桌面 HUD</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopBattleHud.md">ui/desktop/battle_hud.gd</a><small>ui/desktop/battle_hud.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopFieldInstruments.md">ui/desktop/field_instruments.gd</a><small>ui/desktop/field_instruments.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopVisorHud.md">ui/desktop/visor_hud.gd</a><small>ui/desktop/visor_hud.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopControls.md">ui/desktop_controls.gd</a><small>ui/desktop_controls.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>移动 HUD</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="UiMobileChrome.md">ui/mobile_chrome.gd</a><small>ui/mobile_chrome.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiMobileInstruments.md">ui/mobile_instruments.gd</a><small>ui/mobile_instruments.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiMobileTouchFace.md">ui/mobile_touch_face.gd</a><small>ui/mobile_touch_face.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiTouchMenuSheet.md">ui/touch_menu_sheet.gd</a><small>ui/touch_menu_sheet.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>菜单与流程界面</strong><small>13 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>主菜单与启动</strong><small>7 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopMainMenu.md">ui/desktop/main_menu.gd</a><small>ui/desktop/main_menu.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiLoadingScreen.md">ui/loading_screen.gd</a><small>ui/loading_screen.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiMainMenu.md">ui/main_menu.gd</a><small>ui/main_menu.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiMapSelection.md">ui/map_selection.gd</a><small>ui/map_selection.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiMenuTarget.md">ui/menu_target.gd</a><small>ui/menu_target.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiReleaseAccess.md">ui/release_access.gd</a><small>ui/release_access.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiStartupIntro.md">ui/startup_intro.gd</a><small>ui/startup_intro.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>设置与偏好</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="UiDeviceCapabilities.md">ui/device_capabilities.gd</a><small>ui/device_capabilities.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiGraphicsQuality.md">ui/graphics_quality.gd</a><small>ui/graphics_quality.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiPreferences.md">ui/preferences.gd</a><small>ui/preferences.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiQualityCheck.md">ui/quality_check.gd</a><small>ui/quality_check.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiQualityPolicy.md">ui/quality_policy.gd</a><small>ui/quality_policy.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiSettingsScreen.md">ui/settings_screen.gd</a><small>ui/settings_screen.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>主题、皮肤与平台</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>主题与皮肤</strong><small>5 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopChrome.md">ui/desktop/chrome.gd</a><small>ui/desktop/chrome.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopIndustrialTheme.md">ui/desktop/industrial_theme.gd</a><small>ui/desktop/industrial_theme.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopWorkshopDesk.md">ui/desktop/workshop_desk.gd</a><small>ui/desktop/workshop_desk.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiDesktopWorkshopTheme.md">ui/desktop/workshop_theme.gd</a><small>ui/desktop/workshop_theme.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiSkin.md">ui/skin.gd</a><small>ui/skin.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>平台兼容</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="UiAndroidCompat.md">ui/android_compat.gd</a><small>ui/android_compat.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="UiWindowsRenderer.md">ui/windows_renderer.gd</a><small>ui/windows_renderer.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 26. 网络与联机 {: #system-26 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>网络与联机</strong><small>15 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>发现与目录</strong><small>3 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>服务器发现</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkDirectoryEndpoint.md">network/directory_endpoint.gd</a><small>network/directory_endpoint.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkDiscovery.md">network/discovery.gd</a><small>network/discovery.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkRoomDirectory.md">network/room_directory.gd</a><small>network/room_directory.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>协议与传输</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>协议与内容签名</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkContentSignature.md">network/content_signature.gd</a><small>network/content_signature.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkProtocol.md">network/protocol.gd</a><small>network/protocol.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkSession.md">network/session.gd</a><small>network/session.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>传输与队列</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkPacketQueue.md">network/packet_queue.gd</a><small>network/packet_queue.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkTransport.md">network/transport.gd</a><small>network/transport.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkUdpRelay.md">network/udp_relay.gd</a><small>network/udp_relay.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>大厅与对战</strong><small>6 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>大厅与聊天</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkChat.md">network/chat.gd</a><small>network/chat.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkLobby.md">network/lobby.gd</a><small>network/lobby.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>同步与观战</strong><small>4 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkBattle.md">network/battle.gd</a><small>network/battle.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkBattleRecovery.md">network/battle_recovery.gd</a><small>network/battle_recovery.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkObserverHud.md">network/observer_hud.gd</a><small>network/observer_hud.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="NetworkVehicleReplica.md">network/vehicle_replica.gd</a><small>network/vehicle_replica.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 27. 模组与数据扩展 {: #system-27 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>模组与数据扩展</strong><small>12 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模组包与契约</strong><small>3 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>包格式</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ModsBundle.md">mods/bundle.gd</a><small>mods/bundle.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ModsContract.md">mods/contract.gd</a><small>mods/contract.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ModsPackage.md">mods/package.gd</a><small>mods/package.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模组运行时</strong><small>7 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>运行时与目录</strong><small>6 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ModsCatalog.md">mods/catalog.gd</a><small>mods/catalog.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ModsDb.md">mods/db.gd</a><small>mods/db.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ModsDevices.md">mods/devices.gd</a><small>mods/devices.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ModsManager.md">mods/manager.gd</a><small>mods/manager.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ModsRuntime.md">mods/runtime.gd</a><small>mods/runtime.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="ModsStart.md">mods/start.gd</a><small>mods/start.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>存档兼容</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ModsSaves.md">mods/saves.gd</a><small>mods/saves.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>模组战场与模板</strong><small>2 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>模组战场</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ModsBattlefield.md">mods/battlefield.gd</a><small>mods/battlefield.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>模板</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ModsTemplates.md">mods/templates.gd</a><small>mods/templates.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 28. 性能优化 {: #system-28 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>性能优化</strong><small>7 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>预算与追踪</strong><small>5 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>战斗预算</strong><small>2 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="OptimizationBattleBudget.md">optimization/battle_budget.gd</a><small>optimization/battle_budget.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="OptimizationOptConfig.md">optimization/opt_config.gd</a><small>optimization/opt_config.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>运行诊断</strong><small>3 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="OptimizationPhysicsBackendCheck.md">optimization/physics_backend_check.gd</a><small>optimization/physics_backend_check.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="OptimizationRuntimeTrace.md">optimization/runtime_trace.gd</a><small>optimization/runtime_trace.gd.txt</small></li>
<li><span class="mech-tree-leaf">脚本</span><a href="OptimizationTickProfile.md">optimization/tick_profile.gd</a><small>optimization/tick_profile.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>批处理作业</strong><small>2 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>命中计算</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="OptimizationImpactJobs.md">optimization/impact_jobs.gd</a><small>optimization/impact_jobs.gd.txt</small></li>
</ul>
</details>
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>齐射计算</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="OptimizationVolleyJobs.md">optimization/volley_jobs.gd</a><small>optimization/volley_jobs.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 29. 资源与开发工具 {: #system-29 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>资源与开发工具</strong><small>2 条脚本 · 1 篇专题</small></summary>
<div class="mech-tree-body">
<ul class="mech-tree-pages mech-tree-curated">
<li><span class="mech-tree-leaf">专题</span><a href="AssetsAndResources.md">资源与模型规范</a><small>路径安全、图片、音频、glTF/GLB 限制、`assets_redirects` 与同步。</small></li>
</ul>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>资源数据</strong><small>1 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>乘员套件</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="AssetsCrewKitContacts.md">assets/crew/kit/contacts.gd</a><small>assets/crew/kit/contacts.gd.txt</small></li>
</ul>
</details>
</div>
</details>
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>开发工具</strong><small>1 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>目录生成</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="ToolsCatalog710.md">tools/catalog_710.gd</a><small>tools/catalog_710.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>

## 30. 游戏入口与主控 {: #system-30 }

<details class="mech-tree-system" open>
<summary><span class="mech-tree-kind">系统</span><strong>游戏入口与主控</strong><small>1 条脚本</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-category" open>
<summary><span class="mech-tree-kind">分类</span><strong>启动入口</strong><small>1 条</small></summary>
<div class="mech-tree-body">
<details class="mech-tree-subcategory" open>
<summary><span class="mech-tree-kind">子分类</span><strong>主循环</strong><small>1 条</small></summary>
<ul class="mech-tree-pages">
<li><span class="mech-tree-leaf">脚本</span><a href="Main.md">main.gd</a><small>main.gd.txt</small></li>
</ul>
</details>
</div>
</details>
</div>
</details>
