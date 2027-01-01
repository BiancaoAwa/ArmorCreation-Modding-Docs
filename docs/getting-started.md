# 快速开始

## 先选 API

| | API 1 数据包 | API 2 数据包 / Lua 包 |
| --- | --- | --- |
| `api_version` / `schema_version` | 均为 `1` | 均为 `2` |
| 能力 | 只能改数据：新增、覆盖、删除、修改条目 | 数据条目 + `device`、`launcher`、独立 `missile`、`component`、`service`、`event` + 可选 Lua |
| 清单额外字段 | 无 | `capabilities`、`script`、`redistribute`、`uses_services`、`uses_events` |
| 脚本 | 不允许 | 声明 `capabilities` 含 `lua` 时必须有 `scripts/*.lua` |
| 联机 | 可以 | 含 Lua 脚本或活动设备组件时仅离线；无脚本、无活动设备组件的 API 2 数据包可联机 |
| 适用场景 | 装甲材料、复合装甲、附加板、枪械、发动机、地图、涂装等纯数据扩展 | 自定义设备、观瞄/传感器、脚本逻辑、独立弹种、发射架、服务与事件 |

只改数值、加材料、加复合装甲或附加板，用 API 1 即可。需要 Lua 或 API 2 专属条目时再用 API 2。

## 安装位置与目录结构

```text
%APPDATA%\Godot\app_userdata\装甲造物\mods\
├─ profiles.json                 # 启用列表、命名组合、快捷键、设备面板位置、安全启动
├─ configs\<id>.json             # 模组配置项当前值
├─ installed\<id>\               # 第三方模组安装目录，目录名必须等于 mod.json 的 id
│  ├─ mod.json                   # 清单，必需
│  ├─ content\**\*.json          # 数据条目，可放多个文件
│  ├─ patches\**\*.json          # 补丁条目，与 content 一起按路径排序加载
│  ├─ scripts\main.lua           # 仅 API 2 + lua
│  ├─ preview.png                # 清单里 preview 指向的预览图
│  └─ models\ / textures\ 等资源
├─ storage\<owner>\<hash>.json   # 脚本持久化数据（persist）
├─ drafts\                       # 缺件设计草稿，游戏自动生成，不属于模组包
└─ diagnostics.json              # 启动参数 -- --mod-report 时输出
```

- 官方内置包 `official.base_lib`、`official.config_ui`、`official.compat_pack` 位于游戏 `res://mods/official/`，不占 `installed`。
- 路径、文件名只使用英文和数字，避免空格、中文与 Windows 保留名。
- `content/` 与 `patches/` 都会递归扫描，按路径排序加载；文件名本身不决定类型，`type` 字段才决定条目类别。

## 最小护甲模组（API 1）

目录：

```text
biancao.example/
├─ mod.json
└─ content\
   └─ armor.json
```

### 1. 写 `mod.json`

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

- `id` 必须是 `作者.包名` 格式，目录名与它完全一致。
- `api_version` 与 `schema_version` 必须同时为 `1`。
- `game_version` 只写最低兼容下界，不写上界。

### 2. 写 `content/armor.json`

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

- `id` 的冒号前必须是本包 `id`，新增条目不能写进 `core:` 或别人的命名空间。
- `base` 只接受 `core:` 原版护甲模板；这里继承 `core:rolled`（均质轧制装甲钢）。
- `protection` 三个数字依次为动能（AP/APDS/APFSDS）、破甲（HEAT）、高爆（HE/HESH）系数；原版轧制钢基准为 `1.00 / 1.00 / 1.00`。
- `density_kg_m3` 只影响装甲质量；`durability` 是结构耐久系数，反映抗多发表现。
- 未写的字段可由 `base` 的原版模板补齐；写了 `fields.json` 之外的字段会直接报错。

### 3. 校验与打包

用 ModKit：

```text
python modkit.py check biancao.example\mod
python modkit.py pack  biancao.example\mod --out biancao.example\dist
```

得到 `biancao.example\dist\biancao.example-0.1.0.aemod`。

### 4. 安装与启用

任选一种：

- 手动：把整个 `biancao.example` 目录放入 `%APPDATA%\Godot\app_userdata\装甲造物\mods\installed\biancao.example\`。
- 导入：在游戏 **MOD 管理器** 导入 `.aemod`，确认安装。
- ModKit：`python modkit.py install biancao.example\dist\biancao.example-0.1.0.aemod --enable`。

然后在 MOD 管理器勾选启用，完全退出并重启游戏。导入包不会自动勾选启用。

### 5. 验证

打开 **MOD 管理器 → 开发者**，查看 `errors` 与 `stats`。没有报错后，在装甲编辑器或载具设计里应能看到新材料。

## 加载顺序

1. 启动时读取 `profiles.json` 的 `enabled` 列表。
2. 按 `dependencies`、`load_before`、`load_after` 计算加载顺序；成环时报“循环依赖或排序冲突”。
3. 扫描每个包的 `content/**/*.json` 与 `patches/**/*.json`，按路径排序合并条目。
4. 执行 `add/patch/replace/remove`，做字段、资源与引用校验。
5. 通过后进入游戏；有错误的包会在开发者面板列出原因。

## 最小 API 2 包的区别

```json
{
  "id": "biancao.example",
  "name": "示例扩展",
  "version": "0.1.0",
  "api_version": 2,
  "schema_version": 2,
  "capabilities": ["hud", "observe"],
  "script": "scripts/main.lua",
  "redistribute": false,
  "game_version": ">=0.71.0"
}
```

- 如果只是加数据、不加脚本，`capabilities` 可以省略，或只写数据条目用到的权限；无脚本、无活动设备组件的 API 2 数据包仍可联机。
- `script` 与 `lua` 权限必须同时出现或同时不出现。
- 详细规则见 [API 2 与 Lua](api-2.md)。

## 下一步

- 跟一遍完整项目：[完整实战](walkthrough.md)
- 查清单全部字段：[mod.json 清单](manifest.md)
- 查条目操作与跨包规则：[内容条目](content.md)
- 做材料、复合装甲与附加板：[护甲、复合装甲与附加板](armor-composite-plate.md)
- 直接套用常见做法：[常见做法](recipes.md)
- 查全部字段：[条目类型与字段速查](reference-fields.md)
- 做地图或视觉/音频内容：[地图与布局](map-authoring.md)、[视觉、音频与本地内容](visuals-audio-locale.md)
