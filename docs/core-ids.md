# 原版 core id 速查

`core:` 前缀表示游戏原版条目。新增条目不能占用 `core:` 命名空间；要改原版条目，使用 `patch` 或 `replace`。

完整 id 列表可在游戏 **MOD 管理器 → 开发者** 面板查看。

## 护甲 armor

`core:rolled`、`core:hard`、`core:cast`、`core:ceramic`、`core:fiber`、`core:aluminum`、`core:elastic`、`core:air`

`core:` 后也可以省略前缀引用核心护甲 id，例如 `composite.layers[].material` 直接写 `rolled`、`ceramic`。

## 机枪 machine_gun

`core:mg_0` … `core:mg_6`，依次为 MG42、MG34、M2 勃朗宁、PKM、Besa、NSV、89 式。

## 发动机 engine

`core:v_gas`、`core:v_diesel`、`core:radial_gas`、`core:inline_gas`、`core:inline_diesel`、`core:turbine_compact`、`core:turbine_heavy`

## 悬挂 suspension

`core:S01` … `core:S10`、`core:W01` … `core:W04`

## 导弹与发射架

- 导弹：`core:M01` … `core:M23`
- 发射架：`core:L01` … `core:L06`

## 主动防御 aps

`core:APS_D_SENS`、`core:APS_D_SENS_FLAT`、`core:APS_D_LNCH`、`core:APS_D_CTRL`、`core:APS_A_*`、`core:APS_T_*`（共 12 个）。

## 其他常用

| 类型 | 原版 id |
| --- | --- |
| `part` | 装饰件 `dec013` … `dec062` 等 |
| `audio` | `sound_bank` 的 `CLIPS` 键名；引擎动态缓存键不是核心 id |
| `voice` | `en`、`ru`、`de`、`ja`、`zh`、`he`、`es`、`fr` |
| `research` | 见 `career/research_catalog.gd` |
| `livery` | 见 `assets/vehicles/camouflage/catalog.json`，`0.80.0` 共 72 个预设；新增 `CAM_F_001`～`CAM_F_012` |

## 引用方式

- `base`：只接受 `core:` 原版 id。
- `composite.layers[].material`：可写 `core:`、无前缀核心 id 或已加载模组材料。
- `missile.launcher` 的 `interface`、`allow`、`deny`：可写 `core:` 前缀或无前缀核心 id。
- 模组材料示例：`awa.armor:steel_675`、`awa.armor:rha`。
