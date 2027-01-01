# 视觉、音频与本地内容

视觉、音频、乘员外观和涂装属于 `LOCAL` 类内容。它们可以引用 `settings` 中 `sync: false` 的本地配置，因此适合做画质、主题、音效等只影响本机的选项。

## LOCAL 类内容

文档列出的 LOCAL 类：`template`、`voice`、`audio`、`music`、`crew_look`、`crew_head`、`theme`、`livery`、`decal`、`fx`。

非 LOCAL 内容（例如 `armor`、`composite`、`device`）引用 `sync: false` 的配置会报“同步内容不可引用本地配置”。

## 字段速查

| type | 字段（类型） | 关键约束 |
| --- | --- | --- |
| `theme` | `name`(str), `accent`(color) | `accent` 必须是合法 HTML 颜色，常用 `#RRGGBB` |
| `audio` | `name`(str), `sound`(str) | `sound` 为包内音频文件，扩展名 `ogg/wav/mp3` |
| `music` | `name`(str), `place`(str), `sound`(str) | `place` 只能是 `menu` 或 `field` |
| `voice` | `name`(str), `sound`(str), `event`(str) | `sound` 必需；`event` 缺省 `battle_ready`；一个条目只替换一个语音事件 |
| `crew_look` | `binding_version`(num), `name`(str), `model`(str), `avatar`(str), `portrait`(str) | `binding_version` 只支持 `1` 或 `2` |
| `crew_head` | `name`(str), `role`(str), `model`(str), `replace_headgear`(bool) | `model` 必需；`role` 取原版岗位 |
| `livery` | `name`(str), `base`(str), `texture`(str) | `base` 必须是原版 `core:` 涂装 id |
| `template` | 仅官方库声明 | 第三方只通过条目的 `template` 字段引用，不在内容里自建模板 |

`decal`、`fx` 只出现在 LOCAL 配置允许列表中；`0.81.0` 的 `fields.json` 没有列出这两个条目类型。除非后续游戏版本明确提供对应 `type` 与字段，否则不要在 `content/` 中自建 `decal`/`fx` 条目。

`preview` 是 `mod.json` 的清单字段，不是 LOCAL 条目，也不能用于 `{"setting": ...}` 替换；它指向包内图片，文件必须存在。

## 资源通用规则

| 类型 | 允许扩展名 | 说明 |
| --- | --- | --- |
| 图片 | `png`、`jpg`、`webp` | `preview`、`icon`、`portrait`、`avatar`、`texture`、`minimap` 等 |
| 模型 | `glb`、`gltf` | API 2 会实际加载 `model`、`flight_model` 等 |
| 声音 | `ogg`、`wav`、`mp3` | `sound`、`motor_sound` 等 |
| 布局 | `.json` | 仅 `map.layout` |

- 所有资源字段必须是包内相对路径，文件必须存在并通过安全路径检查；示例中的资源路径需替换为实际文件。
- API 2 加载模型时要求为 PackedScene，包含 1~256 个非空 `MeshInstance3D`。
- glTF 外部 `uri` 必须内嵌为 `data:`；`extensionsUsed` 只允许 `KHR_materials_unlit`、`KHR_texture_transform`、`KHR_materials_emissive_strength`。
- 任一边大于 2048 的贴图只警告，不拒绝。
- 不允许 `.gd`、`.tscn` 或其他脚本；唯一脚本例外是 API 2 的 `scripts/*.lua`。

## preview

```json
{
  "preview": "Preview.png"
}
```

`preview` 在 `mod.json` 中声明，指向包内 `png/jpg/webp`；文件不存在会报资源缺失。它不是 `content` 条目。

## theme

```json
{
  "type": "theme",
  "id": "example.pack:stone_theme",
  "op": "add",
  "data": {
    "name": "示例灰褐主题",
    "accent": "#858177"
  }
}
```

| 字段 | 说明 |
| --- | --- |
| `name` | 主题显示名 |
| `accent` | 强调色值，合法 HTML 颜色串 |

