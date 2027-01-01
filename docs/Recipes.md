# 常见做法

下面示例都以 `example.pack` 为包 id；直接复制时记得替换成自己的 id。

## 1. 新增材料 + 自用复合装甲 + 附加板

`mod.json`：

```json
{
  "id": "example.pack",
  "name": "示例装甲包",
  "authors": ["示例作者"],
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "category": "示例",
  "description": "示例：材料、复合装甲与附加板",
  "tags": ["示例", "armor"],
  "game_version": ">=0.71.0"
}
```

`content/Armor.json`：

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

`content/Composites.json`：

```json
{
  "type": "composite",
  "id": "example.pack:duplex_array",
  "op": "add",
  "data": {
    "name": "双相钢复合层",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 30 },
      { "material": "core:ceramic", "thickness_mm": 60 },
      { "material": "example.pack:duplex_steel", "thickness_mm": 40 }
    ]
  }
}
```

`content/Plates.json`：

```json
{
  "type": "plate",
  "id": "example.pack:duplex_plate",
  "op": "add",
  "data": {
    "name": "双相钢附加板",
    "width_m": 2.0,
    "height_m": 1.5,
    "thickness_mm": 30
  }
}
```

要点：同包材料可以直接在 `layers[].material` 引用；`plate` 的宽/高/厚不能超过 7.1/3.9/150。

## 2. 引用其他模组的材料

`mod.json`：

```json
{
  "id": "example.pack",
  "name": "外部材料示例",
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "dependencies": {
    "other.armor": ">=0.2.1"
  },
  "game_version": ">=0.71.0"
}
```

`content/Composites.json`：

```json
{
  "type": "composite",
  "id": "example.pack:external_array",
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

要点：目标模组必须已安装并启用；`dependencies` 版本要满足目标包实际版本；缺任一条件时报“缺少材料”或依赖错误。

## 3. 做到 150 mm 上限的复合结构

`content/Composites.json`：

```json
{
  "type": "composite",
  "id": "example.pack:max_array",
  "op": "add",
  "data": {
    "name": "满额复合结构",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 35 },
      { "material": "core:ceramic", "thickness_mm": 65 },
      { "material": "core:air", "thickness_mm": 15 },
      { "material": "core:rolled", "thickness_mm": 35 }
    ]
  }
}
```

总厚 `35 + 65 + 15 + 35 = 150 mm`，正好是车间可用复合方案的上限：层数 `1~12`、每层 `≥2 mm`、`shell_mm` 为 `0` 或 `2~32 mm`、总厚 `2×shell_mm + Σ层厚 ≤150 mm`。内容加载时的校验较宽松，但超过这些范围的方案在车间布置后无法作为合法设计保存或进入试车；需要超过 150 mm 的整体结构时，应改用基础结构装甲（`8~300 mm`）或模块化装甲，而不是继续加厚 `composite`。

## 4. 做一个 150 mm 附加板

```json
{
  "type": "plate",
  "id": "example.pack:max_plate",
  "op": "add",
  "data": {
    "name": "150 mm 附加板",
    "width_m": 2.4,
    "height_m": 1.8,
    "thickness_mm": 150
  }
}
```

`thickness_mm: 150` 是上限；超过会报“装甲板超出车间尺寸”。自定义模型可加 `"model": "Models/Plate.glb"`，但文件必须存在。

## 5. 给原版或多个材料做全局补齐

```json
{
  "type": "armor",
  "id": "core:rolled",
  "op": "patch",
  "data": { "durability": 1.05 }
}
```

这会修改所有以 `core:rolled` 为 `base` 的派生材料。若只想改自己新增的一种材料，不要 `patch` 原版，改为在新增条目的 `data` 里写目标值。

## 6. 给另一个模组的条目打补丁

`mod.json`：

```json
{
  "id": "example.patch",
  "name": "装甲材料补丁",
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "dependencies": {
    "other.armor": ">=0.2.1"
  },
  "game_version": ">=0.71.0"
}
```

`content/Patches.json`：

```json
{
  "type": "armor",
  "id": "other.armor:steel_panel",
  "op": "patch",
  "data": {
    "durability": 1.02
  }
}
```

要点：目标必须在 `dependencies` 中声明；`patch` 只合并列出的字段；不要重复定义整个条目。若目标包未安装，补丁包会被阻止加载。

## 7. 最小 API 2 测距仪

完整示例见 [API 2 实战配方](Api2Recipes.md) 的“配方 2：旋转测距仪”。关键点：

- `api_version` 与 `schema_version` 都是 `2`；
- `capabilities` 包含 `lua`、`hud`、`observe`；
- `script` 指向 `scripts/Main.lua`；
- 设备条目 `id` 属于本包命名空间；
- `model` 必须是真实存在的包内 `glb/gltf`。

## 8. 替换原版资源（assets_redirects）

想换掉原版某个声音或贴图、但不改原版条目字段时，在 `mod.json` 加资源重定向：

```json
{
  "id": "example.pack",
  "name": "资源替换示例",
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "assets_redirects": {
    "res://assets/sounds/engine_diesel.ogg": "Audio/EngineDiesel.ogg"
  },
  "game_version": ">=0.71.0"
}
```

要点：

- key 必须是 `res://assets/...` 原版路径，value 是包内相对路径；
- 两者扩展名必须相同，目标文件必须存在且通过路径安全检查；
- 只用于替换声音、贴图等原版资源，不能用来绕过字段校验或引用包外文件；
- 修改后重启游戏，并在开发者面板确认没有 `资源缺失`。

