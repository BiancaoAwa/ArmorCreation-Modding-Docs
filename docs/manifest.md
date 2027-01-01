# mod.json 清单

`mod.json` 放在模组根目录，声明包的身份、兼容版本和加载关系。

## 必填字段

| 字段 | 规则 |
| --- | --- |
| `id` | `^[a-z][a-z0-9_]*(\.[a-z0-9_]+)+$`，长度 ≤64；第三方不能以 `official.` 开头；安装目录名必须与它一致 |
| `name` | 非空字符串 |
| `version` | `x.y.z`，三段数字，每段 ≤6 位，例如 `0.2.1` |
| `api_version` | `1` 或 `2` |
| `schema_version` | 必须与 `api_version` 相同，同为 `1` 或同为 `2` |

## 可选字段

| 字段 | 说明 |
| --- | --- |
| `authors` | 字符串数组 |
| `tags` | 字符串数组 |
| `preview` | 包内 `png/jpg/webp` 相对路径，文件必须存在 |
| `game_version` | semver 规则，默认 `*`；本机游戏版本必须满足。支持 `>= > <= < = ^`，空格表示 AND，`^` 按 semver 兼容规则；只写下界，不写上界 |
| `category` | 字符串 |
| `description` | 字符串 |
| `changelog` | 字符串 |
| `dependencies` | `{ "作者.包": ">=1.0.0" }`；必须全部安装且版本满足，否则阻止加载 |
| `optional_dependencies` | 同上；只有已安装时才检查版本，不强制存在 |
| `incompatible` | 互斥模组 id 数组，同时启用会报冲突 |
| `load_before` | 加载顺序：本包排在列表中的包之前，元素为合法模组 id |
| `load_after` | 加载顺序：本包排在列表中的包之后，元素为合法模组 id |
| `assets_redirects` | `{ "res://assets/<原路径>": "包内相对路径" }`，替换原版资源；同扩展名、路径安全、文件存在 |
| `settings` | 配置项声明，见下文 |

- `dependencies` / `optional_dependencies` 的版本值：API 2 必须是合法版本规则（`*` 或比较式/`^`）；API 1 只校验为字符串。
- 依赖或加载顺序成环时，相关包报“循环依赖或排序冲突”。
- 跨包修改只能改 `core:`、自己或 `dependencies` 中声明的包；`optional_dependencies` 不提供修改权限。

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

- 键名满足 `^[a-z][a-z0-9_]*$`。
- `type` 取 `bool`、`text`、`choice`、`number`。
- `default` 必须通过同类型校验：`text` ≤128 字符；`choice` 必须在 `options` 中；`number` 需要有限数 `min`、`max`，`step` 默认 `1` 且 `>0`，`default` 在范围内。
- `label`、`group` 为字符串；`sync` 默认 `true`，表示联机时同步该配置。
- 只有 LOCAL 类内容（`template voice audio music crew_look crew_head theme livery decal fx`）才能引用非同步配置；其他内容引用 `sync: false` 的配置会报错。
- 配置值保存在 `mods/configs/<id>.json`，修改后需重启。
- 使用 `settings` 需要启用 `official.config_ui`。

## API 2 额外字段

```json
{
  "api_version": 2,
  "schema_version": 2,
  "capabilities": ["lua", "hud", "observe", "input"],
  "script": "scripts/main.lua",
  "redistribute": false,
  "uses_services": {},
  "uses_events": {}
}
```

| 字段 | 说明 |
| --- | --- |
| `capabilities` | 权限数组，元素取自 `lua input hud observe animate sound fx events persist impulse fire` |
| `script` | 路径以 `scripts/` 开头、以 `.lua` 结尾，文件存在且 ≤64 KiB；必须与 `capabilities` 中的 `lua` 同时出现或同时不出现 |
| `redistribute` | 布尔，默认 `false`；为 `true` 时导出整合包才会把本包打进子包 |
| `uses_services` | `{ "作者.包:服务id": ">=1.0.0" }`；只能引用自己或 `dependencies` 包声明的服务 |
| `uses_events` | `{ "作者.包:事件id": ">=1.0.0" }`；只能引用自己或 `dependencies` 包声明的事件 |

- 只有 API 2 才能使用 `capabilities` 和 `script`。
- `uses_services` / `uses_events` 的 id 形如 `^[a-z0-9_.]+:[A-Za-z0-9_.-]+$`，版本值须为合法版本规则。
- 带 Lua 脚本或活动设备组件的包只能离线运行；无脚本、无活动设备组件的 API 2 数据包可联机。

## 示例

API 1：

```json
{
  "id": "biancao.example",
  "name": "示例扩展",
  "authors": ["Biancao Awa"],
  "version": "0.1.0",
  "api_version": 1,
  "schema_version": 1,
  "category": "示例",
  "description": "简介文本",
  "tags": ["示例"],
  "game_version": ">=0.71.0",
  "dependencies": {},
  "optional_dependencies": {},
  "incompatible": [],
  "load_before": [],
  "load_after": []
}
```

`game_version` 只写支持的最低版本下界，避免未来版本被无关拦截。