`theme` 属于 LOCAL，可以引用 `sync: false` 的本地配置：

运行时由 `ui/skin.gd` 读取 `DB.last("theme")`：**最后一个已加载且未移除的 `theme` 条目**的 `accent` 会写入 `Label`、`Button`、`OptionButton`、`CheckButton`、`PopupMenu`、`MenuButton`、`LineEdit` 的 `font_hover_color` 与 `font_pressed_color`（悬停/按下文字色）。未写 `accent` 或没有 `theme` 条目时使用默认强调色 `e6bb78`。焦点框、`PrimaryAction` 按钮背景、进度条等其余样式在 `0.81.0` 仍使用内置 `ACCENT` 常量，不会随 `accent` 改变。`accent` 必须是合法 HTML 颜色串。

`mod.json` 片段：

```json
{
  "settings": {
    "accent": {
      "type": "choice",
      "default": "#858177",
      "options": ["#858177", "#3366cc"],
      "label": "主题强调色",
      "sync": false
    }
  }
}
```

`content/Theme.json` 片段：

```json
{
  "type": "theme",
  "id": "example.pack:stone_theme",
  "op": "add",
  "data": {
    "name": "示例灰褐主题",
    "accent": { "setting": "accent" }
  }
}
```

## audio 与 music

```json
{
  "type": "audio",
  "id": "example.pack:custom_click",
  "op": "add",
  "data": {
    "name": "示例音效",
    "sound": "Audio/CustomClick.ogg"
  }
}
```

```json
{
  "type": "music",
  "id": "example.pack:menu_theme",
  "op": "add",
  "data": {
    "name": "示例菜单音乐",
    "place": "menu",
    "sound": "Audio/MenuTheme.ogg"
  }
}
```

规则：

- `audio`、`music`、`voice` 必须有 `sound`，扩展名 `ogg/wav/mp3`。
- `music.place` 只能取 `menu` 或 `field`。
- 声音文件必须在包内且真实存在。
- `audio` 的原版核心 id 取自原版 `audio` 条目的音频键名；引擎动态缓存键不是核心 id。
- `audio` 安装时会把 `sound` 放进 `SoundBank.CLIPS`，键名是条目 id 去掉 `core:` 前缀；所以用 `op: patch` / `replace` 写 `core:ui_click` 这类 id 可以替换对应原版音效。新增的 `包id:键名` 条目会以完整 id 存入，但原版播放器只按内置键名取音效，新键不会自动播放；设备音效请直接写 `device.sound`。
- `music` 在 `audio/game_audio.gd set_ambience(place)` 中按加载顺序收集所有 `place` 匹配的条目，作为该场景的自定义曲目列表循环播放；`field` 有自定义曲目时替代原版战场曲目列表，`menu` 自定义曲目也进入同一播放器；未配置时使用原版曲目。`name` 仅作条目显示名，不参与筛选。
- `audio`、`music`、`theme` 都是 LOCAL 条目，不参与联机同步内容哈希。

## voice

`voice` 是**单事件语音替换钩子**：每个条目只提供一段音频，并只替换一个语音事件；它不是包含多段录音的整包声库。

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `name` | 否 | 语言/语音显示名；缺省显示条目 id。新增语言会把它写入语言选择列表 |
| `sound` | 是 | 包内相对路径，扩展名 `ogg/wav/mp3`；API 2 会实际加载为 `AudioStream`，文件损坏或不可解码会被拒绝 |
| `event` | 否 | 要替换的语音事件名，缺省 `battle_ready`；写了就必须是非空字符串 |

原版语音核心 id 有 `en`、`ru`、`de`、`ja`、`zh`、`he`、`es`、`fr`。新增语音条目使用 `包id:键名` 形式的 id，启用后会追加进 `CrewLanguages.IDS`，并出现在全局音频设置的“车组语音”、载具设计的 `crew_language` 以及乘员的“个人语言”选项中。

