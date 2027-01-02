# API 2 实战配方

对应游戏 `0.84.0`。本页给出三套可以直接改数值使用的 API 2 完整配方：独立导弹与发射架、旋转测距仪、事件广播。字段规则见[API 2 与 Lua](Api2.md)，通用字段见[条目类型与字段速查](ReferenceFields.md)。

> 示例中的 `Models/...`、`UI/...` 路径都是占位名；实际打包时必须替换为包内真实存在且通过校验的 `glb/gltf` 模型与 `png/jpg/webp` 图片，否则报“资源缺失”。示例数值只用于演示，平衡请以游戏内测试为准。

## 配方 1：独立弹种与发射架（纯数据 API 2）

只做自定义导弹与发射架时不需要脚本或 `capabilities`，保持为纯数据 API 2 包，仍然可以联机。

`mod.json`：

```json
{
  "id": "example.missilepack",
  "name": "示例导弹包",
  "version": "0.1.0",
  "api_version": 2,
  "schema_version": 2,
  "redistribute": false,
  "game_version": ">=0.71.0"
}
```

`content/Missiles.json`：

```json
[
  {
    "type": "missile",
    "id": "example.missilepack:atgm",
    "op": "add",
    "data": {
      "name": "示例反坦克导弹",
      "mass_kg": 25,
      "speed_m_s": 220,
      "cost": 120,
      "stock_m": [1.2, 1.2, 1.6],
      "caliber_mm": 130,
      "penetration_mm": 800,
      "damage": 600,
      "flight_s": 12,
      "control": "sight",
      "warhead": "TANDEM",
      "attack": "direct",
      "model": "Models/Atgm.glb",
      "flight_model": "Models/AtgmFlight.glb",
      "icon": "UI/AtgmIcon.png",
      "trail": 1.0
    }
  }
]
```

`content/Launchers.json`：

```json
{
  "type": "launcher",
  "id": "example.missilepack:atgm_tube",
  "op": "add",
  "data": {
    "name": "示例单管发射架",
    "model": "Models/Launcher.glb",
    "icon": "UI/LauncherIcon.png",
    "size_m": [0.35, 0.3, 1.3],
    "mass_kg": 80,
    "cost": 500,
    "ports": [[0, 0, 0]],
    "style": "tube",
    "allow": ["example.missilepack:atgm"],
    "hosts": ["hull", "turret"]
  }
}
```

要点：

- `missile` 不写 `base`、id 不是 `core:*`，因此是独立弹种，必须提供 `name`、`mass_kg`、`speed_m_s`、`cost`、`stock_m`、`caliber_mm`、`penetration_mm`、`damage`、`flight_s`、`control`、`warhead`、`model`、`icon`。
- `launcher` 必填 `name`、`model`、`icon`、`mass_kg`、`cost`、`size_m`、`ports`、`style`；这里用 `allow` 精确列出可发射弹种，省略 `hosts` 时默认 `hull` 与 `turret`。
- 同一 API 2 模组里 `missile` 与 `launcher` 不能共用同一个 id；本例用 `atgm` 与 `atgm_tube`。
- 如果要继承原版导弹，只能写 `base`、`name`、`mass_kg`、`speed_m_s`、`cost`；其他字段会报“继承模式不支持 `data.xxx`”。
- `stock_m` 每维 0.001~40，`flight_s ≤120`，`speed_m_s ≤10000`，`trail ≤3.0`，`damage >0`。

## 配方 2：旋转测距仪（内置组件 + Lua）

用 `switch` 触发主动测距，`rotate` 提供可旋转部件，`sensor` 提供 `ctx.distance`，`display` 显示带占位符的 HUD 文本；脚本再根据输入发出 `query` 并把测距结果画成进度条。

`mod.json`：

```json
{
  "id": "example.rangefinder",
  "name": "旋转测距仪",
  "version": "0.1.0",
  "api_version": 2,
  "schema_version": 2,
  "capabilities": ["lua", "input", "hud", "observe", "animate"],
  "script": "scripts/Main.lua",
  "redistribute": false,
  "game_version": ">=0.71.0"
}
```

`content/Device.json`：

```json
{
  "type": "device",
  "id": "example.rangefinder:scope",
  "op": "add",
  "data": {
    "name": "旋转测距仪",
    "category": "观瞄",
    "model": "Models/Scope.glb",
    "icon": "UI/ScopeIcon.png",
    "size_m": [0.15, 0.12, 0.2],
    "mass_kg": 3.5,
    "vehicles": ["tank"],
    "mounts": ["turret"],
    "power": "electric",
    "period_s": 0.2,
    "parameters": {
      "range_m": {
        "type": "number",
        "default": 300,
        "min": 50,
        "max": 1200,
        "step": 10,
        "label": "测距上限"
      }
    },
    "components": [
      { "type": "switch" },
      { "type": "rotate", "speed": 30 },
      { "type": "sensor", "range_m": 300 },
      { "type": "display", "text": "测距 {distance}" }
    ]
  }
}
```

`scripts/Main.lua`：

```lua
function register(ctx)
  return {}
end

function device(ctx)
  local state = ctx.state or {}

  if ctx.event == "create" then
    state.max_range = (ctx.params and ctx.params.range_m) or 300
    state.queries = 0
  end

  if ctx.event == "input" then
    state.queries = (state.queries or 0) + 1
  end

  local d = ctx.distance or -1
  local result = {
    state = state,
    text = string.format("测距: %.1f m", d),
    bar = (d > 0 and math.min(1, d / (state.max_range or 300))) or 0
  }

  if ctx.event == "input" then
    result.query = state.max_range or 300
  end

  return result
end
```

