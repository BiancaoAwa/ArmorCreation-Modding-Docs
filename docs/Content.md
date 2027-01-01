# 内容条目

## 文件位置与加载

`content/**/*.json` 与 `patches/**/*.json` 都会递归扫描，按完整路径字符串排序加载。每个文件可以是：

- 单个条目对象；
- 条目数组，按数组顺序处理。

文件名可以任意取，但建议按内容命名，例如 `Armor.json`、`Composites.json`、`Patches.json`。真正决定类别的是条目里的 `type`。

```json
[
  {
    "type": "armor",
    "id": "example.pack:duplex_steel",
    "op": "add",
    "data": {
      "base": "core:rolled",
      "name": "双相钢示例",
      "protection": [1.08, 1.02, 1.06]
    }
  },
  {
    "type": "composite",
    "id": "example.pack:demo_array",
    "op": "add",
    "data": {
      "name": "示例复合装甲",
      "shell_mm": 0,
      "layers": [
        { "material": "example.pack:duplex_steel", "thickness_mm": 40 },
        { "material": "core:ceramic", "thickness_mm": 60 },
        { "material": "core:rolled", "thickness_mm": 30 }
      ]
    }
  }
]
```

同一文件里后面的条目可以使用前面已加载的条目；跨文件按路径排序，必要时用 `load_after` 或 `dependencies` 明确关系。例如 `content/Armor.json` 会先于 `content/Composites.json` 加载，后者可以引用前者；但不要依赖字母顺序，跨文件引用建议把被引用条目放在更早加载的文件，或直接放在同一文件。

## 条目结构

| 键 | 必需 | 说明 |
| --- | --- | --- |
| `type` | 是 | 条目类别，必须是游戏支持的条目类型；完整列表见[条目类型与字段速查](ReferenceFields.md) |
| `id` | 是 | `^[a-z0-9_.]+:[A-Za-z0-9_.-]+$`；`core:` 是原版条目；新增必须用自己的 `<id>:条目名` |
| `op` | 否 | `add`（默认）、`patch`、`replace`、`remove` |
| `data` | 视 op | 字段对象；`remove` 时可省略，缺省按 `{}` 处理 |
| `template` | 否 | 引用官方 `official.base_lib` 模板补齐未写字段 |

## 操作语义

| op | 语义 | 适用目标 | 示例 |
| --- | --- | --- | --- |
| `add` | 新增条目 | 只能新增到本包命名空间 | 新增 `example.pack:duplex_steel` |
| `patch` | 在已有对象上合并 `data`，只改列出的字段 | `core:`、自己或 `dependencies` 包 | 修改 `core:rolled` 的 `durability` |
| `replace` | 丢弃原对象，用 `data` 新建对象替代 | 自己、`core:` 或 `dependencies` 包 | 完整重写一个原版发动机 |
| `remove` | 标记 `{"removed": true}`，不校验字段 | 自己、`core:` 或 `dependencies` 包 | 移除某个条目 |

### 操作选择指南

| 需求 | 推荐 op | 注意 |
| --- | --- | --- |
| 新增材料、复合装甲、附加板、设备或地图 | `add` | 条目 id 必须属于本包命名空间 |
| 只改原版或自有条目的少量字段 | `patch` | 只覆盖列出的顶层字段，未写字段保留 |
| 完整重写原版条目，且新字段与原结构差异较大 | `replace` | `data` 必须提供完整有效字段 |
| 下线自己的旧条目 | `remove` | 先确认没有其他条目、存档或依赖包引用 |
| 修改其他模组条目 | `patch` / `replace` | 目标包必须在 `dependencies` 中声明 |
| 改变原版单个材料的数值又不想留下新 id | `patch` | 会影响所有以该原版材料为 `base` 的派生条目 |

### add

```json
{
  "type": "armor",
  "id": "example.pack:hard_steel",
  "op": "add",
  "data": {
    "base": "core:hard",
    "name": "示例高硬度钢",
    "protection": [1.19, 0.97, 1.04],
    "durability": 0.9
  }
}
```

- owner（冒号前的 `example.pack`）必须是本包 `id`。
- id 不能重复；不能新增 `core:`、`official.` 或其他模组命名空间的条目。

### patch

```json
{
  "type": "armor",
  "id": "core:rolled",
  "op": "patch",
  "data": { "durability": 1.05 }
}
```

- 目标必须已存在：`core:` 原版、自己的条目或 `dependencies` 声明的包。
- `data` 与原对象做合并，只覆盖列出的字段。
- 注意：修改 `core:rolled` 会影响所有以它为 `base` 的派生材料；只想新增材料时不要用 `patch` 改原版。

### replace

```json
{
  "type": "engine",
  "id": "core:v_diesel",
  "op": "replace",
  "data": {
    "base": "core:v_diesel",
    "name": "替换的柴油机",
    "power_kw": 700,
    "mass_kg": 1100
  }
}
```

- 原对象被整体丢弃，`data` 必须提供完整的有效字段。
- 不要用 `replace` 做局部修改；局部修改用 `patch`。

### remove

```json
{
  "type": "armor",
  "id": "example.pack:unused_material",
  "op": "remove"
}
```

- 条目被标记为 `removed`。
- 之后引用它的条目会报缺件：机枪的 `ammo`、复合装甲的 `layers[].material`、以它为 `base` 的条目等。
- 删除自己的条目之前，先确认没有其他条目引用它。

### 修改或移除前的引用检查