### 0.81.0 实际加载规则

- 新增的模组语言 id 含冒号 `:` 时，游戏以原版中文语音包 `assets/audio/crew/zh/lines.json` 作为基础台词库：字幕、其他事件和未匹配到 `event` 的片段全部沿用原版中文车组。
- 播放当前事件时，只有条目自带的 `event` 与正在播放的语音事件相等，才会把音频换成该条目的 `sound`；若未写 `event`，只替换 `battle_ready`。
- 同一事件有多个变体时（例如 `battle_ready` 有两段），该事件的所有变体都会播放同一段 `sound`。
- 全局音频设置与乘员“个人语言”里的试听按钮直接播放 `sound`，不需要触发事件。
- 替换原版语言：对 `core:en`、`core:ru`、`core:de`、`core:zh` 等原版 id 使用 `op: patch` 或 `op: replace`，写 `sound` 与 `event`。这只替换该语言对应事件的音频，其他事件仍用原版音频；需保留原语言 id，不要另造新语言 id。
- `ja` 正常播放走独立的 `ja_v2` 日语声库，不经过 `voice.sound` 替换路径（试听仍会播放 `sound`）；不要把 `voice` 当作日语车组替换方案。
- `voice` 属于 LOCAL 类型，不参与联机同步内容哈希；各端按本机安装的语音模组播放。

限制：

- 一个 `voice` 条目只能替换一个事件，不能新增事件、按岗位拆分录音或提供同一事件的随机多段音频。
- 自定义新语言除被替换的那个事件外，其余语音全部沿用中文车组。
- `event` 写错或无效果的事件名不会在校验阶段报错，但它永远不会匹配，条目只会在试听时发声。

### 示例：新增语音语言

`content/Voice.json`：

```json
{
  "type": "voice",
  "id": "example.pack:custom_voice",
  "op": "add",
  "data": {
    "name": "示例语音包",
    "sound": "Audio/BattleReady.ogg",
    "event": "battle_ready"
  }
}
```

启用后在全局音频设置选择“示例语音包”，或把载具的 `crew_language` / 乘员个人语言设为 `example.pack:custom_voice`；`battle_ready` 事件会播放 `Audio/BattleReady.ogg`，其他事件沿用中文车组。

### 示例：替换原版英语的单个事件

```json
{
  "type": "voice",
  "id": "core:en",
  "op": "patch",
  "data": {
    "sound": "Audio/CustomReady.ogg",
    "event": "battle_ready"
  }
}
```

### 0.81.0 语音事件（92 个）

以下名称来自 `audio/crew_voice.gd` 的 `EVENTS`，与原版 `assets/audio/crew/zh/lines.json` 的 `events` 键一致；`voice.event` 必须取其中一个才有实际效果。

```text
battle_ready  ready_ack  driver_ready  gunner_ready  loader_ready  start  enemy_seen  contact_ack
enemy_lost  friendly_lost  kill  win  loss  draw  reload_start  reload_done
ammo_changed  ammo_low  ammo_empty  weapon_fault  aps_intercept  aps_depleted  aps_fault  shot
hit  blocked  ricochet  penetrated  attack  breach  engine_start_command  engine_stop_command
range_tank  engine_running  engine_damage  engine_failure  engine_heat  track_damage  track_failure  tire_damage
tire_failure  drive_failure  traverse_damage  elevation_damage  gun_drive_failure  fuel_damage  rack_damage  cooling_damage
crew_injury  self_injury  self_injury_urgent  self_injury_hysterical  crew_down  crew_down_driver  crew_down_gunner  crew_down_loader
crew_down_commander  crew_lost  crew_switch  self_aid_started  assist_aid_started  aid_finished  medkit_unavailable  medkit_destroyed
fire  engine_fire  extinguish_start  extinguished  extinguisher_empty  repair_start  repair_done  repair_interrupted
engine_restored  track_restored  weapon_restored  capture_start  captured  capture_lost  ahead  behind
ending  catastrophe  wreck  calm_down  crew_check  crew_answer_ok  crew_call_silent  dismount_start
dismount_check  remount_done  outside_call  battle_relief
```