## 9. 用官方模板补齐字段（template）

`official.base_lib` 提供官方模板，第三方条目可以用 `template` 引用，未写的字段由模板补齐。`mod.json` 需要声明依赖：

```json
{
  "dependencies": {
    "official.base_lib": ">=1.0.0"
  }
}
```

条目示例：

```json
{
  "type": "armor",
  "id": "example.pack:template_steel",
  "op": "add",
  "template": "official.base_lib:armor",
  "data": {
    "name": "模板示例钢",
    "base": "core:rolled",
    "protection": [1.06, 1.00, 1.02]
  }
}
```

要点：

- `template` 只引用 `official.base_lib` 的模板；官方库条目本身的 `type` 是 `template`，仅官方库可声明，第三方只通过条目的 `template` 字段引用；
- 写出的字段仍必须在目标类型字段表中，模板只补“未写字段”，不会允许额外字段；
- 不同游戏版本提供的模板字段可能不同；使用前在开发者面板或官方库核对，模板补不齐时仍会报 `缺少 data.xxx`。

`0.81.0` 的 `official.base_lib` 提供 7 个现成模板：

| 模板 id | 补齐字段 | 说明 |
| --- | --- | --- |
| `official.base_lib:crew` | `bones` | 乘员骨骼列表（17 个骨骼名） |
| `official.base_lib:roof` | `offset_m` | 车顶附件偏移向量 |
| `official.base_lib:steel` | `color`、`metallic` | 钢质外观基准 |
| `official.base_lib:camo` | `color` | 迷彩基色 |
| `official.base_lib:instrument` | `color` | 仪表配色 |
| `official.base_lib:gun` | `base` | 机枪模板，默认 `core:mg_0` |
| `official.base_lib:armor` | `base` | 护甲模板，默认 `core:rolled` |

模板只补齐它声明的字段；例如 `armor` 模板只补 `base`，`name`、`protection` 等仍需在 `data` 中写清楚。

## 10. 复合层使用小数厚度与外壳厚度

厚度允许小数，`shell_mm` 也可以是非零小数，但两侧外壳仍计入总厚度；整个方案必须满足 `2×shell_mm + Σ层厚 ≤150 mm`、每层 `≥2 mm`、层数 `1~12`、`shell_mm` 为 `0` 或 `2~32 mm`：

