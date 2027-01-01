# 内容条目

## 文件位置与格式

`content/**/*.json` 与 `patches/**/*.json` 都会递归扫描，按路径排序加载。每个文件可以是单个条目对象，也可以是条目数组。

```json
[
  {
    "type": "armor",
    "id": "biancao.example:duplex_steel",
    "op": "add",
    "data": {
      "base": "core:rolled",
      "name": "双相钢示例",
      "protection": [1.08, 1.02, 1.06]
    }
  }
]
```

| 键 | 说明 |
| --- | --- |
| `type` | 条目类别，必须在 `fields.json` 中；完整列表见[条目类型与字段速查](reference-fields.md) |
| `id` | `^[a-z0-9_.]+:[A-Za-z0-9_.-]+$`；`core:` 是原版条目；新增条目必须用自己的 `<id>:条目名` |
| `op` | `add`（默认）、`patch`、`replace`、`remove` |
| `data` | 字段对象；`remove` 时可省略，缺省按 `{}` 处理 |
| `template` | 可选，引用官方 `official.base_lib` 模板补齐未写字段；需要在 `dependencies` 中声明 `official.base_lib` |

## 操作语义

| op | 语义 | 限制 |
| --- | --- | --- |
| `add` | 新增条目 | owner 必须是本模组 id，不能重复；id 只能属于本包命名空间 |
| `patch` | 在已有对象上合并 `data`，只改写的字段 | 目标必须已存在：`core:`、自己或依赖包的条目 |
| `replace` | 丢弃原对象，用 `data` 新建对象替代 | 只能替换自己的、`core:` 或 `dependencies` 中依赖包的条目 |
| `remove` | 标记 `{"removed": true}` | 不校验字段；之后引用它的条目会报缺件（如机枪的 `ammo`、复合装甲的 `layers[].material`） |

跨包修改只允许 `core:`、自己或 `dependencies` 中声明的包。`optional_dependencies` 不是修改授权。`add` 永远不能写进别人的命名空间。

## 继承与模板

- `base`：多数类型支持，必须填 `core:` 下已存在的原版 id。新条目以 `base` 对应的原版对象为模板，再用 `data` 覆盖字段。
- `template`：第三方条目用 `template` 引用 `official.base_lib` 的官方模板；需要在 `dependencies` 里声明 `official.base_lib`，且字段必须在目标类型的 `fields.json` 中存在。护甲类可用 `official.base_lib:armor` 一类模板。
- 不写 `base` 的独立 `missile` 是一种例外，仅 API 2 支持。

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

写了不在 `fields.json` 中的字段会直接报错。

`data` 顶层字段值可以写成 `{"setting": "配置键"}`，加载时替换为当前配置值。如果条目类型不属于 LOCAL 类（`template voice audio music crew_look crew_head theme livery decal fx`），引用非同步配置会被拒绝。

## 资源字段

`model`、`flight_model`、`icon`、`avatar`、`portrait`、`texture`、`preview`、`minimap`、`heightfield`、`surface_mask`、`sound`、`motor_sound`、`layout` 等资源字段必须写包内相对路径，文件必须存在并通过安全路径校验。

- 图片：`png`、`jpg`、`webp`
- 模型：`glb`、`gltf`
- 声音：`ogg`、`wav`、`mp3`
- `layout`：`.json`

API 2 会实际加载 `model`、`flight_model`、`icon`、`sound`、`motor_sound`：模型必须是 PackedScene，含 1~256 个非空 `MeshInstance3D`；glTF 外部 `uri` 必须内嵌为 `data:`；`extensionsUsed` 只允许 `KHR_materials_unlit`、`KHR_texture_transform`、`KHR_materials_emissive_strength`。任一边大于 2048 的大贴图只警告，不拒绝。

## 命名空间示例

```json
{
  "type": "armor",
  "id": "core:rolled",
  "op": "patch",
  "data": { "durability": 1.05 }
}
```

- `biancao.example:xxx`：只能由 `biancao.example` 新增或替换。
- `core:xxx`：原版条目；补丁可改，但会影响所有以它为 `base` 的派生条目。
- `awa.armor:xxx`：只有声明 `dependencies` 包含 `awa.armor` 的包才能修改。

## 下一步

- 护甲、复合装甲、附加板的具体字段：[护甲、复合装甲与附加板](armor-composite-plate.md)
- 全部 `type` 与字段：[条目类型与字段速查](reference-fields.md)
- 原版 id：[原版 core id 速查](core-ids.md)
