# 护甲、复合装甲与附加板

三类条目分别解决“单种材料”“多层结构”“披挂板件”三种需求：

| type | 用途 | 关键字段 | 厚度上限 |
| --- | --- | --- | --- |
| `armor` | 单种装甲材料 | `base`、`density_kg_m3`、`protection`、`durability` | 无 |
| `composite` | 多层复合装甲 | `shell_mm`、`layers[].material`、`layers[].thickness_mm` | 车间方案总厚 `2×shell_mm + Σ层厚 ≤150 mm` |
| `plate` | 披挂/附加装甲板 | `width_m`、`height_m`、`thickness_mm` | 单板 `thickness_mm ≤150` |

**旧版分层装甲 / 旧版间隙装甲（不晚于 0.76.2 弃用；0.81.1 仅对旧载具提供兼容保留，不再支持新建）**：这是传统装甲板的第 5 个旧预设，不在上述三类模组条目里。旧载具保留已有分层板，界面会提示“新建间隙装甲请使用新版「间隙装甲」”；不能作为新建设计项，也不能用 `plate`（单块附加板）或 `composite`（复合装甲方案）重新生成旧版分层板。模组没有对应条目类型可新增或复刻。

## 护甲材料 armor

```json
{
  "type": "armor",
  "id": "example.pack:duplex_steel",
  "op": "add",
  "data": {
    "base": "core:rolled",
    "name": "双相钢示例",
    "color": "#7f8b86",
    "density_kg_m3": 7850,
    "protection": [1.08, 1.02, 1.06],
    "durability": 1.05
  }
}
```

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `name` | 非空字符串 | 游戏内显示名 |
| `base` | `core:` 护甲 id | 继承的原版模板，见下表 |
| `color` | HTML 颜色 | 装甲材料显示色 |
| `density_kg_m3` | ≥0 有限数 | 密度，影响装甲质量 |
| `protection` | 3 个 ≥0 数字 | 依次为动能（AP/APDS/APFSDS）、破甲（HEAT）、高爆（HE/HESH）系数 |
| `durability` | ≥0 有限数 | 结构耐久系数，影响复合层/模块化内层受击后的结构血量损失速度；越高损失越慢 |

### 原版护甲模板

| base | 原型 | 典型用途 |
| --- | --- | --- |
| `core:rolled` | 均质轧制装甲钢（RHA） | 车体、背板、通用基准 |
| `core:hard` | 高硬度装甲钢（HHA） | 面板、披挂、局部加强 |
| `core:cast` | 铸钢 | 炮塔、炮盾、复杂铸件 |
| `core:ceramic` | 防弹陶瓷 | 复合装甲面板 |
| `core:fiber` | 纤维复合材料 | 轻质背板、内衬 |
| `core:aluminum` | 铝合金 | 轻型车辆 |
| `core:elastic` | 弹性/橡胶类材料 | 缓冲、层间、密封 |
| `core:air` | 空气/间隙层 | 复合结构中的间隙 |

### 数值口径

- 原版轧制钢基准为 `1.00 / 1.00 / 1.00`。
- `protection` 是三个方向的防护系数，分别对应三类威胁，不要只写一个综合值。
- `protection` 是游戏防护模型的相对系数，不是“等效 RHA 毫米数”；不同材料的实际击穿表现还受厚度、入射角与命中部位影响。调参时请以游戏内测试为准，不要把系数直接换算成穿深。
- `density_kg_m3` 只影响装甲质量；它不参与防护系数计算。
- `durability` 是结构耐久系数，不是厚度；它不是穿透系数，而是影响复合层/模块化内层被命中后血量下降的快慢。车体 11 个基础结构面当前不读取材料耐久，完整结算规则见[装甲与弹道结算逻辑](ArmorBallistics.md)。
- `base` 决定继承的原版模板；新条目建议选最接近的原版模板，再覆盖字段。
- 数值字段接受小数；`density_kg_m3`、`durability` 与 `protection` 每项都必须通过 `num`/`vec` 校验，为有限非负数。

