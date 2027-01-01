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
| `voice` | `name`(str), `sound`(str), `event`(str) | `event` 必须是当前版本有效的语音事件名 |
| `crew_look` | `binding_version`(num), `name`(str), `model`(str), `avatar`(str), `portrait`(str) | `binding_version` 只支持 `1` 或 `2` |
| `crew_head` | `name`(str), `role`(str), `model`(str), `replace_headgear`(bool) | `model` 必需；`role` 取原版岗位 |
| `livery` | `name`(str), `base`(str), `texture`(str) | `base` 必须是原版 `core:` 涂装 id |
| `template` | 仅官方库声明 | 第三方只通过条目的 `template` 字段引用，不在内容里自建模板 |

`decal`、`fx` 只出现在 LOCAL 配置允许列表中；`0.80.0` 的 `fields.json` 没有列出这两个条目类型。除非后续游戏版本明确提供对应 `type` 与字段，否则不要在 `content/` 中自建 `decal`/`fx` 条目。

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
  "id": "biancao.example:stone_theme",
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
  "id": "biancao.example:stone_theme",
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
  "id": "biancao.example:custom_click",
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
  "id": "biancao.example:menu_theme",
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

## voice

| 字段 | 说明 |
| --- | --- |
| `name` | 显示名 |
| `sound` | 包内音频文件，扩展名 `ogg/wav/mp3` |
| `event` | 语音事件字符串；按游戏当前版本的事件定义填写 |

原版语音核心 id 有 `en`、`ru`、`de`、`ja`、`zh`、`he`、`es`、`fr`。`event` 必须使用游戏当前版本有效的事件名；可在开发者面板或既有原版 `voice` 条目中核对，不要凭空造事件名。若只替换原版语音，优先确认 `voice` 条目与事件名的对应关系。

## crew_look 与 crew_head

`crew_look` 字段：

`binding_version`（1 或 2，默认 1）、`name`、`model`、`avatar`、`portrait`

```json
{
  "type": "crew_look",
  "id": "biancao.example:crew_look",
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
- `role` 必须是原版乘员岗位列表中的有效岗位。
- `crew_head`、`crew_look` 等引用资源时，路径与文件必须有效。
- `crew_look.binding_version` 只支持 `1` 或 `2`。
- 若使用 `base`，必须是同类型原版 `core:` id。

## livery

`livery` 字段：`name`、`base`、`texture`。

- `base` 必须是原版 `livery` 的 `core:` id；完整列表见游戏 **MOD 管理器 → 开发者** 面板。
- `texture` 是包内贴图路径。
- `0.80.0` 的 `livery` 原版预设共 72 个，包括新增的 `F` 法制系列 `CAM_F_001`～`CAM_F_012`。
- 不要在没有确认原版 id 的情况下手写 `base`；从开发者面板复制完整 `core:` id 最稳妥。

## 本地配置与联机

- 视觉/音频/语音/主题等 LOCAL 内容可使用 `sync: false` 配置，这些配置不参与联机同步，也不进入同步内容哈希。
- 其他内容使用 `sync: true`（默认）或引用内置值，保证联机内容一致。
- 改配置后需要重启；配置值在 `mods/configs/<id>.json`。
- 使用 `settings` 需要 `official.config_ui` 启用。

## 排查清单

- [ ] `preview`、`texture`、`sound`、`model` 等文件都在包内
- [ ] 图片/模型/声音扩展名符合允许列表
- [ ] `music.place` 是 `menu` 或 `field`
- [ ] API 2 模型是 PackedScene 且网格数量在 1~256
- [ ] `crew_look.binding_version` 是 1 或 2
- [ ] `crew_head.role` 是有效岗位
- [ ] `livery.base` 是从当前版本复制的原版 `core:` 涂装 id
- [ ] 非 LOCAL 条目没有引用 `sync: false` 的配置
