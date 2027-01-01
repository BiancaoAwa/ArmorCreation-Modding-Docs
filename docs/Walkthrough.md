# 完整实战：从零做一个可配置装甲包

用一个完整的 API 1 模组 `example.armorpack` 串起清单、材料、复合装甲、附加板、配置项、文档、校验、打包、安装与升级。本页是示例流程，目录组织、文档写法、发布与升级步骤都只是建议，可按自己的项目安排调整；游戏校验规则以对应规范页为准。

## 目标

- 包 id：`example.armorpack`
- 版本：`0.1.0`
- API：`1` / schema：`1`
- 内容：
  - 两种材料：`duplex_steel`（钢）、`cermet`（金属陶瓷）
  - 一套 150 mm 复合装甲 `heavy_array`
  - 一块 25 mm 附加板 `duplex_plate`
  - 配置项 `durability_mul`：调整 `duplex_steel` 的耐久系数

## 1. 目录结构

```text
example.armorpack/
├─ mod\
│  ├─ mod.json
│  └─ content\
│     ├─ Armor.json
│     ├─ Composites.json
│     └─ Plates.json
├─ dist\
├─ example.armorpack-0.1.0-README.md
└─ example.armorpack-0.1.0-CHANGELOG.md
```

## 2. 写 mod.json

```json
{
  "id": "example.armorpack",
  "name": "示例装甲包",
  "authors": ["示例作者"],
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "category": "装甲",
  "description": "示例：材料、复合装甲、附加板与耐久配置项。",
  "tags": ["示例", "armor"],
  "game_version": ">=0.71.0",
  "settings": {
    "durability_mul": {
      "type": "number",
      "default": 1.0,
      "min": 0.5,
      "max": 2.0,
      "step": 0.05,
      "label": "双相钢耐久倍率",
      "group": "平衡",
      "sync": true
    }
  }
}
```

说明：

- `settings` 使用 `official.config_ui`；官方内置默认启用该包，若被停用则配置项会报错。
- `sync` 为 `true`，所以装甲条目引用该配置不会触发“同步内容不可引用本地配置”。
- 配置值保存在 `mods/configs/example.armorpack.json`，修改后重启生效。

## 3. 写护甲材料

`content/Armor.json`：

```json
[
  {
    "type": "armor",
    "id": "example.armorpack:duplex_steel",
    "op": "add",
    "data": {
      "base": "core:rolled",
      "name": "双相钢示例",
      "color": "#7f8b86",
      "density_kg_m3": 7850,
      "protection": [1.08, 1.02, 1.06],
      "durability": { "setting": "durability_mul" }
    }
  },
  {
    "type": "armor",
    "id": "example.armorpack:cermet",
    "op": "add",
    "data": {
      "base": "core:ceramic",
      "name": "金属陶瓷示例",
      "color": "#6f7378",
      "density_kg_m3": 6200,
      "protection": [1.32, 0.86, 0.62],
      "durability": 0.7
    }
  }
]
```

要点：

- 两种材料都以 `core:` 原版材料为 `base`，不覆盖原版。
- `durability` 是顶层字段，可以直接用 `{"setting": "durability_mul"}` 读取配置。
- 防护向量依次为动能、破甲、高爆；密度只影响质量。

## 4. 写复合装甲与附加板

`content/Composites.json`：

```json
{
  "type": "composite",
  "id": "example.armorpack:heavy_array",
  "op": "add",
  "data": {
    "name": "示例重型复合装甲",
    "shell_mm": 0,
    "layers": [
      { "material": "example.armorpack:duplex_steel", "thickness_mm": 30 },
      { "material": "core:ceramic", "thickness_mm": 60 },
      { "material": "core:air", "thickness_mm": 20 },
      { "material": "example.armorpack:duplex_steel", "thickness_mm": 40 }
    ]
  }
}
```

`content/Plates.json`：

