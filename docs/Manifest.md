# mod.json 清单

`mod.json` 放在模组根目录，声明包身份、兼容版本、加载关系、配置项和 API 2 能力。

## 最小清单

```json
{
  "id": "example.pack",
  "name": "示例扩展",
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1
}
```

只有这五个字段必填；其余字段按需添加。

## 必填字段

| 字段 | 规则 | 示例 |
| --- | --- | --- |
| `id` | `^[a-z][a-z0-9_]*(\.[a-z0-9_]+)+$`，长度 ≤64；第三方不能以 `official.` 开头；安装目录名必须与它一致 | `example.armor`、`other.armor` |
| `name` | 非空字符串 | `示例装甲材料模组` |
| `version` | `x.y.z`，三段数字，每段 ≤6 位 | `0.2.1` |
| `api_version` | `1` 或 `2` | `1` |
| `schema_version` | 必须与 `api_version` 相同 | `1` |

`id` 示例：

- 合法：`example.pack`、`other.armor`、`some_author.pack_2`
- 不合法：`Example.Example`、`example`、`example..example`、`official.anything`

每段只能使用小写字母、数字、下划线，不能为空；至少包含一个点，即“作者.包名”。

文档统一使用 `example.*` 与 `other.*` 作为通用占位包 id；`awa.armor` 只是真实第三方模组示例之一，任何模组都按同样的 `作者.包名` 规则引用，文档不依赖它。

## 可选字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `authors` | 字符串数组 | 作者列表 |
| `tags` | 字符串数组 | 标签 |
| `preview` | 字符串 | 包内 `png/jpg/webp` 相对路径，文件必须存在 |
| `game_version` | 字符串 | semver 规则，默认 `*`；本机游戏版本必须满足 |
| `category` | 字符串 | 分类 |
| `description` | 字符串 | 简介 |
| `changelog` | 字符串 | 更新日志 |
| `dependencies` | 对象 | 强依赖：`{ "作者.包": ">=1.0.0" }` |
| `optional_dependencies` | 对象 | 可选依赖：已安装才检查版本 |
| `incompatible` | 字符串数组 | 互斥模组 id，同时启用会报冲突 |
| `load_before` | 字符串数组 | 本包排在列表中的包之前 |
| `load_after` | 字符串数组 | 本包排在列表中的包之后 |
| `assets_redirects` | 对象 | 替换原版资源：`{ "res://assets/...": "包内相对路径" }` |
| `settings` | 对象 | 配置项声明 |

## 完整清单示例

下面是一个 API 1 包的可选字段全景；用不到的可整项删除，不要留空占位：

```json
{
  "id": "example.pack",
  "name": "示例扩展",
  "authors": ["示例作者"],
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "category": "示例",
  "description": "演示 mod.json 的常用可选字段",
  "changelog": "0.1.0：首次发布",
  "tags": ["示例", "armor"],
  "preview": "Preview.png",
  "game_version": ">=0.71.0",
  "dependencies": {},
  "optional_dependencies": {},
  "incompatible": [],
  "load_before": [],
  "load_after": [],
  "assets_redirects": {},
  "settings": {}
}
```

- `preview` 指向的文件必须存在，且只能是 `png/jpg/webp`；实际包中若没有预览图，请删除 `preview` 字段，不要保留占位路径。
- `dependencies` 等对象不使用时可以省略，不要写错类型（例如把数组写成字符串）。
- `assets_redirects` 的 key 固定以 `res://assets/` 开头，value 必须是包内相对路径且扩展名相同。
- 路径与文件名使用 ASCII 字母、数字、下划线和短横线；自定义文件建议 PascalCase，避免空格与 Windows 保留名。

### game_version

支持 `>=`、`>`、`<=`、`<`、`=`、`^`，空格表示 AND；`^` 按 semver 兼容规则。

| 写法 | 含义 |
| --- | --- |
| `*` | 任意版本（默认） |
| `>=0.71.0` | 0.71.0 及以上 |
| `>=0.71.0 <0.90.0` | 同时满足两个条件 |
| `^0.76.0` | 0.76.x 兼容范围 |

规则：只写不低于接口基线的下界，**不写上界**。本机版本不满足时包不会加载。

### dependencies 与 optional_dependencies

```json
{
  "dependencies": {
    "official.base_lib": ">=1.0.0",
    "other.armor": ">=0.2.1"
  },
  "optional_dependencies": {
    "other.partexpansion": ">=0.1.0"
  }
}
```

