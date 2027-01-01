#!/usr/bin/env python3
"""Build the decompiled-script catalog and mechanism tree.

The generated outputs are checked into the repository so the GitHub Pages
build does not need the local decompiled game directory:

- Tools/ScriptCatalog.json
- docs/Mechanics.md
- docs/<ScriptPage>.md (one stub per decompiled script)
"""

from __future__ import annotations

import argparse
import json
import re
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = Path(r"D:\Workspace\ArmorCreation\awa.sprocket\out\decompiled_0811")
GAME_VERSION = "0.81.1"


def camel_page_name(rel_path: str) -> str:
    stem = rel_path[:-len(".gd.txt")] if rel_path.endswith(".gd.txt") else rel_path
    words = [w for w in re.split(r"[^A-Za-z0-9]+", stem) if w]
    return "".join(word[:1].upper() + word[1:] for word in words)


# Each rule is (source module, system, category, subcategory, [stems]).
# Stems are relative to the module directory, without the .gd.txt suffix.
RULES = [
    # ------------------------------------------------------------------ root
    ("", "游戏入口与主控", "启动入口", "主循环", ["main"]),

    # ------------------------------------------------------------------ arsenal
    ("arsenal", "军械库与枪械工坊", "枪械设计与装配", "枪械工作台", [
        "gun_studio", "gun_workshop", "gun_product", "gun_preview",
        "gun_component_art", "gun_component_catalog",
    ]),
    ("arsenal", "军械库与枪械工坊", "供弹与枪管工具", "供弹工作台", [
        "feed_bench", "feed_library", "feed_studio",
    ]),
    ("arsenal", "军械库与枪械工坊", "供弹与枪管工具", "枪管与部件", [
        "bore_demo", "bore_tools", "component_art", "component_catalog", "library",
    ]),
    ("arsenal", "军械库与枪械工坊", "展示与试射", "产品与规格", [
        "preview", "product", "screen", "spec_sheet", "trial", "visual", "workshop",
    ]),

    # ------------------------------------------------------------------ assets / tools
    ("assets", "资源与开发工具", "资源数据", "乘员套件", ["crew/kit/contacts"]),
    ("tools", "资源与开发工具", "开发工具", "目录生成", ["catalog_710"]),

    # ------------------------------------------------------------------ audio
    ("audio", "音频与语音", "载具与战斗音频", "引擎与车辆循环", [
        "engine_audio", "vehicle_loops",
    ]),
    ("audio", "音频与语音", "载具与战斗音频", "枪炮与战斗音效", [
        "shot_layers", "shot_space", "smoke_audio", "report_bank", "sound_bank",
        "range_audio", "game_audio",
    ]),
    ("audio", "音频与语音", "乘员语音", "通用与英语乘员", [
        "crew_languages", "crew_voice",
    ]),
    ("audio", "音频与语音", "乘员语音", "日语语音", [
        "ja_crew_director", "ja_voice_bank", "ja_voice_catalog",
    ]),
    ("audio", "音频与语音", "乘员语音", "俄语语音", ["russian_crew"]),

    # ------------------------------------------------------------------ aviation
    ("aviation", "航空系统", "飞行控制与仪表", "飞行控制", [
        "aero", "flight", "flight_sim", "smart_assist", "air_condition",
    ]),
    ("aviation", "航空系统", "飞行控制与仪表", "仪表与遥测", [
        "flight_hud", "telemetry",
    ]),
    ("aviation", "航空系统", "机体结构与动力", "气动结构", [
        "airframe", "structure",
    ]),
    ("aviation", "航空系统", "机体结构与动力", "动力与旋翼", [
        "engine_fit", "powerplant", "rotor_rig", "blade_exposure", "downwash",
        "wake_pool", "deck", "mirror_ops",
    ]),
    ("aviation", "航空系统", "挂载与武器", "挂载管理", [
        "air_contact", "air_loadout", "air_mount", "air_stores", "store_art", "store_hud",
    ]),
    ("aviation", "航空系统", "挂载与武器", "武器与视觉", [
        "air_damage", "air_sight", "flare_effect", "rocket_trail",
    ]),
    ("aviation", "航空系统", "航空工坊与试验", "模型与检查", [
        "air_model", "air_inspector", "test_runner",
    ]),
    ("aviation", "航空系统", "航空工坊与试验", "机库与工坊", [
        "warehouse", "workshop",
    ]),

    # ------------------------------------------------------------------ battle
    ("battle", "战斗与战术", "战术 AI 与指挥", "指挥与决策", [
        "ai_capabilities", "ai_command", "ai_positions", "ai_progress",
        "team_command", "tactics", "formation",
    ]),
    ("battle", "战斗与战术", "战术 AI 与指挥", "感知与火力控制", [
        "ai_fire_control", "perception", "sector_search", "tank_ai", "radio_link",
    ]),
    ("battle", "战斗与战术", "战术 AI 与指挥", "检查器", ["ai_inspector"]),
    ("battle", "战斗与战术", "遭遇战与部署", "战斗定义", [
        "custom_battle", "custom_plan", "encounter", "encounter_rules",
        "quality_scenario", "deployment",
    ]),
    ("battle", "战斗与战术", "遭遇战与部署", "乘员安全与指令", [
        "crew_safety", "order_map",
    ]),
    ("battle", "战斗与战术", "战斗界面与记录", "界面与反馈", [
        "battle_ui", "encounter_hud", "hit_confirmation", "target_highlight",
    ]),
    ("battle", "战斗与战术", "战斗界面与记录", "记录与观察", [
        "mission_record", "offline_observer",
    ]),

    # ------------------------------------------------------------------ career
    ("career", "生涯与企业经营", "企业治理", "公司架构与规则", [
        "company", "operating_rules", "growth_rules", "assessment", "evaluation",
        "operations_ui", "terminal", "activity_pages", "visuals", "storage",
    ]),
    ("career", "生涯与企业经营", "企业治理", "人力与岗位", ["workforce"]),
    ("career", "生涯与企业经营", "研发与产业", "科技研发", [
        "research_catalog", "research_equipment", "research_graph", "research_screen",
        "model_research", "development", "catalog", "industry_catalog", "showcases",
    ]),
    ("career", "生涯与企业经营", "研发与产业", "采购与市场", [
        "aps_procurement", "autocannon_procurement", "guided_procurement",
        "modular_procurement", "suspension_procurement", "public_market",
        "industry_market", "armaments",
    ]),
    ("career", "生涯与企业经营", "生产与经营", "工厂与工单", [
        "factory", "workshop_order", "works",
    ]),
    ("career", "生涯与企业经营", "生产与经营", "试验与竞赛", [
        "trial", "tournaments", "tournament_bracket", "reward_view",
    ]),

    # ------------------------------------------------------------------ expo
    ("expo", "展会与展示空间", "展会运行", "展示与交换", [
        "display", "exchange", "visit",
    ]),
    ("expo", "展会与展示空间", "展会运行", "展会驱动", [
        "driver", "geometry", "session",
    ]),

    # ------------------------------------------------------------------ garage
    ("garage", "载具设计工作台", "编辑框架与部件库", "编辑器框架", [
        "editor", "edit_parts", "geometry_selection", "form_scroll", "detail_drawer",
        "related", "window_tools", "sample_picker", "hull_picker", "part_catalog",
        "part_gizmo", "part_snap", "design_library",
    ]),
    ("garage", "载具设计工作台", "编辑框架与部件库", "部件面板", [
        "attachment_panel", "chassis_actions", "chassis_panel", "lift_controls",
        "lift_mechanism", "work_lamps",
    ]),
    ("garage", "载具设计工作台", "载具结构与防护表单", "车体结构", [
        "additional_structure_form", "aperture_form", "cockpit_form", "profile_view",
        "plate_outline_edit", "ring_editor",
    ]),
    ("garage", "载具设计工作台", "载具结构与防护表单", "装甲与防护", [
        "armor_section", "composite_form", "modular_armor_form", "protection_form",
        "protection_layout", "reactive_form", "reactive_layout", "aps_form",
    ]),
    ("garage", "载具设计工作台", "武器与供弹表单", "武器与炮塔", [
        "autocannon_form", "feed_form", "guided_ammo_form", "guided_armory",
        "guided_form", "gun_preview", "turret_fittings_form",
    ]),
    ("garage", "载具设计工作台", "武器与供弹表单", "烟幕与抛壳", [
        "smoke_form", "ejection_form",
    ]),
    ("garage", "载具设计工作台", "动力行走与热控表单", "动力传动", [
        "power_form", "transmission_form", "road_form", "road_diagram", "running_form",
    ]),
    ("garage", "载具设计工作台", "动力行走与热控表单", "悬挂履带", [
        "suspension_form", "track_wheel_form",
    ]),
    ("garage", "载具设计工作台", "动力行走与热控表单", "散热热管理", [
        "thermal_form", "thermal_view",
    ]),
    ("garage", "载具设计工作台", "乘员内饰与外观表单", "乘员与内饰", [
        "crew_preview", "interior_display", "interior_geometry", "interior_tools",
        "interior_view",
    ]),
    ("garage", "载具设计工作台", "乘员内饰与外观表单", "外观与灯光", [
        "decoration_form", "lighting_form", "livery_form",
    ]),
    ("garage", "工程分析与 Pro 建模", "工程分析", "工程分析工具", [
        "engineering_analysis", "engineering_analysis_mode", "engineering_layers",
        "engineering_plan", "engineering_tools", "transmission_trial",
    ]),
    ("garage", "工程分析与 Pro 建模", "工程分析", "部件转换", [
        "oscillating_converter", "oscillating_panel",
    ]),
    ("garage", "工程分析与 Pro 建模", "Pro 建模", "建模操作", [
        "pro/constraints", "pro/modeling", "pro/structures", "pro/surface",
    ]),
    ("garage", "工程分析与 Pro 建模", "Pro 建模", "选择与历史", [
        "pro/history", "pro/reference", "pro/selection",
    ]),
    ("garage", "工程分析与 Pro 建模", "Pro 建模", "读取与视图", [
        "pro/depth_buffer", "pro/static_reader", "pro/view", "pro/workspace",
    ]),
    ("garage", "蓝图分享与工坊仓储", "蓝图分享", "分享文件", [
        "share_blueprint", "share_center", "share_files",
    ]),
    ("garage", "蓝图分享与工坊仓储", "蓝图分享", "分享卡片与缩略图", [
        "share_card", "share_png", "thumbnail",
    ]),
    ("garage", "蓝图分享与工坊仓储", "工坊仓储与恢复", "工坊存储", [
        "warehouse", "workshop_space",
    ]),
    ("garage", "蓝图分享与工坊仓储", "工坊仓储与恢复", "工坊恢复", [
        "workshop_recovery",
    ]),
    ("garage", "展会与展示空间", "军械展厅", "展厅装配与布局", [
        "forge/assembly", "forge/bay", "forge/layout", "forge/rig", "forge/exhibit",
        "forge/refit", "forge/director",
    ]),
    ("garage", "展会与展示空间", "军械展厅", "展厅演出与导播", [
        "forge/boarding", "forge/sound", "forge/studio", "forge/writer",
    ]),
    ("garage", "展会与展示空间", "展示与整备空间", "展厅与整备", [
        "industrial_hall", "service_bay",
    ]),

    # ------------------------------------------------------------------ hangar
    ("hangar", "展会与展示空间", "展示与整备空间", "机库界面", [
        "hangar_hall", "hangar_screen",
    ]),

    # ------------------------------------------------------------------ maps
    ("maps", "世界地图与场景", "地图框架与路网", "战场与路网", [
        "battlefield", "road_graph",
    ]),
    ("maps", "世界地图与场景", "地图框架与路网", "试验地图工具", [
        "trials/battle", "trials/console", "trials/grounds", "trials/instruments",
        "trials/works",
    ]),
    ("maps", "世界地图与场景", "区域地图", "边境城镇", [
        "border_town/border_town", "border_town/minimap",
    ]),
    ("maps", "世界地图与场景", "区域地图", "灰湾街区", [
        "greybay_district/greybay_district",
    ]),
    ("maps", "世界地图与场景", "区域地图", "军用机场", [
        "military_airbase/military_airbase", "military_airbase/airbase_assets",
    ]),
    ("maps", "世界地图与场景", "区域地图", "试验场", [
        "proving_ground/proving_ground",
    ]),
    ("maps", "世界地图与场景", "区域地图", "破碎前线", [
        "shattered_frontline/shattered_frontline",
    ]),
    ("maps", "世界地图与场景", "区域地图", "冬季林地", [
        "winter_woodland/winter_woodland", "winter_woodland/mesh_builder",
        "winter_woodland/village_art", "winter_woodland/woodland_art",
    ]),
    ("maps", "世界地图与场景", "区域地图", "展会建筑", ["expo/architecture"]),

    # ------------------------------------------------------------------ mods
    ("mods", "模组与数据扩展", "模组包与契约", "包格式", [
        "bundle", "package", "contract",
    ]),
    ("mods", "模组与数据扩展", "模组运行时", "运行时与目录", [
        "runtime", "manager", "catalog", "db", "devices", "start",
    ]),
    ("mods", "模组与数据扩展", "模组运行时", "存档兼容", ["saves"]),
    ("mods", "模组与数据扩展", "模组战场与模板", "模组战场", ["battlefield"]),
    ("mods", "模组与数据扩展", "模组战场与模板", "模板", ["templates"]),

    # ------------------------------------------------------------------ naval
    ("naval", "舰船与港口", "舰船设计", "总体设计", [
        "design", "geometry", "plate_structure", "hull_gizmo", "marine_art",
        "marine_system", "marine_drive", "physics",
    ]),
    ("naval", "舰船与港口", "舰船设计", "内部空间", [
        "interior_art", "interior_space", "walkthrough", "inspection_shell", "archive",
    ]),
    ("naval", "舰船与港口", "港口与海域", "港口地图", [
        "harbor", "harbor_map", "ocean",
    ]),
    ("naval", "舰船与港口", "港口与海域", "试航与表现", [
        "shipyard", "shipyard_ui", "shipyard_trial_hud", "wake_fx", "audio",
    ]),

    # ------------------------------------------------------------------ network
    ("network", "网络与联机", "发现与目录", "服务器发现", [
        "discovery", "directory_endpoint", "room_directory",
    ]),
    ("network", "网络与联机", "协议与传输", "协议与内容签名", [
        "protocol", "content_signature", "session",
    ]),
    ("network", "网络与联机", "协议与传输", "传输与队列", [
        "transport", "packet_queue", "udp_relay",
    ]),
    ("network", "网络与联机", "大厅与对战", "大厅与聊天", ["lobby", "chat"]),
    ("network", "网络与联机", "大厅与对战", "同步与观战", [
        "battle", "battle_recovery", "vehicle_replica", "observer_hud",
    ]),

    # ------------------------------------------------------------------ optimization
    ("optimization", "性能优化", "预算与追踪", "战斗预算", [
        "battle_budget", "opt_config",
    ]),
    ("optimization", "性能优化", "预算与追踪", "运行诊断", [
        "runtime_trace", "tick_profile", "physics_backend_check",
    ]),
    ("optimization", "性能优化", "批处理作业", "命中计算", ["impact_jobs"]),
    ("optimization", "性能优化", "批处理作业", "齐射计算", ["volley_jobs"]),

    # ------------------------------------------------------------------ personnel
    ("personnel", "营区与人员生活", "营区日常", "营区总控与日程", [
        "camp", "camp_clock", "camp_schedule", "calendar", "camp_pages", "camp_records",
    ]),
    ("personnel", "营区与人员生活", "营区日常", "营区场景与角色", [
        "camp_dialogue", "camp_dorm", "camp_gallery", "camp_ground", "camp_life",
        "camp_portraits", "yard", "ground_motion", "walk_controls", "service_art",
        "service_motion",
    ]),
    ("personnel", "营区与人员生活", "人员外观与工坊", "服装与试衣", [
        "atelier", "wardrobe", "fitting_room", "outfit", "fabric",
    ]),
    ("personnel", "营区与人员生活", "人员外观与工坊", "造型与表演", [
        "hair_rig", "proportions", "pose_book", "expression", "secondary_motion",
        "attachment_rig", "performance", "showroom", "studio",
    ]),
    ("personnel", "营区与人员生活", "人员外观与工坊", "纪念与铭文", [
        "keepsake", "inscription",
    ]),
    ("personnel", "乘员装备与野战", "乘员管理与装备", "人员名册", [
        "roster", "crew_ui", "menu_crew", "voice_panel",
    ]),
    ("personnel", "乘员装备与野战", "乘员管理与装备", "装备与装具", [
        "loadout", "equipment_panel", "protection", "preparation", "issue",
        "vehicle_orders",
    ]),
    ("personnel", "乘员装备与野战", "乘员管理与装备", "出击与通信", [
        "sortie", "boarding", "comms_rehearsal", "tactical_clips",
    ]),
    ("personnel", "乘员装备与野战", "野战与医疗", "野战行动", [
        "field", "field_body", "field_hud", "field_motion", "field_route",
    ]),
    ("personnel", "乘员装备与野战", "野战与医疗", "医疗照护", [
        "medicine", "ward",
    ]),

    # ------------------------------------------------------------------ range
    ("range", "试验场与测试设备", "靶场与训练", "靶场设施", [
        "range", "base_facilities",
    ]),
    ("range", "试验场与测试设备", "靶场与训练", "驾驶训练", [
        "driving_course", "travel_ground",
    ]),
    ("range", "试验场与测试设备", "靶场与训练", "空地训练", [
        "air_practice", "deployment_map",
    ]),
    ("range", "试验场与测试设备", "靶场与训练", "观瞄与仪器", [
        "artillery_sight", "sight_display", "sight_reticle", "thermal_sight",
        "terminal_style",
    ]),
    ("range", "试验场与测试设备", "试验与诊断", "装甲试验", [
        "armor_lab", "reactive_analysis", "xray_material",
    ]),
    ("range", "试验场与测试设备", "试验与诊断", "状态与损伤", [
        "condition_map", "damage_view", "vehicle_physics_debug", "replay_proxy",
    ]),
    ("range", "试验场与测试设备", "驾驶与观察设备", "面板与视角", [
        "commander_fpv", "driver_panel", "fleet_panel", "orbit_camera",
    ]),

    ("range", "天气、气候与植被", "气候系统", "气候模型", [
        "climate/cover", "climate/deposition", "climate/light",
        "climate/precipitation", "climate/sequence", "climate/storm", "climate/library",
    ]),
    ("range", "天气、气候与植被", "气候系统", "天气与气候面板", [
        "climate/panel", "field_weather",
    ]),
    ("range", "天气、气候与植被", "地表与植被", "地貌与地平线", [
        "landscape", "horizon",
    ]),
    ("range", "天气、气候与植被", "地表与植被", "植被", [
        "vegetation/blades", "vegetation/imprints", "vegetation/meadow",
        "vegetation/timber_fx", "vegetation/woodland",
    ]),
    ("range", "音频与语音", "环境音频", "雨声音频", ["rain_audio"]),

    ("range", "战斗特效与弹道表现", "弹道与抛射", "抛射与散射", [
        "projectile", "scatter_rays",
    ]),
    ("range", "战斗特效与弹道表现", "弹道与抛射", "弹着与弹坑", [
        "impact_anchor", "impact_emitters", "impact_marks", "impact_surface", "crater_field",
    ]),
    ("range", "战斗特效与弹道表现", "烟尘与火焰", "烟尘与排气", [
        "exhaust_stream", "smoke_field", "smoke_round", "weapon_smoke_manager",
    ]),
    ("range", "战斗特效与弹道表现", "烟尘与火焰", "火焰与爆炸", [
        "fire_effect", "blast_column", "reactive_fx", "battle_effects",
    ]),
    ("range", "战斗特效与弹道表现", "反馈与资源", "反馈与镜头", [
        "gun_feedback", "track_feedback", "hit_cam",
    ]),
    ("range", "战斗特效与弹道表现", "反馈与资源", "特效资源管理", [
        "effect_mesh_pool", "fx_budget", "fx_puffs",
    ]),

    # ------------------------------------------------------------------ ui
    ("ui", "界面与平台", "战斗 HUD 与仪表", "HUD 组件", [
        "autonomy_hud", "crew_status_panel", "crew_subtitle", "hit_feedback",
        "combat_layout", "combat_layout_screen", "direction_pad", "stick", "touch_action",
    ]),
    ("ui", "界面与平台", "战斗 HUD 与仪表", "桌面 HUD", [
        "desktop_controls", "desktop/battle_hud", "desktop/field_instruments", "desktop/visor_hud",
    ]),
    ("ui", "界面与平台", "战斗 HUD 与仪表", "移动 HUD", [
        "mobile_chrome", "mobile_instruments", "mobile_touch_face", "touch_menu_sheet",
    ]),
    ("ui", "界面与平台", "菜单与流程界面", "主菜单与启动", [
        "main_menu", "desktop/main_menu", "startup_intro", "loading_screen",
        "map_selection", "menu_target", "release_access",
    ]),
    ("ui", "界面与平台", "菜单与流程界面", "设置与偏好", [
        "settings_screen", "preferences", "graphics_quality", "quality_check",
        "quality_policy", "device_capabilities",
    ]),
    ("ui", "界面与平台", "主题、皮肤与平台", "主题与皮肤", [
        "skin", "desktop/chrome", "desktop/industrial_theme", "desktop/workshop_desk",
        "desktop/workshop_theme",
    ]),
    ("ui", "界面与平台", "主题、皮肤与平台", "平台兼容", [
        "android_compat", "windows_renderer",
    ]),

    # ------------------------------------------------------------------ vehicle: armor
    ("vehicle", "装甲与防护", "装甲材料与结构", "装甲板与材料", [
        "armor_plate", "armor_materials", "external_armor", "long_skirt",
        "composite_armor", "modular_armor", "modular_library", "structural_armor",
    ]),
    ("vehicle", "装甲与防护", "装甲材料与结构", "碰撞与磨损", [
        "armor_collision", "armor_wear", "protection_clearance",
    ]),
    ("vehicle", "装甲与防护", "反应装甲", "反应装甲组件", [
        "reactive_armor", "reactive_art", "reactive_chevron", "reactive_damage",
        "reactive_mounts",
    ]),
    ("vehicle", "装甲与防护", "主动防护系统", "APS 目录与系统", [
        "aps_catalog", "aps_system",
    ]),

    # ------------------------------------------------------------------ vehicle: hull / structure
    ("vehicle", "车体结构、模型与附件", "结构与装配", "附加结构", [
        "additional_structure", "free_structure", "structure_operations",
    ]),
    ("vehicle", "车体结构、模型与附件", "结构与装配", "附件树与吸附", [
        "attachment_tree", "attachment_snap", "attachment_migration", "mounts",
    ]),
    ("vehicle", "车体结构、模型与附件", "结构与装配", "总体设计", [
        "design", "hull_profile",
    ]),
    ("vehicle", "车体结构、模型与附件", "外部附件与装饰", "附件与装饰", [
        "accessory_art", "accessory_parts", "decoration_art", "decoration_catalog",
        "hatch_art", "hatch_clearance", "hatch_layout", "mirror_audit",
    ]),
    ("vehicle", "车体结构、模型与附件", "外观与内部", "涂装", [
        "livery_art", "livery_catalog",
    ]),
    ("vehicle", "车体结构、模型与附件", "外观与内部", "车内布置", [
        "interior_art", "interior_layout",
    ]),
    ("vehicle", "车体结构、模型与附件", "模型与资源", "模型与几何", [
        "model", "geometry", "mesh_geometry", "compiler", "pro_topology", "pro_validation",
    ]),
    ("vehicle", "车体结构、模型与附件", "模型与资源", "资源与批次", [
        "resource_store", "blueprint_cache", "sample_catalog", "visual_batches", "battle_lod",
    ]),

    # ------------------------------------------------------------------ vehicle: weapons
    ("vehicle", "武器、火控与供弹", "主炮与炮塔", "炮塔与炮盾", [
        "cast_turret", "mantlet", "oscillating_turret", "oscillating_art",
        "oscillating_clearance", "gun_assets", "gun_model", "gun_clearance",
        "turret_fittings", "turret_fitting_art", "weapon_layout", "autoloader_model",
    ]),
    ("vehicle", "武器、火控与供弹", "主炮与炮塔", "炮膛与炮管", [
        "bore/art", "bore/clearance", "bore/contact", "bore/cycle", "bore/tube", "bore/turned",
    ]),
    ("vehicle", "武器、火控与供弹", "自动炮与机枪", "自动炮", [
        "autocannon", "autocannon_belt", "autocannon_exterior", "autocannon_hardware",
        "autocannon_model", "autocannon_supply",
    ]),
    ("vehicle", "武器、火控与供弹", "自动炮与机枪", "机枪", [
        "machine_gun", "machine_gun_model", "heavy_mg_art",
    ]),
    ("vehicle", "武器、火控与供弹", "供弹系统", "供弹机构", [
        "feed/art", "feed/carriage", "feed/cycle", "feed/damage", "feed/layout",
        "feed/ledger", "feed/motion", "feed/path", "feed/roof", "feed/stock",
    ]),
    ("vehicle", "武器、火控与供弹", "弹药与发射", "弹药与战斗部", [
        "ammunition", "warhead", "casing_manager", "shot_feedback",
    ]),
    ("vehicle", "武器、火控与供弹", "弹药与发射", "抛壳系统", [
        "ejection_catalog", "ejection_system",
    ]),
    ("vehicle", "武器、火控与供弹", "火控与观瞄", "火控与瞄具", [
        "fire_control", "sight_devices", "armament",
    ]),
    ("vehicle", "武器、火控与供弹", "火控与观瞄", "制导武器", [
        "guided_catalog", "guided_reference", "guided_visual",
    ]),
    ("vehicle", "武器、火控与供弹", "火控与观瞄", "烟幕释放", [
        "smoke_control", "smoke_launcher",
    ]),

    # ------------------------------------------------------------------ vehicle: powertrain / electrical
    ("vehicle", "动力、传动与电力", "动力总成", "发动机与排气", [
        "powertrain", "powertrain_art", "exhaust",
    ]),
    ("vehicle", "动力、传动与电力", "传动系统", "传动总装与方案", [
        "transmission/assembly", "transmission/plan", "transmission/graph",
        "transmission/runtime",
    ]),
    ("vehicle", "动力、传动与电力", "传动系统", "传动部件与适配", [
        "transmission/casting", "transmission/clearance", "transmission/fit",
        "transmission/kits", "transmission/parts", "transmission/stock",
    ]),
    ("vehicle", "动力、传动与电力", "车载电网", "电网与系统", [
        "electrical", "electrical_art", "electrical_catalog", "power/grid", "power/system",
    ]),
    ("vehicle", "动力、传动与电力", "车载电网", "电源与部件", [
        "power/apu", "power/art", "power/fit", "power/parts",
    ]),
    ("vehicle", "动力、传动与电力", "照明与信号", "灯光与照明", [
        "lighting_system", "lighting_catalog",
    ]),

    # ------------------------------------------------------------------ vehicle: running gear
    ("vehicle", "行走与悬挂", "车架与悬挂", "车架套件与挂点", [
        "chassis/kits", "chassis/mounts", "smart_chassis",
    ]),
    ("vehicle", "行走与悬挂", "车架与悬挂", "悬挂组件", [
        "suspension_art", "suspension_catalog",
    ]),
    ("vehicle", "行走与悬挂", "履带与车轮", "履带系统", [
        "track_groups", "track_profiles", "track_wheel_art", "track_wheel_catalog",
        "track_wheel_setup",
    ]),
    ("vehicle", "行走与悬挂", "履带与车轮", "车轮与布局", [
        "wheel_clearance", "wheel_layout",
    ]),
    ("vehicle", "行走与悬挂", "行驶与接地", "行驶运动", [
        "road_gear", "road_motion", "running_side", "ground_contact",
    ]),

    # ------------------------------------------------------------------ vehicle: thermal
    ("vehicle", "散热与热管理", "热网络与求解", "热网络与方案", [
        "thermal/network", "thermal/plan", "thermal/solver",
    ]),
    ("vehicle", "散热与热管理", "热系统硬件", "散热硬件", [
        "thermal/hardware", "thermal/parts", "thermal/louvers",
    ]),
    ("vehicle", "散热与热管理", "热系统控制", "通风与维护", [
        "thermal/auto_vent", "thermal/effects", "thermal/service", "thermal/vent_sampling",
    ]),

    # ------------------------------------------------------------------ vehicle: crew / interior
    ("vehicle", "乘员与车内系统", "车组管理", "乘员系统", [
        "crew_system", "crew_autonomy", "crew_change", "crew_life",
    ]),
    ("vehicle", "乘员与车内系统", "车组管理", "乘员空间与体格", [
        "crew_anatomy", "crew_rig", "crew_space",
    ]),
    ("vehicle", "乘员与车内系统", "驾驶舱", "座舱与车窗", [
        "cabin/cockpit", "cabin/aperture", "cabin/door", "cabin/windows",
        "cabin/window_art", "cabin/glass", "cabin/wiper", "cabin/reflection",
    ]),
    ("vehicle", "乘员与车内系统", "驾驶舱", "驾驶舱设备与布局", [
        "cabin/equipment", "cabin/format", "cabin/instruments", "cabin/layout",
        "cabin/driver_view",
    ]),
    ("vehicle", "乘员与车内系统", "车内安全与救护", "车内布置与急救", [
        "battle_interior", "extinguisher", "medkit",
    ]),

    # ------------------------------------------------------------------ vehicle: simulation / damage
    ("vehicle", "载具模拟、损伤与平衡", "综合模拟", "仿真与观察", [
        "simulation", "observation", "inspection_shell", "spawn_support",
    ]),
    ("vehicle", "载具模拟、损伤与平衡", "综合模拟", "性能与平衡", [
        "bvm_performance", "engineering_balance", "battle_rating", "battle_work",
    ]),
    ("vehicle", "载具模拟、损伤与平衡", "损伤系统", "损伤与爆炸", [
        "damage", "blast", "surface_history",
    ]),
]


