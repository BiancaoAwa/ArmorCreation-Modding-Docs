# 护甲、复合装甲与附加板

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

原版护甲模板：

| base | 原型 |
| --- | --- |
| `core:rolled` | 均质轧制装甲钢（RHA） |
| `core:hard` | 高硬度装甲钢（HHA） |
| `core:cast` | 铸钢 |
| `core:ceramic` | 防弹陶瓷 |
| `core:fiber` | 纤维复合材料 |
| `core:aluminum` | 铝合金 |
| `core:elastic` | 弹性/橡胶类材料 |
| `core:air` | 空气/间隙层 |

- 原版轧制钢基准为 `1.00 / 1.00 / 1.00`。
- `base` 影响继承的时代与材料族，新条目应以最接近的原版模板为 `base`，再用 `data` 覆盖。
- 修改 `core:rolled` 等原版条目会影响所有以它为 `base` 的派生材料；只想新增材料时不要再 `patch` 原版条目。

## 复合装甲 composite

```json
{
  "type": "composite",
  "id": "biancao.example:demo_array",
  "op": "add",
  "data": {
    "name": "示例复合装甲",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 30 },
      { "material": "core:ceramic", "thickness_mm": 60 },
      { "material": "core:rolled", "thickness_mm": 40 }
    ]
  }
}
```

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `name` | 非空字符串 | 显示名 |
| `shell_mm` | ≥0 有限数 | 外壳厚度，可填 `0` |
| `layers` | 至少 1 层 | 每层 `{ "material": 字符串, "thickness_mm": >0 }` |

- `material` 可以写 `core:硬/陶瓷/钢/...`、无前缀的核心 id，或已加载模组的材料 id，例如 `awa.armor:steel_675`。
- 引用模组材料时，必须在 `dependencies` 里声明对应模组；否则报“缺少材料”。
- 模组复合装甲的 `catalog.validate` **没有 150 mm 总厚上限**；150 mm 是 `plate` 的上限。
- 复合层总厚由各层 `thickness_mm` 决定；可按现实结构做面板 + 陶瓷 + 背板 + 间隙层，不必受附加板尺寸限制。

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

超出车间尺寸会报“装甲板超出车间尺寸”。`plate` 是附加装甲板，不是复合装甲层；复合装甲请用 `composite`。

## 选型建议

- 只改系数：复制一个相近的原版模板作为 `base`，再改 `protection`。
- 做新型材料：`base` 选同族原型，`density_kg_m3`、`durability` 和 `protection` 分别对应密度、抗多发和三类威胁。
- 做复合结构：优先复用已加载材料 id 作为 `layers[].material`，不要把整块复合板伪装成一种 `armor` 材料。
- 做披挂装甲：用 `plate`，厚度上限 150 mm；需要更厚结构时改用 `composite`。
