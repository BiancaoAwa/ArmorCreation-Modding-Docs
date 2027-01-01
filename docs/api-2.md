# API 2 与 Lua

API 2 在数据包基础上增加设备、发射架、独立弹种、组件、服务、事件和 Lua 脚本。只做材料、数值、复合装甲时继续用 API 1；需要脚本行为时再用 API 2。

## 清单与权限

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
  "uses_services": {},
  "uses_events": {}
}
```

- `capabilities` 元素只能取自下表；写了未声明的能力对应的返回键或组件，会报“需要权限 xxx”或“拒绝权限 xxx”。
- 声明 `lua` 时必须有 `script`；没有 `lua` 时不能写 `script`。
- `script` 必须是 `scripts/` 下的 `.lua`，≤64 KiB，UTF-8、无 BOM、无 NUL，能被内置 Lua 编译。
- `redistribute` 默认 `false`；只有为 `true` 时，导出整合包才会把本包打进子包。
- `uses_services` / `uses_events` 写 `{ "作者.包:服务或事件id": ">=1.0.0" }`；只能引用自己包或 `dependencies` 中声明的服务/事件，且目标存在、未删除、版本满足。
- 含 Lua 脚本或活动设备组件的模组只能离线；无脚本、无活动设备组件的 API 2 数据包可联机。

| 能力 | 用途 |
| --- | --- |
| `lua` | 允许并运行脚本 |
| `input` | 使用 `switch` 组件，接收按键/HUD 按钮的 `input` 事件 |
| `hud` | 使用 `display` 组件、HUD 文本/进度条、返回 `text`/`bar` |
| `observe` | 使用 `sensor`、获取 `ctx.distance`、返回 `query` |
| `animate` | 使用 `rotate`、返回 `yaw` |
| `sound` | 播放 `device.sound`、返回 `sound` |
| `fx` | 使用 `particles`、返回 `fx` |
| `events` | 使用 `output`、接收 `events`、读取 `outputs`、返回 `emit`/`payload`/`output` |
| `persist` | 使用 `save` 与 `ctx.saved` |
| `impulse` | 返回 `force` 施加冲量 |
| `fire` | 返回 `fire` 触发主武器开火 |

## API 2 条目

### missile

**独立弹种**：不写 `base` 且 id 不是 `core:*`；必填：

`name`、`mass_kg`、`speed_m_s`、`cost`、`stock_m`、`caliber_mm`、`penetration_mm`、`damage`、`flight_s`、`control`、`warhead`、`model`、`icon`

**继承弹种**：写了 `base` 或 id 为 `core:*`；只允许 `base`、`name`、`mass_kg`、`speed_m_s`、`cost`，其他字段会报“继承模式不支持 data.xxx”。

范围与默认值：

| 字段 | 规则 |
| --- | --- |
| `control` | `manual` / `sight` / `lock` |
| `warhead` | `HE` / `HEAT` / `TANDEM` |
| `attack` | `arc` / `direct`，默认 `direct` |
| `flight_s` | ≤120 |
| `speed_m_s` | ≤10000 |
| `trail` | ≤3.0，默认 1.0 |
| `mass_kg` | ≤100000 |
| `phase` | 整数且 ≤2 |
| `stock_m` | 每维 0.001~40 |
| `caliber_mm`、`penetration_mm` | ≥0 |
| `damage` | >0 |

同一 API 2 模组里，`missile` 与 `launcher` 不能共用同一个 id。

### launcher

必填：`name`、`model`、`icon`、`mass_kg`、`cost`、`size_m`、`ports`、`style`。

| 字段 | 规则 |
| --- | --- |
| `style` | `tube` / `box` / `rail` |
| `size_m` | 每维 0.001~40 |
| `ports` | 1~16 个 `[x,y,z]` 挂点，每个分量绝对值 ≤20 |
| `hosts` | 仅 `hull` / `turret`；显式填写必须非空；省略默认允许 `hull`、`turret` |
| `phase` | 整数且 ≤2 |
| `allow` / `deny` / `interface` | 发射架/弹种适配：`deny` 优先，其次 `allow` 命中或 `interface` 相同 |

### device

必填：`name`、`category`、`model`、`size_m`、`mass_kg`、`vehicles`。

| 字段 | 规则 |
| --- | --- |
| `vehicles` | ⊆ `tank`、`helicopter`，且非空 |
| `size_m` | 每维 0.001~40 |
| `collision_m` | 若写，每维 0.001~40 |
| `center_m` | 若写，每维绝对值 ≤20 |
| `mounts` | 省略时允许 `hull`、`turret`、`airframe`；显式填写必须非空且 ⊆ 这三者；含 `tank` 时须包含 `hull` 或 `turret`；含 `helicopter` 时须包含 `airframe` |
| `power` | `none` / `engine` / `electric`，默认 `none`；`vehicles` 含 `helicopter` 时不能为 `electric` |
| `period_s` | 0.05~10，默认 0.2 |
| `components` | 最多 12 个 |
| `key` | ≤24 字符，且能被 `OS.find_keycode_from_string` 识别 |
| `enabled` | 布尔 |
| `action` | 字符串 |
| `sound` | 扩展名必须 `ogg/wav/mp3` |
| `parameters` | 最多 24 个字段定义，键 `^[a-z][a-z0-9_]{0,31}$`，每项为 `settings` 同款 `{type, default, label, ...}`，默认值必须通过校验 |
| `translations` | 值为字符串的 map，语言代码键不限 |

### component / service / event

| type | 必需字段 | 规则 |
| --- | --- | --- |
| `component` | `version`、`handler`、`fields` | `version` 三段版本；`handler` 满足 `^[A-Za-z_][A-Za-z0-9_]{0,48}$`；`fields` ≤24 个字段定义；可选 `requires`（权限数组） |
| `service` | `version`、`handler`、`fields` | 同上，不需要 `requires` |
| `event` | `version`、`fields` | 不需要 `handler`，不强制声明 `script` |

- 声明 `component` 或 `service` 的包必须有 `script`，且 `requires` 中每个权限都必须在当前包 `capabilities` 中。
- `fields` 的键规则同 `parameters`；每个字段定义采用 `settings` 同款结构，`default` 必须通过校验。
- 这些条目只能来自模组自己的命名空间，例如 `biancao.rangefinder:scope`。

## 设备内置组件

`device.components` 数组每项形如 `{"type": "<类型>", ...}`：

| type | 作用 | 需要权限 | 可写参数 |
| --- | --- | --- | --- |
| `switch` | 输入开关（按键/HUD 按钮） | `input` | — |
| `rotate` | 绕 `DeviceAxis` 旋转 | `animate` | `speed`（度/秒，默认 20，运行时夹取 ±360） |
| `sensor` | 向前射线测距 | `observe` | `range_m`（默认 250，运行时夹取 0.1~1200）、`cone_deg`（角度偏移） |
| `display` | HUD 文本 | `hud` | `text`（≤128 字符，支持 `{distance}`、`{angle}` 占位符） |
| `audio` | 启用时播放 `device.sound` | `sound` | — |
| `particles` | 启用时生成闪光特效 | `fx` | — |
| `output` | 把 `distance`/`angle` 输出给同包或依赖包事件脚本读取 | `events` | — |

- `speed`、`range_m`、`cone_deg` 写了就必须是有限数字；`text` 写了就必须是 ≤128 字符字符串，否则报错。
- `display` 会覆盖脚本返回的 `text`（带 `{distance}`/`{angle}` 占位符时）；脚本也可以自己返回 `text`。
- 自定义组件项：`{"type": "<作者.包>:<组件id>", "version": ">=1.0.0", "params": { ... }}`；组件必须存在、未删除、属于本包或 `dependencies` 包、版本满足、`params` 通过该组件的 `fields` 校验，其 `requires` 权限也必须在当前包 `capabilities` 中。

## Lua 运行时

运行环境是原生 `ArmorLua`（GDExtension，内置 Lua）。加载时 `prepare(source, true)` 编译脚本，调用一次 `register`，之后按需为设备/组件创建独立 VM。

### 必须定义的函数

- `register(ctx)`：每个脚本必须定义；必须返回**空表**，非空表报“register 只能返回空表”。`ctx` 只含 `api=2`、`event="register"`、`handler="register"`、`settings={...}`。
- 设备脚本：handler 固定为 `device`，定义 `function device(ctx) ... end`。
- 自定义 `component`：其 `handler` 字段就是函数名。
- `service`：其 `handler` 字段就是函数名，`ctx` 为 `{api=2, event="service", handler=..., params={...}}`。

### ctx 字段

固定字段：

`api`、`event`、`handler`、`id`、`type`、`dt`、`enabled`、`online`、`health`、`angle`、`time`、`speed`、`platform`（`"tank"` 或 `"helicopter"`）、`params`、`state`、`settings`、`reply`

按权限附带：

| 字段 | 权限 | 含义 |
| --- | --- | --- |
| `distance` | `observe` | 射线命中距离，未命中 `-1` |
| `saved` | `persist` | 该脚本上次保存的持久化表（JSON 标量） |
| `events` | `events` | 收到的同包事件 `{id, payload, source}` 列表 |
| `outputs` | `events` | 本包或依赖包在线设备的 `{设备id: {type, values}}`，最多 8 个 |

### 事件

`ctx.event` 常见值：

| 事件 | 触发时机 |
| --- | --- |
| `register` | 脚本加载注册 |
| `create` / `install` / `restore` / `battle_start` | 设备就绪时依次触发 |
| `tick` | 设备周期更新 |
| `enable` / `disable` | 在线状态变化 |
| `input` | 玩家按下设备按键或 HUD 按钮；先切换 `enabled`，再计算在线状态并触发 `input` |
| `damage` / `repair` / `failure` | 健康值变化；`failure` 为健康值 ≤0.05 |
| `battle_end` / `remove` | 销毁时触发 |

- `fire` / `force` 动作只在 `input` 或 `tick`、设备在线、平台为 `tank` 且当前由玩家操控时可用；直升机上不可用。
- 只有在线时 `yaw/text/bar/query/output/emit/sound/fx/force/fire` 才会生效；`state/save/log/enabled` 离线也可写。

### 返回值

返回**表**，最多 16 个键；未知键、非法类型、越权都会停掉该设备并写入错误；执行报错同样停掉该设备。

| 返回键 | 类型 | 需要权限 | 效果 |
| --- | --- | --- | --- |
| `state` | 标量表 | — | 存到脚本实例状态，下次 `ctx.state` 可见 |
| `save` | 标量表 | `persist` | 持久化到 `mods/storage/<owner>/<hash>.json`；需玩家操控过该设备后才会在退出时写盘 |
| `log` | 字符串 ≤128 | — | 写入 MOD 管理器开发者面板诊断；每包运行统计上限 64 条 |
| `enabled` | 布尔 | — | 改设备启停，下一次物理帧生效 |
| `yaw` | 数字 | `animate` | 设置旋转角，夹取 ±180 |
| `text` | 字符串 ≤128 | `hud` | HUD 文本 |
| `bar` | 数字 | `hud` | HUD 进度条，夹取 0~1 |
| `query` | 数字 | `observe` | 主动测距，>0 触发，范围夹取 0.1~1200 m；每物理帧所有设备合计最多 8 次 |
| `output` | 标量表 | `events` | 写入 `output` 供本包/依赖包脚本读取 |
| `emit` + `payload` | 事件 id + 表 | `events` | 广播同包事件；事件 id 须在 `uses_events` 声明；`payload` 须满足事件 `fields`；挂起事件 ≤32 |
| `service` + `args` | 服务 id + 表 | — | 调用 `uses_services` 声明的服务；`args` 须满足服务 `fields`；结果进下次调用的 `ctx.reply` |
| `sound` | 布尔 | `sound` | 触发 `device.sound`；与 `fx` 共用 0.4 秒冷却 |
| `fx` | 布尔 | `fx` | 触发闪光特效；与 `sound` 共用 0.4 秒冷却 |
| `force` | 数字 | `impulse` | 沿设备朝向对车体施加冲量，夹取 ±250，0.25 秒冷却 |
| `fire` | 布尔 | `fire` | 触发主武器开火，0.2 秒冷却 |

- 标量表：`Dictionary` ≤24 键；键为 ≤48 字符字符串；值为有限数、布尔或 ≤160 字符字符串；不支持嵌套；JSON 序列化 ≤4096 字节。
- 越权、未知键、嵌套表、超限值都会让设备停止并报错。

## 最小 Lua 示例

`mod.json`：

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

`models/scope.glb` 必须是包内真实存在且通过校验的模型文件；示例路径仅作占位。

## 预算与运行时限制

| 项目 | 上限 |
| --- | --- |
| 每物理帧回调 | 512 次 |
| 每物理帧调度设备 `tick` | 8 个 |
| 每车活动设备 | 32 个 |
| 每设备组件 | 12 个 |
| 同包 `outputs` | 8 个 |
| 挂起事件 | 32 个 |
| 每设备事件收件箱 | 8 个 |
| 每脚本服务 VM | 4 个 |
| VM 总数 | 128 |
| 每包日志统计 | 64 条 |

- 脚本持久化路径按“载具类型（tank/air）× 槽位 × 设备 id × 脚本/组件序号”哈希区分；`save` 只接受标量表，超限/嵌套会在校验阶段停掉设备。
- 只有启用并重启后脚本才会执行。
- 安全启动（`-- --safe-mods` 或 `profiles.json` 的 `"safe_scripts": true`）会跳过所有第三方脚本并让该包加载失败，原因写入 errors（“安全启动已跳过脚本，原组合不变”）。
- 带 Lua 脚本的包或带活动设备组件的包不能联机：会报“功能脚本仅支持离线模式，请停用并重启后联机”或“活动设备组件仅支持离线模式，请停用并重启后联机”。

完整契约与返回字段以游戏 `res://mods/contract.gd`、`res://mods/runtime.gd` 为准。