## crew_look 与 crew_head

`crew_look` 字段：

`binding_version`（1 或 2，默认 1）、`name`、`model`、`avatar`、`portrait`

```json
{
  "type": "crew_look",
  "id": "example.pack:crew_look",
  "op": "add",
  "data": {
    "binding_version": 2,
    "name": "示例乘员外观",
    "model": "Models/Crew.glb",
    "avatar": "UI/CrewAvatar.png",
    "portrait": "UI/CrewPortrait.png"
  }
}
```

`crew_head` 字段：

`name`、`role`、`model`、`replace_headgear`

- `crew_head` 必须有 `model`。
- `role` 必须是原版乘员岗位列表（`driver`、`commander`、`gunner`、`loader`、`radio_operator`）中的有效岗位；缺省或写错会报校验错误。
- `crew_head`、`crew_look` 等引用资源时，路径与文件必须有效。
- `crew_look.binding_version` 只支持 `1` 或 `2`；`1` 是旧版官方一代骨架，仍兼容保留，`2` 是新版骨架。
- 若使用 `base`，必须是同类型原版 `core:` id。

`crew_look` 运行规则：

- `model` 必须能在场景内找到 `Skeleton3D`，且满足 `binding_version` 的骨架要求：`1` 需要官方一代骨架的骨名集合，`2` 需要 `assets/crew/skeleton_v2.json` 中全部核心骨名。骨架缺失或骨名不全时，自定义模型会被忽略并回退官方乘员模型，不会导致崩溃。
- `avatar` 用作乘员状态面板的圆形头像；`portrait` 用作乘员卡片点击后的照片弹窗。
- 未指定个人 `look.model` 时，使用最后一个未移除的 `crew_look` 作为默认；个人界面可在全部已加载条目中选择。

`crew_head` 运行规则：

- `role` 与 `model` 都必需。装备到模型时隐藏原头部表面与 `Eyes*` 网格，再把自定义 `model` 挂到 `Head` 骨骼下。
- `replace_headgear` 缺省为 `true`；为 `true` 时同时隐藏原版头盔/帽子节点，为 `false` 时保留原头饰。
- 未指定个人 `look.head` 时，`Mods.crew_head(role)` 使用**最后一个加载且未移除、`role` 匹配的条目**；同岗位配置多个时后加载者覆盖默认选择。

## livery

`livery` 字段：`name`、`base`、`texture`。

- `base` 必须是原版 `livery` 的 `core:` id；完整列表见游戏 **MOD 管理器 → 开发者** 面板。
- `texture` 是包内贴图路径，运行时作为 `pattern_mask` 图案遮罩叠加，颜色仍来自 `base` 原版预设的调色板；它不会直接覆盖成整张成品涂装。涂装选择卡片与缩略图则直接显示 `texture`。
- 未写 `base` 时运行期会回退到第一个原版预设，容易得到非预期配色/图案，建议始终显式写 `base`。
- 新增条目会写入原版涂装预设表并出现在涂装选择列表中。
- `0.81.0` 的 `livery` 原版预设共 72 个，包括新增的 `F` 法制系列 `CAM_F_001`～`CAM_F_012`。
- 不要在没有确认原版 id 的情况下手写 `base`；从开发者面板复制完整 `core:` id 最稳妥。

## 本地配置与联机

- 视觉/音频/语音/主题等 LOCAL 内容可使用 `sync: false` 配置，这些配置不参与联机同步，也不进入同步内容哈希。
- 其他内容使用 `sync: true`（默认）或引用内置值，保证联机内容一致。
- 改配置后需要重启；配置值在 `mods/configs/<id>.json`。
- 使用 `settings` 需要 `official.config_ui` 启用。