CURATED = {
    "装甲与防护": [
        ("ArmorCompositePlate", "护甲、复合装甲与附加板", "`armor`、`composite`、`plate` 的字段、数值口径、选型与示例。"),
        ("ArmorBallistics", "装甲与弹道结算逻辑", "穿深预算、等效厚度、转正与跳弹、复合层路径、耐久磨损与反应装甲。"),
    ],
    "武器、火控与供弹": [
        ("WeaponFireControl", "武器、装填与火控逻辑", "炮族与口径倍径上限、弹种表与弹药缩放、装填与自动装填、火控与射击判定。"),
    ],
    "动力、传动与电力": [
        ("MobilityPowertrain", "动力、传动与机动逻辑", "动力配置与多机权重、变速箱与主减速比、牵引转向、悬挂与履带接地。"),
        ("ElectricalPowerSystem", "电力、蓄电池与辅助动力", "车载直流电网、蓄电池与转换器、发电/APU、负载优先级与降级。"),
    ],
    "散热与热管理": [
        ("CoolingThermalManagement", "散热、液冷回路与热管理", "发动机产热与冷却、换热芯体/风扇/水泵/管路/百叶、液冷回路与热平衡。"),
    ],
    "乘员与车内系统": [
        ("CrewStationsCasualtyCare", "乘员、车组与战伤救护", "乘员岗位、姿态工效、站位与效率、伤情失血、急救包、自救互救与换岗。"),
    ],
    "生涯与企业经营": [
        ("CareerResearchEconomy", "生涯、科技树与经济", "每日时段、企业等级、经营规则、科技树与型号研发费用、经济边界。"),
        ("ProductionContractsMarket", "生产、合同与市场经营", "样车登记、工厂产线与材料、工单、合同交付结算、公开市场与兵工供货。"),
        ("TrialsExposCompetitionsResearch", "试验、展会、竞赛与自主科研", "试车任务与记录、展会与设计评选、企业竞赛、自主科研与经营里程碑。"),
    ],
    "营区与人员生活": [
        ("WorkforceCampMedical", "员工、军营与医疗", "员工岗位与排班、聘任培训、营区时段与房间、伤情疗养与退役返聘。"),
    ],
    "世界地图与场景": [
        ("MapAuthoring", "地图与布局", "`map` 条目、布局 JSON、资源要求、坐标规则与排错。"),
    ],
    "音频与语音": [
        ("VisualsAudioLocale", "视觉、音频与本地内容", "`theme`、`audio`、`music`、`voice`、`crew_look`、`crew_head`、`livery` 与 LOCAL。"),
    ],
    "资源与开发工具": [
        ("AssetsAndResources", "资源与模型规范", "路径安全、图片、音频、glTF/GLB 限制、`assets_redirects` 与同步。"),
    ],
}