### 新增还是改原版

推荐：新增一种材料。

```json
{
  "type": "armor",
  "id": "example.pack:new_steel",
  "op": "add",
  "data": { "base": "core:rolled", "name": "新钢", "protection": [1.06, 1.00, 1.02] }
}
```

谨慎：修改原版会波及所有以它为 `base` 的派生条目。

```json
{
  "type": "armor",
  "id": "core:rolled",
  "op": "patch",
  "data": { "durability": 1.05 }
}
```

只想新增材料时，建议用 `add`，不要用 `patch` 修改 `core:` 条目。

## 复合装甲 composite

```json
{
  "type": "composite",
  "id": "example.pack:heavy_array",
  "op": "add",
  "data": {
    "name": "示例重型复合装甲",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 30 },
      { "material": "core:ceramic", "thickness_mm": 55 },
      { "material": "core:air", "thickness_mm": 15 },
      { "material": "core:rolled", "thickness_mm": 35 }
    ]
  }
}
```

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `name` | 非空字符串 | 显示名；作为车间方案名时不超过 48 个字符 |
| `shell_mm` | ≥0 有限数 | 两侧外壳钢板的单片厚度，可填 `0`；可用方案为 `0` 或 `2~32 mm` |
| `layers` | 至少 1 层，至多 12 层 | 每层 `{ "material": 字符串, "thickness_mm": >0 }`；可用方案每层需 `≥2 mm` |

校验规则：

- `material` 必须写 `core:` 原版材料，或已加载模组的完整材料 id（例如 `other.armor:steel_panel`）；无前缀核心 id（如 `ceramic`）会被判为缺少材料。
- 引用模组材料时，对应模组必须已启用且在本包之前加载；建议在 `dependencies` 中声明，以确保加载顺序稳定。
- 模组内容加载只检查 `layers` 非空、每层 `material` 为字符串且 `thickness_mm > 0`；但方案放进车间并写入车辆设计时还要通过完整的有效性检查：层数 `1~12`、每层 `≥2 mm`、`shell_mm` 为 `0` 或 `2~32 mm`、总厚度 `2×shell_mm + Σ层厚 ≤150 mm`、方案名不超过 48 字符。内容校验通过但超出这些范围的 `composite`，在车间布置后可能无法作为合法车辆保存或进入试车。
- `shell_mm` 不是“只记录、不参与计算”的字段：游戏会按 `shell_mm` 在 `layers` 最前和最后各加一层同厚的 `rolled` 轧制钢外壳，同时计入总厚度、质量与防护。总厚度按 `2×shell_mm + Σlayers.thickness_mm` 计算。
- 层顺序按现实结构从外到内填写：面板、陶瓷、层间/间隙、背板；`air` 层不提供防护与质量，只占据层序和总厚度，在实体层之间形成空隙。
- 复合装甲引用的是材料条目本身，材料条目的防护系数、密度和耐久按其定义生效；选材数值对照见[装甲与弹道结算逻辑](ArmorBallistics.md)。

### 复合层选材参考

| 结构位置 | 常见原版材料 | 作用 |
| --- | --- | --- |
| 外层面板或披挂 | `core:hard` | 高硬度钢面板，承担初始撞击并消耗弹体 |
| 陶瓷层 | `core:ceramic` | 抗动能弹芯，常与背板组合 |
| 间隙层 | `core:air` | 表达空气/空隙，不增加实体材料 |
| 缓冲或密封层 | `core:elastic` | 橡胶/弹性材料，用于隔振、密封或层间缓冲 |
| 结构背板 | `core:rolled`、`core:aluminum` | 承载、吸收剩余能量；铝背板更轻 |
| 轻质内衬 | `core:fiber` | 纤维复合材料，用于减重或内衬 |

> 表中是可读性选材参考，不是游戏内嵌的配比公式。复合结构的效果由各层材料与厚度共同决定，建议先搭一个 3~4 层结构，再逐层替换做对照测试。

### 厚度写法示例