要点：

- 需要的权限正好覆盖组件与返回键：`switch` → `input`，`rotate` → `animate`，`sensor`/`query` → `observe`，`display`/`text`/`bar` → `hud`，脚本本身需要 `lua`。
- 脚本返回的 `text` 会覆盖 `display` 的占位符文本（每帧先执行 `display`，再提交脚本返回值）；若想让 `display` 的 `{distance}` 结果直接显示，脚本就不要返回 `text`。
- `query` 只在 `input` 或 `tick` 且设备在线时生效；每物理帧所有设备合计最多 8 次测距，范围夹取 0.1~1200 m。
- `rotate` 的 `speed` 是度/秒，运行时会夹取到 ±360；`sensor.range_m` 默认 250，运行时夹取 0.1~1200。
- 如果改成直升机可用，要把 `vehicles` 改为 `["helicopter"]` 或加入 `"helicopter"`、`mounts` 包含 `"airframe"`，并且 `power` 不能是 `"electric"`。
- 示例设备 `power: "electric"` 在 `0.84.0` 会进入车载直流电网，默认按待机 8 W、工作 60 W、峰值 60 W、优先级 3、启动门槛 1.0、常开、电压不挑的档案参与供电分配；需要更贴近实际功耗时加 `power_spec`，例如 `{"standby_w": 6, "work_w": 35, "peak_w": 90, "peak_s": 0.3, "priority": 2, "minimum": 0.5, "volts": 24, "activity": "enabled"}`。脚本可从 `ctx.power` 读取 `requested_w`、`received_w`、`ratio` 与 `reason`，规则见[电力、蓄电池与辅助动力](ElectricalPowerSystem.md#mod-power-spec)。

## 配方 3：事件定义、广播与接收

先用 `event` 条目定义事件载荷，再在 `mod.json` 的 `uses_events` 声明并让脚本返回 `emit` + `payload`；同包其他设备可以从 `ctx.events` 读取。

`mod.json`：

```json
{
  "id": "example.sensorlink",
  "name": "测距事件示例",
  "version": "0.1.0",
  "api_version": 2,
  "schema_version": 2,
  "capabilities": ["lua", "input", "hud", "events"],
  "script": "scripts/Main.lua",
  "uses_events": {
    "example.sensorlink:ping": "^1.0.0"
  },
  "redistribute": false,
  "game_version": ">=0.71.0"
}
```

`content/Events.json`：

```json
{
  "type": "event",
  "id": "example.sensorlink:ping",
  "op": "add",
  "data": {
    "version": "1.0.0",
    "fields": {
      "value": {
        "type": "number",
        "default": 1,
        "min": 0,
        "max": 100,
        "step": 1,
        "label": "测距值"
      }
    }
  }
}
```

`content/Device.json`：

```json
{
  "type": "device",
  "id": "example.sensorlink:node",
  "op": "add",
  "data": {
    "name": "事件节点",
    "category": "通信",
    "model": "Models/Node.glb",
    "size_m": [0.2, 0.15, 0.2],
    "mass_kg": 2.0,
    "vehicles": ["tank"],
    "components": [
      { "type": "switch" }
    ]
  }
}
```

`scripts/Main.lua`：

```lua
function register(ctx)
  return {}
end

function device(ctx)
  local state = ctx.state or {}

  if ctx.event == "create" then
    state.rx = 0
  end

  if ctx.event == "input" then
    return {
      state = state,
      emit = "example.sensorlink:ping",
      payload = { value = 1 },
      text = "已广播"
    }
  end

  if ctx.event == "tick" then
    for _, ev in ipairs(ctx.events or {}) do
      if ev.id == "example.sensorlink:ping" then
        state.rx = (state.rx or 0) + 1
      end
    end
    return {
      state = state,
      text = "收到: " .. tostring(state.rx or 0)
    }
  end

  return { state = state }
end
```

要点：

- `event` 条目不需要 `handler`，也不强制声明 `script`；`version` 必须是三段版本，`fields` 最多 24 个字段定义。
- `uses_events` 的 key 是完整事件 id，版本规则可以是 `*`、比较式或 `^`；未声明的 `emit` 会报“未声明 emit”。
- `payload` 必须满足事件 `fields` 的字段类型与范围；挂起事件 ≤32，每个设备的事件收件箱 ≤8。
- 只有声明 `events` 权限的脚本才能读取 `ctx.events` / `ctx.outputs` 并返回 `emit`/`payload`/`output`；离线时 `emit`/`output` 不生效。
- 带 Lua 脚本或活动设备组件的 API 2 包只能离线联机，联机前要停用并重启。

## 打包前检查

- [ ] 所有 `model`、`flight_model`、`icon` 文件已放入包内且扩展名正确
- [ ] 清单 `version`、`api_version`、`schema_version` 与条目对应
- [ ] 脚本定义 `register(ctx)` 且只返回空表，handler 函数名与设备/条目一致
- [ ] `capabilities` 覆盖全部组件、返回键与自定义组件 `requires`
- [ ] 仅纯数据 API 2 包用于联机；含脚本/活动设备组件时标注仅离线
- [ ] 运行 `modkit.py check`、`pack` 后在游戏内测试 `errors` 与 `stats`
