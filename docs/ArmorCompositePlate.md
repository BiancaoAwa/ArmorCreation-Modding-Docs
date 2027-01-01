# 护甲、复合装甲与附加板

三类条目分别解决“单种材料”“多层结构”“披挂板件”三种需求：

| type | 用途 | 关键字段 | 厚度上限 |
| --- | --- | --- | --- |
| `armor` | 单种装甲材料 | `base`、`density_kg_m3`、`protection`、`durability` | 无 |
| `composite` | 多层复合装甲 | `shell_mm`、`layers[].material`、`layers[].thickness_mm` | 模组校验无总厚上限 |
| `plate` | 披挂/附加装甲板 | `width_m`、`height_m`、`thickness_mm` | 单板 `thickness_mm ≤150` |

## 护甲材料 armor

```json
{
  "type": "armor",
  "id": "biancao.example:duplex_steel",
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
| `durability` | ≥0 有限数 | 结构耐久系数，影响抗多发表现 |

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
- `durability` 是结构耐久系数，不是厚度；抗多发差的材料可以降低该值。
- `base` 决定继承的时代与材料族；新条目应选最接近的原版模板，再覆盖字段。
- 数值字段接受小数；没有明确额外约束时，`density_kg_m3`、`durability` 与 `protection` 每项都应是有限的非负数。

### 新增还是改原版

推荐：新增一种材料。

```json
{
  "type": "armor",
  "id": "biancao.example:new_steel",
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

只想新增材料时，永远用 `add`，不要 `patch` `core:` 条目。

## 复合装甲 composite

```json
{
  "type": "composite",
  "id": "biancao.example:heavy_array",
  "op": "add",
  "data": {
    "name": "示例重型复合装甲",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 35 },
      { "material": "core:ceramic", "thickness_mm": 65 },
      { "material": "core:air", "thickness_mm": 25 },
      { "material": "core:rolled", "thickness_mm": 45 }
    ]
  }
}
```

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `name` | 非空字符串 | 显示名 |
| `shell_mm` | ≥0 有限数 | 外壳厚度，可填 `0` |
| `layers` | 至少 1 层 | 每层 `{ "material": 字符串, "thickness_mm": >0 }` |

规则：

- `material` 可写 `core:` 原版材料、无前缀核心 id，或已加载模组的材料 id，例如 `awa.armor:steel_675`。为了可读性和避免歧义，建议统一写 `core:` 前缀。
- 引用模组材料时，对应模组必须已加载，并在本包 `dependencies` 中声明。
- `layers` 不能为空；每层 `thickness_mm` 必须 `>0`，可以写小数。
- 模组复合装甲校验**没有 150 mm 总厚上限**；上例总厚 `35 + 65 + 25 + 45 = 170 mm` 是合法的复合结构。
- `shell_mm` 只是外壳厚度字段，不是外壳材料；外壳材料/附加层用 `layers` 表达。`shell_mm` 只要求是 ≥0 的有限数，可以填 `0` 或小数（例如 `12.5`）。
- 层顺序按现实结构从外到内填写：面板、陶瓷、层间/间隙、背板。
- 复合装甲引用的是材料条目本身，材料条目的防护系数、密度和耐久仍按其定义生效。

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
  "id": "biancao.example:shelled_array",
  "op": "add",
  "data": {
    "name": "带外壳的复合结构",
    "shell_mm": 12.5,
    "layers": [
      { "material": "core:hard", "thickness_mm": 22.5 },
      { "material": "core:ceramic", "thickness_mm": 62 },
      { "material": "core:elastic", "thickness_mm": 8 },
      { "material": "core:rolled", "thickness_mm": 38 }
    ]
  }
}
```

总厚计算：`22.5 + 62 + 8 + 38 = 130.5 mm`；`shell_mm` 单独记录外壳厚度，不参与 `layers` 的层厚求和，也不受 150 mm 附加板上限限制。

### 排错速查

| 症状 | 优先检查 |
| --- | --- |
| 报“缺少材料” | `layers[].material` 是否拼错、是否漏写 `core:`、目标模组是否启用并在 `dependencies` 中声明 |
| 报“字段无效” | 是否把 `thickness_mm` 写进了 `shell_mm`、是否出现字段表之外的键 |
| 报“装甲板超出车间尺寸” | 如果是 `composite` 不会触发；检查是不是误写成了 `plate`，或 `plate` 的宽高厚超限 |
| 层顺序不对导致测试结果反直觉 | 逐层核对是否按“外→内”排列；不要把背板写在最外层 |

### 引用其他模组的材料

`mod.json` 中声明依赖：

```json
{
  "dependencies": {
    "awa.armor": ">=0.2.1"
  }
}
```

`content/Composites.json` 中引用材料：

```json
{
  "type": "composite",
  "id": "biancao.example:composite_with_awa",
  "op": "add",
  "data": {
    "name": "外部材料复合层",
    "shell_mm": 0,
    "layers": [
      { "material": "awa.armor:hha", "thickness_mm": 30 },
      { "material": "awa.armor:alumina_99", "thickness_mm": 60 },
      { "material": "awa.armor:rha", "thickness_mm": 40 }
    ]
  }
}
```

## 附加装甲板 plate

```json
{
  "type": "plate",
  "id": "biancao.example:demo_plate",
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
- `plate` 是附加板件，不是复合装甲层。需要超过 150 mm 的结构时，改用 `composite`。

## composite 与 plate 怎么选

| 需求 | 用哪个 |
| --- | --- |
| 单种新材料 | `armor` |
| 多种材料按层叠加、含陶瓷/间隙/背板 | `composite` |
| 车间里披挂的整块附加板，厚度 ≤150 mm | `plate` |
| 超过 150 mm 的复合结构 | `composite` |
| 只想复用已有材料做一层 | 写进 `composite.layers`，不要复制成一个新 `armor` |

## 校验与排错

| 错误 | 原因 |
| --- | --- |
| `缺少材料` | `layers[].material` 指向的材料未加载或 id 拼错 |
| `装甲板超出车间尺寸` | `plate` 的宽/高/厚超过上限 |
| `字段无效` | 写了字段表中没有的字段 |
| `未声明依赖` | 修改或引用了其他模组的内容，但未写入 `dependencies` |

## 调参记录与平衡检查

做材料平衡时，建议每次只改一个维度并记录测试条件，避免把防护、质量、耐久混在一起调：

| 记录项 | 示例 | 说明 |
| --- | --- | --- |
| 条目 id | `biancao.armor:hha` | 固定 id 便于回滚 |
| `base` | `core:hard` | 记录继承的原版模板 |
| `protection` | `[1.35, 1.05, 1.10]` | 依次记动能 / 破甲 / 高爆 |
| `density_kg_m3` | `7850` | 只影响装甲质量，不直接增加防护 |
| `durability` | `1.20` | 只表示抗多发表现，不代表厚度 |
| 测试条件 | 同厚度、同入射角、同弹种 | 只改一个变量 |
| 观察结果 | 击穿/未击穿、寿命、质量变化 | 记录到设计笔记，不写进玩家 README |

常见平衡问题：

- 把 `density_kg_m3` 调高当成“更硬”：不会提升 `protection`，只会增加质量负担。
- 把 `durability` 当成附加厚度：它不改变防护向量，只影响抗多发表现。
- 用 `plate` 做超过 150 mm 的复合结构：应改用 `composite`，`plate` 的 150 mm 上限是硬校验。
- 只改 `base` 却忘了覆盖 `protection`：派生材料可能继承原型数值，实际表现与预期不符。
- 把 `composite.layers` 顺序写反：按“外→内”记录，方便对照测试差异。

## 设计检查清单

- [ ] `armor.base` 是合法的 `core:` 护甲模板
- [ ] 新护甲 id 属于本包命名空间，未覆盖原版
- [ ] `protection` 三项都 ≥0，顺序是动能/破甲/高爆
- [ ] `composite.layers` 非空，每层 `thickness_mm >0`
- [ ] 引用的模组材料已在 `dependencies` 中声明
- [ ] `plate` 宽 ≤7.1、高 ≤3.9、厚 ≤150
- [ ] 自定义 `model` 路径存在且安全