| 被改条目类型 | 可能受影响的位置 |
| --- | --- |
| `armor` | `composite.layers[].material`、其他护甲的 `base`、存档中的材料引用 |
| `composite` / `plate` | 载具设计、旧存档、其他模组的配方或说明 |
| `machine_gun` | 载具武器槽、`ammo` 字段引用、以它为 `base` 的机枪 |
| `ammo` | 机枪的 `ammo` 字段、以它为 `interface` 的弹药匹配 |
| `engine` / `suspension` / `part` | 载具设计与以它们为 `base` 的派生条目 |
| `map` | 地图选择列表、依赖该地图 id 的存档或组合 |
| `device` / `launcher` / `missile` | 载具挂点、`components`、`allow` / `deny` / `interface` 匹配 |
| `component` / `service` / `event` | 同包或依赖包的 `uses_services`、`uses_events`、`requires` |

优先使用 `patch` 做兼容修改；确实要 `remove` 时，至少保留旧 `id` 一个版本并在 CHANGELOG 中写明替代项。

## 跨包权限

| 目标 | `add` | `patch` / `replace` / `remove` |
| --- | --- | --- |
| 本包命名空间 | 允许 | 允许 |
| `core:` 原版 | 不允许 | 允许 |
| `dependencies` 中声明的包 | 不允许 | 允许 |
| `optional_dependencies` 包 | 不允许 | 不允许（需要改到 `dependencies`） |
| 未声明的第三方包 | 不允许 | 不允许，报“未声明依赖” |

`dependencies` 中的包需全部安装、启用且版本满足目标包当前版本；跨包 `patch`/`replace`/`remove` 以及 `uses_services`/`uses_events` 引用强制要求目标在 `dependencies` 中。`composite.layers[].material` 等数据字段引用只要求目标已加载（建议声明 `dependencies` 保证顺序），目标未加载或被移除时报“缺少材料”。

## 继承：base 与 template

- `base`：多数类型支持，必须填 `core:` 下已存在的原版 id。新条目以 `base` 原版对象为模板，再用 `data` 覆盖字段。例如 `armor` 的 `base` 只能是 `core:rolled`、`core:hard`、`core:ceramic` 等原版护甲 id。
- `template`：第三方条目用 `template` 引用 `official.base_lib` 的官方模板补齐未写字段；需要在 `dependencies` 中声明 `official.base_lib`，且字段必须在目标类型的字段表中。护甲类可用 `official.base_lib:armor` 一类模板。
- 独立 `missile`（不写 `base` 且 id 不是 `core:*`）是例外，仅 API 2 支持。
- `base` 永远不能指向模组条目；模组材料只能作为 `composite.layers[].material` 等引用。

## 字段校验

| 类型 | 规则 |
| --- | --- |
| `str` | 非空字符串 |
| `num` | ≥0 的有限数 |
| `pos` | >0 的有限数 |
| `bool` | 布尔值 |
| `list` | 数组 |
| `map` | 对象 |
| `color` | 合法 HTML 颜色串 |
| `vec` | 恰好 3 个数字的数组 |

写入了字段表之外的字段会直接报“字段无效”。不同 `type` 还有额外校验，见[条目类型与字段速查](ReferenceFields.md)。

## 配置值替换

`data` 顶层字段值可以写成：

```json
{
  "type": "armor",
  "id": "example.pack:tuned_steel",
  "op": "add",
  "data": {
    "base": "core:rolled",
    "name": "可调钢",
    "durability": { "setting": "durability_mul" }
  }
}
```

加载时替换为当前配置值。仅 LOCAL 类内容（`template`、`voice`、`audio`、`music`、`crew_look`、`crew_head`、`theme`、`livery`、`decal`、`fx`）可以引用 `sync: false` 的本地配置；其他类型引用会报“同步内容不可引用本地配置”。配置键必须先在 `mod.json` 的 `settings` 中声明。

## 资源字段

`model`、`flight_model`、`icon`、`avatar`、`portrait`、`texture`、`preview`、`minimap`、`heightfield`、`surface_mask`、`sound`、`motor_sound`、`layout` 等资源字段必须写包内相对路径，文件必须存在并通过安全路径校验。

- 图片：`png`、`jpg`、`webp`
- 模型：`glb`、`gltf`
- 声音：`ogg`、`wav`、`mp3`
- `layout`：`.json`

API 2 会实际加载 `model`、`flight_model`、`icon`、`sound`、`motor_sound`：

- 模型必须为 PackedScene，含 1~256 个非空 `MeshInstance3D`。
- glTF 外部 `uri` 必须内嵌 `data:`；`extensionsUsed` 只允许 `KHR_materials_unlit`、`KHR_texture_transform`、`KHR_materials_emissive_strength`。
- 任一边大于 2048 的大贴图只警告，不拒绝。

## 常见内容错误

| 错误 | 原因 | 处理 |
| --- | --- | --- |
| `条目格式错误` | JSON 无法解析、带 BOM、顶层不是对象/数组、缺 `type`/`id` | 用 UTF-8 无 BOM 保存并检查结构 |
| `重复或越权新增` | `add` 写了别人的 id，或 id 重复 | 改为 `<本包id>:条目名` |
| `未找到目标` | `patch`/`replace` 的目标不存在 | 检查目标 id 与加载顺序 |
| `未声明依赖` | 修改了未写入 `dependencies` 的包 | 补依赖与版本 |
| `字段无效 xxx` | 字段不在字段表或类型错误 | 查[字段速查](ReferenceFields.md) |
| `缺少 data.xxx` | 必填字段没写 | 补字段或换合适的 `base` |

## 下一步

- 护甲、复合装甲、附加板：[护甲、复合装甲与附加板](ArmorCompositePlate.md)
- 全部字段：[条目类型与字段速查](ReferenceFields.md)
- 原版 id：[原版 core id 速查](CoreIds.md)