```json
{
  "type": "plate",
  "id": "example.armorpack:duplex_plate",
  "op": "add",
  "data": {
    "name": "双相钢附加板",
    "width_m": 1.8,
    "height_m": 1.4,
    "thickness_mm": 25
  }
}
```

说明：

- 复合层总厚 `30 + 60 + 20 + 40 = 150 mm`，正好是车间可用复合方案的上限；层数 4（≤12）、每层 ≥2 mm、`shell_mm = 0`，可以合法保存与试车。超过 150 mm 的整体结构应改用基础结构装甲（`8~300 mm`）或模块化装甲，而不是加厚 `composite`。
- 同包材料可直接在 `layers[].material` 中引用。
- 附加板宽 1.8 ≤7.1、高 1.4 ≤3.9、厚 25 ≤150。

## 5. 写 README 与 CHANGELOG

`example.armorpack-0.1.0-README.md`：

```markdown
# 示例装甲包（example.armorpack）

- 版本：`0.1.0`
- 作者：示例作者
- 适用游戏：`>=0.71.0`
- 安装：游戏 → MOD 管理器 → 导入 `example.armorpack-0.1.0.aemod` → 启用 → 重启

## 内容

- 两种装甲材料：双相钢、金属陶瓷
- 一套 150 mm 复合装甲
- 一块 25 mm 附加板
- 配置项：双相钢耐久倍率 `durability_mul`（0.5~2.0，默认 1.0）
```

`example.armorpack-0.1.0-CHANGELOG.md`：

```markdown
# 更新日志

## 0.1.0

- **新增** 两种装甲材料
- **新增** 一套 150 mm 复合装甲
- **新增** 一块 25 mm 附加板
- **新增** 双相钢耐久配置项
```

README/CHANGELOG 建议放在 `mod/` 外，不进入 `.aemod`；也可以按自己的发布方式组织这些文档。

## 6. 校验与打包

```text
python modkit.py check example.armorpack\mod
python modkit.py pack  example.armorpack\mod --out example.armorpack\dist
```

检查通过后得到 `example.armorpack\dist\example.armorpack-0.1.0.aemod`。

## 7. 安装与测试

1. 导入 `.aemod`，确认安装。
2. 在 MOD 管理器启用 `example.armorpack`。
3. 重启游戏。
4. 打开 **MOD 管理器 → 开发者**，确认 `errors` 为空。
5. 在配置界面把 `durability_mul` 改为 `1.20`，重启，确认双相钢耐久随配置变化。
6. 在装甲编辑器/载具设计里检查材料、复合层与附加板都出现。

## 8. 升级到 0.2.0

假设新增一种材料并修改复合层：

1. 在 `mod.json` 把 `version` 改为 `0.2.0`。
2. 在 `content/Armor.json` 增加新条目，比如 `example.armorpack:new_alloy`。
3. 修改 `content/Composites.json` 的层，或新增第二套复合装甲。
4. 更新 `example.armorpack-0.2.0-CHANGELOG.md`。
5. 重新 `check`、`pack`，在旧存档环境导入升级，确认旧内容仍可读。
6. 发布新 `.aemod`，更新发布仓库 README 的版本号与下载文件名。

升级注意事项：

- 不要更改旧条目的 `id`；旧存档、复合层和附加板都依赖它。
- 只加字段、不改变既有字段语义时，通常不需要提高 `api_version`。
- 若新版本依赖其他模组的新材料，同时更新 `dependencies` 的版本下界。
- 如果要改 `game_version`，只改下界，不加上界。

## 9. 发布前自检建议

以下只是建议核对项，可按需要增删：

- [ ] `mod.json` 的 `id` 与目录名一致
- [ ] 版本号、README、CHANGELOG 三处一致
- [ ] 所有新条目 id 属于本包命名空间
- [ ] `durability_mul` 在 `mod.json` 的 `settings` 中声明
- [ ] 复合层材料 id 全部存在
- [ ] `check`、`pack` 通过
- [ ] 干净环境导入、启用、重启后无 `errors`