```json
{
  "type": "composite",
  "id": "example.pack:precision_array",
  "op": "add",
  "data": {
    "name": "小数厚度复合层",
    "shell_mm": 12.5,
    "layers": [
      { "material": "core:hard", "thickness_mm": 27.5 },
      { "material": "core:ceramic", "thickness_mm": 47.5 },
      { "material": "core:rolled", "thickness_mm": 32.5 }
    ]
  }
}
```

要点：示例总厚为 `2×12.5 + 27.5 + 47.5 + 32.5 = 132.5 mm`，符合 150 mm 上限。`shell_mm` 是两侧各一层同厚轧制钢的**单片**厚度，不是新材料，也不是不计入总厚的附加项；每层 `thickness_mm` 必须 `≥2 mm`，`layers` 必须有 1~12 层。

## 11. 用 `settings` 做可调材料

`mod.json` 片段：

```json
{
  "id": "example.tunable",
  "name": "可调材料示例",
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "settings": {
    "durability_mul": {
      "type": "number",
      "default": 1.0,
      "min": 0.5,
      "max": 2.0,
      "step": 0.05,
      "label": "耐久倍率",
      "group": "平衡",
      "sync": true
    }
  }
}
```

`content/Armor.json`：

```json
{
  "type": "armor",
  "id": "example.tunable:duplex_steel",
  "op": "add",
  "data": {
    "base": "core:rolled",
    "name": "可调双相钢",
    "protection": [1.08, 1.02, 1.06],
    "durability": { "setting": "durability_mul" }
  }
}
```

要点：

- 配置键必须匹配 `^[a-z][a-z0-9_]*$`；`number` 必须有有限数 `min`、`max`，`step` 默认 1 且 `>0`，`default` 在范围内。
- 使用 `settings` 需要启用 `official.config_ui`；配置值保存在 `mods/configs/<id>.json`，修改后需重启。
- `armor` 不是 LOCAL 内容，引用的配置必须 `sync: true`（默认值）；`sync: false` 只供 LOCAL 类内容使用。

## 12. 用 `remove` 下线自己的条目

```json
{
  "type": "armor",
  "id": "example.pack:old_steel",
  "op": "remove"
}
```

要点：

- `remove` 只标记 `{"removed": true}`，不校验字段；`data` 可省略。
- 它是破坏性操作：旧存档、复合层的 `layers[].material`、机枪的 `ammo`、以它为 `base` 的条目都可能引用它。删除前先搜索本包与依赖本包的模组。
- 不能 `remove` 未声明的第三方条目；要改 `core:` 或其他依赖包，目标必须在 `dependencies` 中声明。
- 如果只是替换数值，优先用 `patch` 或新增条目，不要删除旧条目。

## 13. 给设备声明可调参数（`parameters`）

API 2 设备可以用 `parameters` 声明随设备保存的参数，结构同 `settings`：

```json
{
  "type": "device",
  "id": "example.rangefinder:scope",
  "op": "add",
  "data": {
    "name": "激光测距仪",
    "category": "观瞄",
    "model": "Models/Scope.glb",
    "size_m": [0.15, 0.12, 0.2],
    "mass_kg": 3.5,
    "vehicles": ["tank"],
    "parameters": {
      "range_m": {
        "type": "number",
        "default": 300,
        "min": 50,
        "max": 1200,
        "step": 10,
        "label": "测距范围"
      }
    },
    "components": [
      { "type": "display", "text": "测距 {distance}" },
      { "type": "sensor" }
    ]
  }
}
```

要点：

- 键必须匹配 `^[a-z][a-z0-9_]{0,31}$`，最多 24 个字段定义；每项与 `settings` 同款结构，`default` 必须通过校验。
- 脚本通过 `ctx.params` 读取当前设备的参数，例如 `ctx.params.range_m`。
- 这只是参数声明示例，`Models/Scope.glb` 必须替换为包内真实存在、通过模型校验的 `glb/gltf`；否则会报“资源缺失”。
- `parameters` 不是 `settings`：前者属于设备条目并进入 `ctx.params`，后者是清单级配置并进入 `ctx.settings`。
