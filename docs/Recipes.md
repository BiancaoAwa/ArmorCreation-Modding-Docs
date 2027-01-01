# 常见做法

下面示例都以 `biancao.example` 为包 id；直接复制时记得替换成自己的 id。

## 1. 新增材料 + 自用复合装甲 + 附加板

`mod.json`：

```json
{
  "id": "biancao.example",
  "name": "示例装甲包",
  "authors": ["Biancao Awa"],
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

`content/Composites.json`：

```json
{
  "type": "composite",
  "id": "biancao.example:duplex_array",
  "op": "add",
  "data": {
    "name": "双相钢复合层",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 30 },
      { "material": "core:ceramic", "thickness_mm": 60 },
      { "material": "biancao.example:duplex_steel", "thickness_mm": 40 }
    ]
  }
}
```

`content/Plates.json`：

```json
{
  "type": "plate",
  "id": "biancao.example:duplex_plate",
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
  "id": "biancao.example",
  "name": "外部材料示例",
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "dependencies": {
    "awa.armor": ">=0.2.1"
  },
  "game_version": ">=0.71.0"
}
```

`content/Composites.json`：

```json
{
  "type": "composite",
  "id": "biancao.example:awa_array",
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

要点：目标模组必须已安装并启用；`dependencies` 版本要满足目标包实际版本；缺任一条件时报“缺少材料”或依赖错误。

## 3. 超过 150 mm 的复合结构

`content/Composites.json`：

```json
{
  "type": "composite",
  "id": "biancao.example:thick_array",
  "op": "add",
  "data": {
    "name": "厚复合结构",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 40 },
      { "material": "core:ceramic", "thickness_mm": 80 },
      { "material": "core:air", "thickness_mm": 20 },
      { "material": "core:rolled", "thickness_mm": 60 }
    ]
  }
}
```

总厚 `40 + 80 + 20 + 60 = 200 mm`。`composite` 的模组校验没有总厚上限；只有 `plate` 限 150 mm。

## 4. 做一个 150 mm 附加板

```json
{
  "type": "plate",
  "id": "biancao.example:max_plate",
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
  "id": "biancao.patch",
  "name": "装甲材料补丁",
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "dependencies": {
    "awa.armor": ">=0.2.1"
  },
  "game_version": ">=0.71.0"
}
```

`content/Patches.json`：

```json
{
  "type": "armor",
  "id": "awa.armor:rha",
  "op": "patch",
  "data": {
    "durability": 1.02
  }
}
```

要点：目标必须在 `dependencies` 中声明；`patch` 只合并列出的字段；不要重复定义整个条目。若目标包未安装，补丁包会被阻止加载。

## 7. 最小 API 2 测距仪

完整示例见 [API 2 与 Lua](Api2.md) 的“最小 Lua 示例”。关键点：

- `api_version` 与 `schema_version` 都是 `2`；
- `capabilities` 包含 `lua`、`hud`、`observe`；
- `script` 指向 `scripts/Main.lua`；
- 设备条目 `id` 属于本包命名空间；
- `model` 必须是真实存在的包内 `glb/gltf`。

## 8. 替换原版资源（assets_redirects）

想换掉原版某个声音或贴图、但不改原版条目字段时，在 `mod.json` 加资源重定向：

```json
{
  "id": "biancao.example",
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
  "id": "biancao.example:template_steel",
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

- `template` 只引用 `official.base_lib` 的模板；官方现成模板包括 `crew`、`roof`、`steel`、`camo`、`instrument`、`gun`、`armor`；
- 写出的字段仍必须在目标类型字段表中，模板只补“未写字段”，不会允许额外字段；
- 不同游戏版本提供的模板字段可能不同；使用前在开发者面板或官方库核对，模板补不齐时仍会报 `缺少 data.xxx`。

## 10. 复合层使用小数厚度与外壳厚度

厚度允许小数，`shell_mm` 也可以是非零小数；`composite` 仍不受附加板 150 mm 上限约束：

```json
{
  "type": "composite",
  "id": "biancao.example:precision_array",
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

要点：`shell_mm` 是外壳厚度字段，不是新材料；每层 `thickness_mm` 必须 `>0`；`layers` 不能为空。
