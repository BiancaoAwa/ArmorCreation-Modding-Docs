# API 2 与 Lua

API 2 在数据包基础上增加设备、发射架、独立弹种、组件、服务、事件和 Lua 脚本。只做材料、数值、复合装甲时继续用 API 1；需要脚本行为时用 API 2。

## 清单差异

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

- `capabilities` 可取 `lua`、`input`、`hud`、`observe`、`animate`、`sound`、`fx`、`events`、`persist`、`impulse`、`fire`。
- 声明 `lua` 时必须有 `script`；没有 `lua` 时不能写 `script`。
- `script` 必须是 `scripts/` 下的 `.lua`，≤64 KiB，UTF-8、无 BOM、无 NUL，能被内置 Lua 编译。
- 带 Lua 脚本或活动设备组件的模组只能离线；无脚本、无活动设备组件的 API 2 数据包可联机。

## API 2 条目

| type | 关键要求 |
| --- | --- |
| `missile`（独立弹种） | 不写 `base` 且 id 不是 `core:*`；必填 `name mass_kg speed_m_s cost stock_m caliber_mm penetration_mm damage flight_s control warhead model icon` |
| `launcher` | 必填 `name model icon mass_kg cost size_m ports style`；`style` 取 `tube/box/rail`；`ports` 为 1~16 个 `[x,y,z]`；`hosts` 取 `hull/turret` 或省略 |
| `device` | 必填 `name category model size_m mass_kg vehicles`；`vehicles` ⊆ `tank/helicopter` 且非空；`components` 最多 12 个 |
| `component` | `version` 三段版本、`handler` 函数名、`fields` ≤24 个字段定义；可写 `requires` 权限 |
| `service` | `version`、`handler`、`fields` ≤24 个字段定义 |
| `event` | `version`、`fields` ≤24 个字段定义；不需要 `handler` |

`device` 补充：

- `mounts` 省略时允许 `hull/turret/airframe`；显式填写必须非空且 ⊆ `hull/turret/airframe`，`tank` 须含 `hull` 或 `turret`，`helicopter` 须含 `airframe`。
- `power` 取 `none/engine/electric`，默认 `none`；含 `helicopter` 时不能为 `electric`。
- `period_s` 0.05~10，默认 0.2；`key` ≤24 字符且能被 `OS.find_keycode_from_string` 识别。
- `parameters` 最多 24 个字段定义，键满足 `^[a-z][a-z0-9_]{0,31}$`，默认值必须通过校验。

`component` 或 `service` 所在的包必须有 `script`；`requires` 里的权限必须在当前包 `capabilities` 中全部具备。

## 设备内置组件

`device.components` 数组每项形如 `{"type": "<类型>", ...}`：

| type | 作用 | 需要权限 | 可写参数 |
| --- | --- | --- | --- |
| `switch` | 输入开关（按键/HUD 按钮） | `input` | — |
| `rotate` | 绕 `DeviceAxis` 旋转 | `animate` | `speed`（度/秒，默认 20，运行时夹取 ±360） |
| `sensor` | 向前射线测距 | `observe` | `range_m`（默认 250，运行时夹取 0.1~1200）、`cone_deg` |
| `display` | HUD 文本 | `hud` | `text`（≤128 字符，支持 `{distance}`、`{angle}` 占位符） |
| `audio` | 启用时播放 `device.sound` | `sound` | — |
| `particles` | 启用时生成闪光特效 | `fx` | — |
| `output` | 输出 `distance`/`angle` 供事件脚本读取 | `events` | — |

自定义组件项：`{"type": "<作者.包>:<组件id>", "version": ">=1.0.0", "params": { ... }}`。

## Lua 最小示例

`mod.json` 片段：

```json
{
  "id": "biancao.rangefinder",
  "name": "测距仪",
  "version": "0.1.0",
  "api_version": 2,
  "schema_version": 2,
  "capabilities": ["lua", "hud", "observe"],
  "script": "scripts/main.lua",
  "redistribute": false,
  "dependencies": { "official.base_lib": ">=1.0.0" }
}
```

`content/device.json`：

```json
{
  "type": "device",
  "id": "biancao.rangefinder:scope",
  "op": "add",
  "data": {
    "name": "激光测距仪",
    "category": "观瞄",
    "model": "models/scope.glb",
    "size_m": [0.15, 0.12, 0.2],
    "mass_kg": 3.5,
    "vehicles": ["tank"],
    "components": [
      { "type": "display", "text": "测距 {distance}" },
      { "type": "sensor", "range_m": 300 }
    ]
  }
}
```

`scripts/main.lua`：

```lua
function register(ctx)
  return {}
end

function device(ctx)
  if ctx.event == "tick" then
    local d = ctx.distance or -1
    return { text = "测距: " .. tostring(d), bar = 0.5 }
  end
  return {}
end
```

`model` 必须是包内真实存在的 `.glb/.gltf`；示例里的 `models/scope.glb` 要替换成实际模型文件。

## 运行时约定

- 脚本必须定义全局函数 `register(ctx)`，且必须返回空表。
- 设备脚本的 handler 固定为 `device`；自定义 `component` 和 `service` 的 handler 就是 `entry.handler` 的函数名。
- `ctx` 固定包含：`api, event, handler, id, type, dt, enabled, online, health, angle, time, speed, platform, params, state, settings, reply`。
- 有 `observe` 权限时多 `distance`；有 `persist` 权限时多 `saved`；有 `events` 权限时多 `events`、`outputs`。
- `ctx.event` 常见值：`register`、`create`、`install`、`restore`、`battle_start`、`tick`、`enable`、`disable`、`input`、`damage`、`repair`、`failure`、`battle_end`、`remove`。
- 返回表最多 16 个键，常用键：`state`、`save`、`log`、`enabled`、`yaw`、`text`、`bar`、`query`、`output`、`emit`、`payload`、`service`、`args`、`sound`、`fx`、`force`、`fire`。越权或非法类型会停掉该设备并写入错误。

## 诊断与限制

- 安全启动（`-- --safe-mods` 或 `profiles.json` 的 `"safe_scripts": true`）会跳过第三方脚本，脚本包加载失败并记录原因。
- 每帧最多 512 次回调；每帧最多调度 8 个设备 `tick`；每车最多 32 个活动设备；每设备最多 12 个组件；每包日志统计 64 条。
- 完整契约与返回字段表以游戏 `res://mods/contract.gd`、`res://mods/runtime.gd` 为准。
