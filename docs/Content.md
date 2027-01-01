# 内容条目

本页说明 `content/` 与 `patches/` 中数据条目的文件格式、操作语义、跨包权限、继承、字段校验、运行期作用与配置值替换。字段类型、用途与限制见[条目类型与字段速查](ReferenceFields.md)；已弃用的原版旧版载具部件的弃用时间与兼容方式分列在[动力、传动与机动逻辑](MobilityPowertrain.md)、[武器、装填与火控逻辑](WeaponFireControl.md)、[护甲、复合装甲与附加板](ArmorCompositePlate.md)与[兼容性与版本边界](Compatibility.md)。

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
- 注意：修改 `core:rolled` 会改变原版 rolled 材料本身，之后加载的、以它为 `base` 的派生材料也会读到修改后的数值；只想新增材料时不要用 `patch` 改原版。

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
| `ammo` | 机枪的 `ammo` 字段（只影响机枪的初速与穿深） |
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

## 条目的实际作用与缺省行为

除护甲复合、地图、API 2 条目与本地视觉音频条目外，其余类型在 `0.81.0` 的实际处理如下。

### 数据与目录类

| type | 生效方式 | 必填与缺省 | 注意 |
| --- | --- | --- | --- |
| `armor` | 写入护甲材料表，供 `composite.layers[].material` 引用 | 无强制必填；省略 `base` 时沿用 `core:rolled` 的数值，`name` 缺省为完整 id | 建议显式写 `base`，否则新材料的未写数值会悄悄继承 rolled |
| `composite` | 追加到复合装甲预设列表 | `layers` 非空，每层 `material` + `thickness_mm > 0`；`shell_mm` 缺省 0；`name` 缺省为 id | `material` 必须写 `core:` 原版材料或完整模组材料 id |
| `machine_gun` | 追加新机枪或改已有基础机枪 | 省略 `base` 时按 `core:mg_0` 的数据填充；`ammo` 可选 | `ammo` 必须是已加载的模组 `ammo` 完整 id；会覆盖机枪的 `speed`/`pierce` |
| `ammo` | 不进入全局弹药表，只供 `machine_gun.ammo` 引用 | `name` 与两个数值字段按需填写 | 当前只影响机枪，不会作用于坦克炮或导弹；单独新增 `ammo` 没有效果 |
| `aps` | 写入/替换 APS 原型表 | 新增条目必须写 `base`（原版 APS 原型 id） | 只能写原型支持的字段，`charges` 必须为整数 |
| `engine` | 写入/替换发动机表；新增条目进入发动机选择器 | 省略 `base` 时沿用 `core:v_gas` 数据；`name` 缺省为 id | `power_kw`、`mass_kg` 覆盖对应参数 |
| `suspension` | 写入/替换悬挂表；新增条目进入悬挂选择器 | 省略 `base` 时改用 `S06` 数据与外观模型；道路/履带分类跟随 `base` | `spring`、`damping`、`travel_m`、`mass_kg` 覆盖对应参数 |
| `part` | 追加到装饰件/配件目录 | 省略 `base` 时沿用 `crate` 数据；`name` 缺省为 id；`size_m`、`mass_kg` 可选覆盖 | **`model` 字段会通过校验与资源检查，但 `0.81.0` 安装时未使用**；实际模型取 `base` 对应的原版装饰件，无有效 `base` 时用 `crate` |
| `research` | 写入科技树组节点 | 缺省 `branch=H`、`era=0`、`lane=0`、`points=10`、`funds=0` | `requires` 只能引用 `core:` 原版科技；新增节点只显示为 `0/0` 组节点，不生成可研发型号，也不构成模组装备的研发门槛；启用 `official.compat_pack` 时同分支/时代/栏位自动后移 `lane` |
| `economy` | `DB.factor()` 读取全局经济倍率 | `enabled` 缺省 `true`；未配置对应键时系数为 1.0 | `cash_factor`/`research_factor` 作用于 `Growth.amount` 结算项（战斗、试验、产品、里程碑等），`order_factor` 作用于订单/采购合同的客户支付金额，不是采购支出；启用 `official.compat_pack` 时多个条目相乘，否则后加载条目覆盖前值 |
| `livery` | 写入涂装预设表并进入涂装选择列表 | `base` 建议必写；省略时回退第一个原版预设 | 详见[视觉、音频与本地内容](VisualsAudioLocale.md#livery) |
| `audio`、`music`、`theme`、`voice`、`crew_look`、`crew_head` | LOCAL 条目，由对应系统运行时读取 | 见字段表与专题页 | 详见[视觉、音频与本地内容](VisualsAudioLocale.md) |

### 载具与航空编辑器预设类

`gun`、`autocannon`、`plate`、`smoke`、`hull`、`turret`、`airframe`、`wing`、`rotor`、`air_engine` 没有 `catalog.install` 全局注册；它们在编辑器里显示为 `MOD` 预设按钮（`mods/templates.gd`），点击后把字段应用到当前设计或新装的部件，并把条目 id 记入该部件的 `mod_preset`。应用后数值已经写进设计本身；其中只有 `plate` 会在渲染时回查 `mod_preset` 读取模型。

| type | 应用位置 | 字段映射与缺省 | 限制与注意 |
| --- | --- | --- | --- |
| `gun` | 装甲车辆/坦克编辑器加装火炮 | `caliber_mm`→`gun.size`，`barrel_calibers`→`gun.calibers`；未写字段保留当前值 | `name` 用于预设按钮标题；写入 `mod_preset` |
| `autocannon` | 加装机炮 | 同 `gun`，另可用 `capacity` 覆盖机炮容量（取整） | 安装受炮位数量限制 |
| `plate` | 添加一块附加装甲板 | `width_m`→`width`，`height_m`→`height`，`thickness_mm`→`thickness` | `width_m ≤7.1`、`height_m ≤3.9`、`thickness_mm ≤150`；`model` 存在且模组启用时会实例化并按宽/高/厚缩放，预设缺失则改画程序化装甲板 |
| `smoke` | 在已安装的发烟器上应用参数 | `name`→`smoke.name`，`count`/`pattern`/`spacing_m`/`fan_deg`/`elevation_deg` 分别映射到发烟器参数 | 缺省参数来自 `Smoke.DEFAULT`；合法范围：`count` 1~16、`pattern` 0~5、`spacing_m` 0.13~0.48、`fan_deg` 0~120、`elevation_deg` -15~75、`name` ≤18 字符 |
| `hull` | 当前车体尺寸 | `width_m`→`width`，`length_m`→`length`，`height_m`→`height`；未写字段保留当前值 | 只修改当前车体尺寸，不新建车体 |
| `turret` | 新建炮塔并应用尺寸 | 同 `hull` 的三个尺寸映射 | 安装新炮塔受编辑器炮塔上限限制 |
| `airframe` | 航空编辑器机身分段 | `section` 选择分段（缺省 1），`width_m`/`length_m`/`height_m`→`w`/`l`/`h` | `section` 必须是 0~5 的整数；未写尺寸保留原值 |
| `wing` | 航空编辑器添加一对机翼 | `span_m`/`root_chord_m`/`tip_chord_m`/`sweep_deg` 映射到机翼参数并同步左右翼 | 受机翼数量上限限制 |
| `rotor` | 旋翼配置 | `blades`/`radius_m`/`root_chord_m`/`tip_chord_m` 写入旋翼 | `blades` 2~12、`radius_m ≤20`；共轴双旋翼且同步层开启时同时写入上下旋翼 |
| `air_engine` | 已安装航空发动机的调校 | `tune`/`diameter`/`length`/`air`/`pipe`/`radiator` 覆盖发动机配置 | 未先安装发动机不会应用；范围按 `aviation/powerplant.gd` 的 `LIMIT`：`tune` 0.65~1.32、`diameter` 0.65~1.5、`length` 0.65~1.65、`air`/`pipe` 0.55~1.55、`radiator` 0.35~1.8 |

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