def load_entries(source: Path) -> list[dict]:
    lookup: dict[tuple[str, str], tuple[str, str, str]] = {}
    for module, system, category, subcategory, names in RULES:
        for name in names:
            key = (module, name)
            if key in lookup:
                raise RuntimeError(f"Duplicate classification rule: {module}/{name}")
            lookup[key] = (system, category, subcategory)

    files = sorted(
        p.relative_to(source).as_posix()
        for p in source.rglob("*.gd.txt")
        if p.is_file()
    )
    entries = []
    unmatched = []
    file_keys: set[tuple[str, str]] = set()
    for rel in files:
        if "/" in rel:
            module, rest = rel.split("/", 1)
        else:
            module, rest = "", rel
        stem = rest[:-len(".gd.txt")]
        file_keys.add((module, stem))
        rule = lookup.get((module, stem))
        if not rule:
            unmatched.append(rel)
            continue
        system, category, subcategory = rule
        entries.append({
            "source": rel,
            "stem": stem,
            "page": camel_page_name(rel),
            "title": rel[:-len(".txt")],
            "system": system,
            "category": category,
            "subcategory": subcategory,
        })
    if unmatched:
        detail = "\n".join(f"  {p}" for p in unmatched)
        raise RuntimeError(f"Unclassified decompiled scripts ({len(unmatched)}):\n{detail}")

    stale = sorted(set(lookup) - file_keys)
    if stale:
        detail = "\n".join(f"  {m}/{n}" for m, n in stale)
        raise RuntimeError(f"Rules reference missing scripts ({len(stale)}):\n{detail}")

    pages: dict[str, str] = {}
    for entry in entries:
        page = entry["page"]
        if page in pages:
            raise RuntimeError(f"Page name collision: {page} ({pages[page]} vs {entry['source']})")
        pages[page] = entry["source"]
    return entries


