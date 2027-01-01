# 原版 core id 速查

`core:` 前缀表示游戏原版条目。新增条目不能占用 `core:` 命名空间；要改原版条目，使用 `patch` 或 `replace`。

完整 id 列表可在游戏 **MOD 管理器 → 开发者** 面板直接查看。运行中它也是核对当前游戏版本原生 id 的最可靠入口。

## 引用形式

| 场景 | 写法 | 示例 |
| --- | --- | --- |
| `base` 字段 | 必须带 `core:` | `"base": "core:rolled"` |
| 复合装甲层材料 | `core:`、无前缀核心 id 或模组材料 | `"material": "core:ceramic"`、`"material": "ceramic"`、`"material": "awa.armor:rha"` |
| 补丁/替换/删除原版 | 必须带 `core:` | `"id": "core:rolled"` |
| 发射架/弹种接口匹配 | 可带 `core:` 或无前缀核心 id | `allow`、`deny`、`interface` |
| 模组条目 | `<包id>:<条目名>` | `"id": "awa.armor:steel_675"` |

无前缀写法只适用于接口明确允许的引用字段；`base` 和条目操作 id 都应带 `core:`。

## 护甲 armor

`core:rolled`、`core:hard`、`core:cast`、`core:ceramic`、`core:fiber`、`core:aluminum`、`core:elastic`、`core:air`

| id | 原型 |
| --- | --- |
| `core:rolled` | 均质轧制装甲钢（RHA） |
| `core:hard` | 高硬度装甲钢（HHA） |
| `core:cast` | 铸钢 |
| `core:ceramic` | 防弹陶瓷 |
| `core:fiber` | 纤维复合材料 |
| `core:aluminum` | 铝合金 |
| `core:elastic` | 弹性/橡胶类材料 |
| `core:air` | 空气/间隙层 |

原版护甲既是可直接使用的材料，也是 `armor.base` 的模板。修改 `core:rolled` 等原版条目会影响所有以它为 `base` 的派生材料。

## 机枪 machine_gun

`core:mg_0` … `core:mg_6`，依次为：

| id | 原型 |
| --- | --- |
| `core:mg_0` | MG42 |
| `core:mg_1` | MG34 |
| `core:mg_2` | M2 勃朗宁 |
| `core:mg_3` | PKM |
| `core:mg_4` | Besa |
| `core:mg_5` | NSV |
| `core:mg_6` | 89 式 |

## 发动机 engine

`core:v_gas`、`core:v_diesel`、`core:radial_gas`、`core:inline_gas`、`core:inline_diesel`、`core:turbine_compact`、`core:turbine_heavy`

## 悬挂 suspension

- `core:S01` … `core:S10`
- `core:W01` … `core:W04`

## 导弹与发射架

- 导弹：`core:M01` … `core:M23`
- 发射架：`core:L01` … `core:L06`

## 主动防御 aps

`core:APS_D_SENS`、`core:APS_D_SENS_FLAT`、`core:APS_D_LNCH`、`core:APS_D_CTRL`、`core:APS_A_*`、`core:APS_T_*`（共 12 个）。

`aps.base` 缺省取条目自身去掉 `core:` 后的 id，且必须在 `APS.PARTS` 中；写自定义 `aps` 条目时优先显式写 `base`。

## 其他常用

| 类型 | 原版 id |
| --- | --- |
| `part` | 装饰件 `dec013` … `dec062` 等 |
| `audio` | `sound_bank` 的 `CLIPS` 键名；引擎动态缓存键不是核心 id |
| `voice` | `en`、`ru`、`de`、`ja`、`zh`、`he`、`es`、`fr` |
| `research` | 见 `career/research_catalog.gd`；`requires` 只能引用存在的原版科技 |
| `livery` | 见 `assets/vehicles/camouflage/catalog.json`，`0.80.0` 共 72 个预设；新增 `CAM_F_001`～`CAM_F_012` |

## 常见用法示例

```json
{
  "type": "composite",
  "id": "biancao.example:array",
  "op": "add",
  "data": {
    "name": "示例复合层",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 30 },
      { "material": "core:ceramic", "thickness_mm": 60 },
      { "material": "core:rolled", "thickness_mm": 40 }
    ]
  }
}
```

```json
{
  "type": "armor",
  "id": "biancao.example:new_steel",
  "op": "add",
  "data": {
    "base": "core:rolled",
    "name": "新钢",
    "protection": [1.05, 1.00, 1.02]
  }
}
```
