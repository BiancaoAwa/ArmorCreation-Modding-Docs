# 快速开始

## 两种模组

| | API 1 数据包 | API 2 数据包 / Lua 包 |
| --- | --- | --- |
| `api_version` / `schema_version` | 均为 `1` | 均为 `2` |
| 能做什么 | 新增、覆盖、删除、修改数据条目 | 数据条目 + `device`、`launcher`、独立 `missile`、`component`、`service`、`event` + 可选 Lua |
| `capabilities` | 不允许出现 | 数组，元素取自 `lua input hud observe animate sound fx events persist impulse fire` |
| `script` | 不允许 | 声明 `lua` 权限时必须有，指向 `scripts/xxx.lua`；没有 `lua` 时不允许写 |
| 联机 | 可以 | 含 Lua 脚本或活动设备组件时仅离线；无脚本、无活动设备组件的 API 2 数据包可联机 |

只改数值、加材料、加复合装甲或附加板，用 API 1 即可。

## 安装位置

```text
%APPDATA%\Godot\app_userdata\装甲造物\mods\
├─ profiles.json                 # 启用的模组、命名组合、快捷键、面板位置
├─ configs\<id>.json             # 模组配置当前值
├─ installed\<id>\               # 第三方模组安装目录，目录名必须等于 mod.json 的 id
│  ├─ mod.json
│  ├─ content\**\*.json          # 数据条目
│  ├─ patches\**\*.json          # 补丁条目，和 content 一起按路径排序加载
│  ├─ scripts\main.lua           # 仅 API 2 + Lua
│  └─ preview.png 等资源
├─ storage\<owner>\<hash>.json   # 脚本持久化数据
└─ diagnostics.json              # 启动参数 -- --mod-report 时输出
```

官方内置包 `official.base_lib`、`official.config_ui`、`official.compat_pack` 位于游戏 `res://mods/official/`，不占 `installed`。

改包、换包或切换启用组合后，需要完全退出并重启游戏才生效。

## 最小护甲模组

目录结构：

```text
biancao.example/
├─ mod.json
└─ content\
   └─ armor.json
```

`mod.json`：

```json
{
  "id": "biancao.example",
  "name": "示例护甲",
  "authors": ["Biancao Awa"],
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "category": "示例",
  "description": "最小护甲模组示例",
  "tags": ["示例"],
  "game_version": ">=0.71.0"
}
```

`content/armor.json`：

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

这里的 `protection` 依次是动能、破甲、高爆三轴防护系数；`base` 选择继承的原版护甲模板。

## 安装与验证

1. 把整个 `biancao.example` 文件夹放入 `installed\`，或用 ModKit 打包成 `.aemod` 后在游戏 MOD 管理器导入。
2. 在 MOD 管理器启用 `biancao.example`。
3. 重启游戏。
4. 打开 **MOD 管理器 → 开发者** 查看 `errors` 与 `stats`，确认没有报错。

也可以把包直接交给游戏导入：MOD 管理器支持导入 `*.aemod`、`*.aemodpack`、`*.zip` 等格式，导入后不会自动勾选启用。

## 下一步

- 写完整清单：[mod.json 清单](manifest.md)
- 查条目操作：[内容条目](content.md)
- 做材料、复合装甲与附加板：[护甲、复合装甲与附加板](armor-composite-plate.md)
- 查全部字段：[条目类型与字段速查](reference-fields.md)