def source_facts(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    extends = None
    class_name = None
    funcs = 0
    preloads: list[str] = []
    for line in lines:
        stripped = line.strip()
        if extends is None:
            m = re.match(r"^extends\s+([\w./]+)", stripped)
            if m:
                extends = m.group(1)
        if class_name is None:
            m = re.match(r"^class_name\s+(\w+)", stripped)
            if m:
                class_name = m.group(1)
        if line.startswith("func ") or line.startswith("static func "):
            funcs += 1
        for target in re.findall(r'preload\s*\(\s*"res://([^"]+)"\s*\)', line):
            if target not in preloads:
                preloads.append(target)
    return {
        "lines": len(lines),
        "extends": extends,
        "class_name": class_name,
        "funcs": funcs,
        "preloads": preloads,
    }


def script_keywords(entry: dict) -> list[str]:
    """Build a compact, searchable keyword list for one decompiled script page."""
    source = entry["source"]
    stem = entry["stem"]
    basename = stem.rsplit("/", 1)[-1]
    tokens = [part for part in re.split(r"[^A-Za-z0-9]+", stem) if part]
    keywords = [
        source,
        entry["title"],
        stem,
        basename,
        stem.replace("/", " ").replace("_", " "),
        basename.replace("_", " "),
        entry["system"],
        entry["category"],
        entry["subcategory"],
    ]
    keywords.extend(tokens)
    facts = entry.get("facts", {})
    if facts.get("extends"):
        keywords.append(facts["extends"])
    if facts.get("class_name"):
        keywords.append(facts["class_name"])
    for target in facts.get("preloads", []):
        target_stem = target.rsplit("/", 1)[-1]
        if target_stem.endswith(".gd"):
            target_stem = target_stem[:-3]
        if target_stem:
            keywords.append(target_stem)
    result: list[str] = []
    seen: set[str] = set()
    for word in keywords:
        word = str(word).strip()
        key = word.lower()
        if word and key not in seen:
            seen.add(key)
            result.append(word)
    return result


def render_stub(entry: dict, facts: dict) -> str:
    lines = [
        f"# {entry['title']}",
        "",
        f"> 反编译脚本条目（游戏 {GAME_VERSION}），正文待写。",
        "",
        f"- 源路径：`{entry['source']}`",
        f"- 系统：{entry['system']}",
        f"- 分类：{entry['category']}",
        f"- 子分类：{entry['subcategory']}",
    ]
    if facts.get("extends"):
        lines.append(f"- 继承：`{facts['extends']}`")
    if facts.get("class_name"):
        lines.append(f"- 类名：`{facts['class_name']}`")
    lines.append(f"- 规模：{facts['lines']} 行 · {facts['funcs']} 个函数")
    if facts.get("preloads"):
        lines.append(f"- 预载脚本：{len(facts['preloads'])} 个")
    lines.extend([
        "",
        "本页是由 `Tools/BuildScriptCatalog.py` 自动生成的反编译脚本空壳条目；源码为反编译伪代码，仅供检索字段、常量和调用关系，不保证可直接编译。后续补齐规则说明、字段表与调用链时请直接在本页正文中补充。",
        "",
        "返回：[机制界面](Mechanics.md)",
        "",
    ])
    return "\n".join(lines)


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


SYSTEM_ORDER = [
    "军械库与枪械工坊",
    "装甲与防护",
    "车体结构、模型与附件",
    "武器、火控与供弹",
    "动力、传动与电力",
    "行走与悬挂",
    "散热与热管理",
    "乘员与车内系统",
    "载具模拟、损伤与平衡",
    "载具设计工作台",
    "工程分析与 Pro 建模",
    "蓝图分享与工坊仓储",
    "航空系统",
    "舰船与港口",
    "战斗与战术",
    "试验场与测试设备",
    "天气、气候与植被",
    "战斗特效与弹道表现",
    "世界地图与场景",
    "生涯与企业经营",
    "营区与人员生活",
    "乘员装备与野战",
    "展会与展示空间",
    "音频与语音",
    "界面与平台",
    "网络与联机",
    "模组与数据扩展",
    "性能优化",
    "资源与开发工具",
    "游戏入口与主控",
]


def ordered_tree(entries: list[dict]):
    """Group entries in the fixed RULES order (system -> category -> subcategory)."""
    tree: "OrderedDict[str, OrderedDict[str, OrderedDict[str, list[dict]]]]" = OrderedDict()
    rank = {name: index for index, name in enumerate(SYSTEM_ORDER)}
    ordered_rules = sorted(
        enumerate(RULES),
        key=lambda pair: (rank.get(pair[1][1], len(SYSTEM_ORDER)), pair[0]),
    )
    for _index, (_module, system, category, subcategory, _names) in ordered_rules:
        tree.setdefault(system, OrderedDict()).setdefault(category, OrderedDict()).setdefault(subcategory, [])
    for entry in entries:
        tree[entry["system"]][entry["category"]][entry["subcategory"]].append(entry)
    return tree


def render_mechanics(entries: list[dict]) -> str:
    systems = ordered_tree(entries)
    ordered_systems = list(systems.keys())

    total_curated = sum(len(v) for v in CURATED.values())
    lines = [
        "# 机制界面",
        "",
        f"本页是《装甲工程师》（ArmorCreation，简称 AC）机制与反编译脚本条目的树状总览，对应游戏 `{GAME_VERSION}`。全部条目按**系统 → 分类 → 子分类 → 条目**聚合：专题机制文档保留在对应系统下，游戏当前反编译出的每个 `*.gd` 脚本都单列为条目并链接到独立页面（允许正文待写）。",
        "",
        f"- 当前共 **{len(ordered_systems)} 个系统**、**{len(entries)} 个反编译脚本条目**、**{total_curated} 篇专题机制文档**。",
        "- 脚本条目页只记录源路径、继承关系、规模等自动提取信息，正文等待后续补充；未发现强关联的脚本仍保留独立页面，不强行合并为同一篇。",
        "- 字段、默认值与校验限制查[条目类型与字段速查](ReferenceFields.md)；模组制作流程见[文档目录](Directory.md)；AI Agent 入口见 [AI Agent 界面](AgentSupport.md)。",
        "",
        "## 系统速查",
        "",
    ]
    for index, system in enumerate(ordered_systems, 1):
        category_count = len(systems[system])
        script_count = sum(len(items) for cats in systems[system].values() for items in cats.values())
        curated_count = len(CURATED.get(system, []))
        suffix = f"{script_count} 条脚本"
        if curated_count:
            suffix += f" · {curated_count} 篇专题"
        lines.append(f"- [{index}. {system}](#system-{index})（{suffix}）")
    lines.append("")

    for index, system in enumerate(ordered_systems, 1):
        scripts = sum(len(items) for cats in systems[system].values() for items in cats.values())
        curated = CURATED.get(system, [])
        meta = f"{scripts} 条脚本" + (f" · {len(curated)} 篇专题" if curated else "")
        lines.extend([
            f"## {index}. {system} {{: #system-{index} }}",
            "",
            '<details class="mech-tree-system" open>',
            f'<summary><span class="mech-tree-kind">系统</span><strong>{esc(system)}</strong><small>{meta}</small></summary>',
            '<div class="mech-tree-body">',
        ])
        if curated:
            lines.append('<ul class="mech-tree-pages mech-tree-curated">')
            for doc, title, desc in curated:
                lines.append(
                    f'<li><span class="mech-tree-leaf">专题</span>'
                    f'<a href="{doc}.md">{esc(title)}</a>'
                    f'<small>{esc(desc)}</small></li>'
                )
            lines.append("</ul>")
        for category, subcats in systems[system].items():
            cat_count = sum(len(items) for items in subcats.values())
            lines.extend([
                '<details class="mech-tree-category" open>',
                f'<summary><span class="mech-tree-kind">分类</span><strong>{esc(category)}</strong><small>{cat_count} 条</small></summary>',
                '<div class="mech-tree-body">',
            ])
            for subcategory, items in subcats.items():
                lines.extend([
                    '<details class="mech-tree-subcategory" open>',
                    f'<summary><span class="mech-tree-kind">子分类</span><strong>{esc(subcategory)}</strong><small>{len(items)} 条</small></summary>',
                    '<ul class="mech-tree-pages">',
                ])
                for entry in items:
                    lines.append(
                        f'<li><span class="mech-tree-leaf">脚本</span>'
                        f'<a href="{entry["page"]}.md">{esc(entry["title"])}</a>'
                        f'<small>{esc(entry["source"])}</small></li>'
                    )
                lines.extend(["</ul>", "</details>"])
            lines.extend(["</div>", "</details>"])
        lines.extend(["</div>", "</details>", ""])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--clean", action="store_true", help="remove stale generated script pages first")
    args = parser.parse_args()

    if not args.source.exists():
        raise SystemExit(f"Decompiled directory not found: {args.source}")

    entries = load_entries(args.source)
    for entry in entries:
        entry["facts"] = source_facts(args.source / entry["source"])
        entry["keywords"] = script_keywords(entry)

    tree = ordered_tree(entries)
    systems_summary = []
    for system, categories in tree.items():
        cat_summary = []
        for category, subcats in categories.items():
            cat_summary.append({
                "category": category,
                "subcategories": [
                    {"subcategory": sub, "pages": [e["page"] for e in items]}
                    for sub, items in subcats.items()
                ],
            })
        systems_summary.append({
            "system": system,
            "count": sum(len(items) for cats in categories.values() for items in cats.values()),
            "categories": cat_summary,
        })
    manifest = {
        "game_version": GAME_VERSION,
        "source": str(args.source),
        "count": len(entries),
        "systems": systems_summary,
        "entries": entries,
    }

    docs = ROOT / "docs"
    generated_pages = {entry["page"] for entry in entries}
    if args.clean:
        for old in docs.glob("*.md"):
            if old.stem in generated_pages and old.name not in {
                "Mechanics.md", "Directory.md",
            }:
                # Only remove pages whose body carries the generated marker.
                text = old.read_text(encoding="utf-8", errors="replace")
                if "本页是由 `Tools/BuildScriptCatalog.py` 自动生成的反编译脚本空壳条目" in text:
                    old.unlink()

    for entry in entries:
        (docs / f"{entry['page']}.md").write_text(
            render_stub(entry, entry["facts"]), encoding="utf-8", newline="\n"
        )
    (docs / "Mechanics.md").write_text(render_mechanics(entries), encoding="utf-8", newline="\n")
    (ROOT / "Tools" / "ScriptCatalog.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Classified {len(entries)} decompiled scripts across {len(tree)} systems.")
    print(f"Wrote {len(entries)} stub pages, docs/Mechanics.md and Tools/ScriptCatalog.json")


if __name__ == "__main__":
    main()