- `dependencies` 中的包必须全部安装且版本满足，否则阻止加载。
- `optional_dependencies` 只在已安装时检查版本；未安装不报错。
- API 2 的版本值必须是合法版本规则（`*`、比较式或 `^`）；API 1 只要求字符串。
- 跨包修改或引用其他包的条目，目标必须在 `dependencies` 中声明；`optional_dependencies` 不算修改授权。
- 引用官方模板 `official.base_lib` 时，要在 `dependencies` 中声明 `official.base_lib`。

### load_before 与 load_after

```json
{
  "load_before": ["other.armor"],
  "load_after": ["official.base_lib"]
}
```

- 元素必须是合法模组 id。
- 依赖与加载顺序不能成环；出现环时相关包报“循环依赖或排序冲突”。
- 仅在加载顺序有明确要求时填写；普通依赖优先用 `dependencies` 表达。

### incompatible

```json
{
  "incompatible": ["example.other_pack"]
}
```

同时启用互斥包会报冲突。被互斥的包 id 也必须是合法模组 id。

### assets_redirects

```json
{
  "assets_redirects": {
    "res://assets/sounds/engine_diesel.ogg": "Audio/EngineDiesel.ogg"
  }
}
```

- key 必须是 `res://assets/...` 原版路径，value 是包内相对路径。
- 扩展名必须相同，路径必须安全，目标文件必须存在。
- 适合替换声音、贴图等原版资源；不要用它绕过字段校验。

### preview

```json
{
  "preview": "Preview.png"
}
```

路径必须在包内，扩展名只能是 `png`、`jpg`、`webp`，文件必须存在。

## 配置项 settings

```json
{
  "settings": {
    "speed_mul": {
      "type": "number",
      "default": 1.0,
      "min": 0.5,
      "max": 2.0,
      "step": 0.1,
      "label": "速度倍率",
      "group": "平衡",
      "sync": true
    },
    "enabled": { "type": "bool", "default": true, "label": "开关" },
    "mode": { "type": "choice", "default": "标准", "options": ["标准", "硬核"], "label": "模式" },
    "note": { "type": "text", "default": "hi", "label": "文本" }
  }
}
```

| 键 | 规则 |
| --- | --- |
| 配置键名 | `^[a-z][a-z0-9_]*$` |
| `type` | `bool`、`text`、`choice`、`number` |
| `default` | 必须通过同类型校验 |
| `label`、`group` | 字符串，可省略，默认空串 |
| `sync` | 布尔，默认 `true`；联机时同步该配置 |

各类型约束：

- `bool`：`default` 为布尔值。
- `text`：`default` 为字符串，≤128 字符。
- `choice`：`default` 必须在 `options` 中；`options` 元素全部是字符串。
- `number`：必须有有限数 `min`、`max`；`step` 默认 `1` 且 `>0`；`default` 在 `min~max` 之间。

行为：

- 配置值保存在 `mods/configs/<id>.json`，修改后需要重启。
- 使用 `settings` 需要启用 `official.config_ui`。
- 只有 LOCAL 类内容（`template`、`voice`、`audio`、`music`、`crew_look`、`crew_head`、`theme`、`livery`、`decal`、`fx`）才能引用 `sync: false` 的配置；其他内容引用非同步配置会报“同步内容不可引用本地配置”。
- 条目 `data` 顶层可用 `{"setting": "配置键"}` 读取配置值；同样受 LOCAL 规则限制。

### 官方内置包

| 包 | 作用 | 与清单的关系 |
| --- | --- | --- |
| `official.base_lib` | 官方原版库与 `template` 模板来源 | 引用官方模板时，在 `dependencies` 中声明 `"official.base_lib": ">=1.0.0"` |
| `official.config_ui` | 配置项界面 | 使用 `settings` 时必须保持启用；官方内置默认已勾选 |
| `official.compat_pack` | 官方内置兼容包 | 由游戏自带，不占 `installed`；第三方不得使用 `official.` 前缀 |

三个官方包都位于游戏 `res://mods/official/`，不属于第三方安装目录。

### 配置项常见错误