```json
{
  "type": "composite",
  "id": "example.pack:shelled_array",
  "op": "add",
  "data": {
    "name": "带外壳的复合结构",
    "shell_mm": 8,
    "layers": [
      { "material": "core:hard", "thickness_mm": 18 },
      { "material": "core:ceramic", "thickness_mm": 48 },
      { "material": "core:elastic", "thickness_mm": 8 },
      { "material": "core:rolled", "thickness_mm": 32 }
    ]
  }
}
```

总厚计算：`2×8 + 18 + 48 + 8 + 32 = 122 mm`。`shell_mm` 是两侧钢板各自的厚度，因此合计为 `16 mm`；这 `16 mm` 同样计入车间方案的 `150 mm` 总厚上限，不能把 `shell_mm` 当成不计入总厚的附加项。

### 排错速查

| 症状 | 优先检查 |
| --- | --- |
| 报“缺少材料” | `layers[].material` 是否拼错、是否漏写 `core:`、目标模组是否启用并在 `dependencies` 中声明 |
| 报“字段无效” | 是否把 `thickness_mm` 写进了 `shell_mm`、是否出现字段表之外的键 |
| 车间提示“方案须保留实体装甲，每层至少 2 mm，总厚度至多 150 mm” | 层数是否超过 12、某层是否小于 2 mm、`shell_mm` 是否落在 `0` 或 `2~32 mm` 之外，或 `2×shell_mm + Σ层厚` 超过 150 mm |
| 层顺序不对导致测试结果反直觉 | 逐层核对是否按“外→内”排列；不要把背板写在最外层 |

### 引用其他模组的材料

`mod.json` 中声明依赖：

```json
{
  "dependencies": {
    "other.armor": ">=0.2.1"
  }
}
```

`content/Composites.json` 中引用材料：

```json
{
  "type": "composite",
  "id": "example.pack:composite_with_other",
  "op": "add",
  "data": {
    "name": "外部材料复合层",
    "shell_mm": 0,
    "layers": [
      { "material": "other.armor:steel_panel", "thickness_mm": 30 },
      { "material": "other.armor:ceramic_core", "thickness_mm": 60 },
      { "material": "other.armor:backing_plate", "thickness_mm": 40 }
    ]
  }
}
```

## 附加装甲板 plate

```json
{
  "type": "plate",
  "id": "example.pack:demo_plate",
  "op": "add",
  "data": {
    "name": "示例附加板",
    "width_m": 2.0,
    "height_m": 1.5,
    "thickness_mm": 60
  }
}
```

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `name` | 非空字符串 | 显示名 |
| `width_m` | 正数，≤7.1 | 板宽，默认 1 |
| `height_m` | 正数，≤3.9 | 板高，默认 1 |
| `thickness_mm` | 正数，≤150 | 板厚，默认 30 |
| `model` | 可选资源路径 | 包内 `glb/gltf` 模型；写了文件必须存在 |

- 超出范围报“装甲板超出车间尺寸”。
- `model` 可省略；使用自定义模型时，文件必须在包内且扩展名为 `glb`/`gltf`。
- `plate` 是附加板件，不是复合装甲层。需要超过 150 mm 的结构厚度时，改用基础结构装甲（原版允许 `8~300 mm`）或模块化装甲；`composite` 条目在车间方案中同样受 `≤150 mm` 上限约束。

## composite 与 plate 怎么选

| 需求 | 用哪个 |
| --- | --- |
| 单种新材料 | `armor` |
| 多种材料按层叠加、含陶瓷/间隙/背板 | `composite` |
| 车间里披挂的整块附加板，厚度 ≤150 mm | `plate` |
| 需要 150 mm 以内的多层复合结构 | `composite`（两侧外壳计入总厚） |
| 需要超过 150 mm 的整体结构装甲 | 基础结构装甲（`8~300 mm`）或模块化装甲，不是 `composite` 条目 |
| 只想复用已有材料做一层 | 写进 `composite.layers`，不要复制成一个新 `armor` |