| 错误 | 原因 | 修正 |
| --- | --- | --- |
| `配置项需要 official.config_ui` | 写了 `settings`，但未启用配置界面包 | 启用 `official.config_ui` 后重启 |
| `字段无效` / 配置键报错 | 配置键不是 `^[a-z][a-z0-9_]*$`，如含大写、连字符或点 | 改为小写字母、数字、下划线，首字符为字母 |
| 配置项类型非法 | `type` 不在 `bool/text/choice/number` 中 | 使用四种内置类型之一 |
| `default` 校验失败 | `text` 超 128 字符、`choice` 不在 `options` 中、`number` 不在 `min~max` 内 | 让默认值满足对应约束 |
| `step` 非法 | `number` 的 `step ≤0` 或不是有限数 | 改为有限正数，默认 `1` |
| `同步内容不可引用本地配置` | `sync: false` 的配置被非 LOCAL 条目引用 | 改为 `sync: true`，或只在 LOCAL 条目中使用 |

### 清单校验顺序

排查 `mod.json` 时按以下顺序看，前一步失败时不会进入后续加载：

1. JSON 是否 UTF-8 无 BOM 且可解析。
2. `id` 是否合法、目录名是否与 `id` 一致、是否误用 `official.` 前缀。
3. `version` 与 `game_version` 规则是否合法，当前游戏版本是否满足。
4. `api_version` 与 `schema_version` 是否一致且为 `1` 或 `2`。
5. `dependencies`、`optional_dependencies`、`incompatible` 是否满足。
6. `load_before`、`load_after` 是否与依赖形成环。
7. `settings` 是否合法、`official.config_ui` 是否启用。
8. API 2 的 `capabilities`、`script` 是否成对，`uses_services` / `uses_events` 是否可解析。

## API 2 额外字段

```json
{
  "api_version": 2,
  "schema_version": 2,
  "capabilities": ["lua", "hud", "observe", "input"],
  "script": "scripts/Main.lua",
  "redistribute": false,
  "uses_services": {},
  "uses_events": {}
}
```

| 字段 | 规则 |
| --- | --- |
| `capabilities` | 数组，元素取自 `lua`、`input`、`hud`、`observe`、`animate`、`sound`、`fx`、`events`、`persist`、`impulse`、`fire` |
| `script` | 路径 `scripts/` 前缀 + `.lua` 后缀，文件存在且 ≤64 KiB；必须与 `lua` 权限同时声明或同时不声明 |
| `redistribute` | 布尔，默认 `false`；为 `true` 时导出整合包才会把本包打进子包 |
| `uses_services` | `{ "作者.包:服务id": ">=1.0.0" }`，只能引用自己或 `dependencies` 包声明的服务 |
| `uses_events` | `{ "作者.包:事件id": ">=1.0.0" }`，只能引用自己或 `dependencies` 包声明的事件 |

能力用途：

| 能力 | 用途 |
| --- | --- |
| `lua` | 允许并运行 `script` 指定的 Lua 脚本 |
| `input` | 设备 `switch` 组件、HUD 按钮与 `input` 事件 |
| `hud` | HUD 文本、进度条与 `text`/`bar` 返回 |
| `observe` | 传感器测距、`ctx.distance` 与 `query` |
| `animate` | 旋转组件与 `yaw` 返回 |
| `sound` | 设备声音与 `sound` 返回 |
| `fx` | 粒子特效与 `fx` 返回 |
| `events` | `output` 组件、`emit`/`payload`、`outputs` 与事件接收 |
| `persist` | `save`/`saved` 持久化数据 |
| `impulse` | `force` 冲量 |
| `fire` | `fire` 触发主武器开火 |

- API 1 清单里出现 `capabilities` 或 `script` 会被拒绝。
- `uses_services` / `uses_events` 的 key 形如 `^[a-z0-9_.]+:[A-Za-z0-9_.-]+$`，版本值必须合法且目标存在、未删除、版本满足。
- `component`/`service` 声明包必须有 `script`，且 `requires` 中的权限必须已被本包 `capabilities` 覆盖。

## 常见清单错误

| 错误 | 原因 |
| --- | --- |
| `mod.json 缺少有效的作者.包名` | `id` 不合规或用了 `official.` 前缀 |
| `mod.json 需要 API / Schema 1 或 2，版本必须一致` | 两者不等或不是 1/2 |
| `循环依赖或排序冲突` | `dependencies`、`load_before`、`load_after` 成环 |
| `脚本与 lua 权限必须同时声明` | 只写了 `script` 或只写了 `lua` |
| `配置项需要 official.config_ui` | 写了 `settings` 但未启用 `official.config_ui` |

完整示例见 `examples/ExampleArmorPack/mod/mod.json`。
