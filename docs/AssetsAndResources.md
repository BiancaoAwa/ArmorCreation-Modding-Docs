# 资源与模型规范

本页汇总 `0.84.0` 对包内资源路径、图片、音频、3D 模型与资源重定向的校验口径。各字段属于哪个条目类型见[条目类型与字段速查](ReferenceFields.md)；地图专属资源尺寸与布局见[地图与布局](MapAuthoring.md)。

## 资源路径规则

所有资源字段都写**相对模组根目录**的路径，例如 `Models/Device.glb` 或 `Audio/Ready.ogg`。游戏在安装条目时会把它拼成模组目录下的绝对路径。

路径必须同时满足 `mods/package.gd` 的 `safe()` 与 `contained()`：

- 使用 `/` 分隔；不能以 `/` 或盘符开头，不能包含 `..`、反斜杠 `\` 或冒号 `:`。
- 总长度不超过 168 字符；每段不能为空，不能以 `.` 开头或结尾，不能有首尾空白，必须是合法文件名。
- 不能使用 Windows 保留设备名作为文件名主体（`con`、`prn`、`aux`、`nul`、`com0`~`com9`、`lpt0`~`lpt9`）。
- 目录链中不能出现符号链接；文件必须真实存在。
- 允许的扩展名只有 `json`、`png`、`jpg`、`webp`、`ogg`、`wav`、`mp3`、`glb`、`gltf`；资源字段校验按**小写枚举**比较，请统一使用小写扩展名。

不满足时常见报错是“资源缺失”“图片格式错误”“模型格式错误”“声音格式错误”。

## 字段与资源类型

| 资源类型 | 允许扩展名 | 使用字段 |
| --- | --- | --- |
| 图片 | `png`、`jpg`、`webp` | `icon`、`texture`、`preview`、`minimap`、`heightfield`、`surface_mask`、`avatar`、`portrait` |
| 音频 | `ogg`、`wav`、`mp3` | `voice.sound`、`audio.sound`、`music.sound`、`machine_gun.sound`、`missile.sound`、`missile.motor_sound`、`device.sound` |
| 模型 | `glb`、`gltf` | `model`、`flight_model` |
| 布局 JSON | `json` | `map.layout` |
| Lua 脚本 | `.lua` | `mod.json.script`，必须位于 `scripts/` 内，不是内容条目字段 |

## 图片资源

- 只能是 `png`、`jpg`、`webp`，且通过路径安全检查、文件存在。
- 运行时通过 `Image.load_from_file` 解码，成功后会生成 mipmap 并转成 `ImageTexture`。
- 图片宽或高超过 2048 会触发“大贴图”警告，但**不会拒绝加载**；为避免显存与加载耗时问题，建议把贴图控制在 2048×2048 以内。
- `preview` 是模组列表预览图，在 `mod.json` 中直接校验路径与扩展名；`minimap`、`heightfield`、`surface_mask` 的地图专用比例与尺寸要求见[地图与布局](MapAuthoring.md)。
- `crew_look.avatar` 用作乘员状态面板圆形头像；`crew_look.portrait` 用作点击乘员卡片后的照片弹窗。
- `livery.texture` 是涂装图案遮罩，最终颜色仍取自 `base` 原版预设的调色板。

## 音频资源

- 只能是 `ogg`、`wav`、`mp3`。分别用 `AudioStreamOggVorbis`、`AudioStreamWAV`、`AudioStreamMP3` 加载。
- API 2 包在加载校验阶段会实际读取条目中的 `sound` 与 `motor_sound`，读不出合法 `AudioStream` 会报“无法加载”；API 1 的 `audio` 条目安装时也只在成功读成 `AudioStream` 时写入音效表。
- `voice` 只替换单个语音事件，`audio` 覆盖原版音效的键名规则与 `music` 播放列表规则见[视觉、音频与本地内容](VisualsAudioLocale.md)。
- 游戏不强制采样率或声道数；为避免叠加后削波，建议统一做响度控制并在实机混音环境试听。

## 3D 模型（glTF / GLB）

### 文件与解析限制

- 只接受 `glb`、`gltf`；外部引用不受支持：`buffers` 与 `images` 中的 `uri` 必须是内嵌的 `data:` URI，不能指向同目录的其他文件。
- `extensionsUsed` 只允许 `KHR_materials_unlit`、`KHR_texture_transform`、`KHR_materials_emissive_strength`；使用其他扩展会导致模型加载失败。
- 解析通过后会生成 `PackedScene` 并缓存；不要依赖外部纹理文件或未列出的导出扩展。

### API 2 包的模型检查

API 2 包在安装校验时会对模型字段做加载检查：

- `model`、`flight_model` 必须能加载成 `PackedScene`，否则报“模型格式错误”或“无法加载”。
- 实例化后必须有 **1~256 个 `MeshInstance3D`**，且每个节点的 `mesh` 都非空；否则报“模型需要 1 至 256 个网格”。
- API 1 包只检查扩展名、路径安全与文件存在，不预加载模型；坏模型可能到运行期才暴露问题，建议仍在本地先验证。

### 各类型模型约定

| 类型 | 模型用途与要求 |
| --- | --- |
| `crew_look.model` | 需要包含 `Skeleton3D` 并满足 `binding_version` 的骨架要求，否则回退官方身体；模型不匹配不会崩溃 |
| `crew_head.model` | 作为自定义头部挂到 `Head` 骨骼；`role` 必填，`replace_headgear` 缺省 `true` |
| `plate.model` | 实例化后按装甲板 `width`、`height`、`thickness × 0.001` 缩放；仅在 `plate` 仍指向该 `mod_preset` 且模组启用时使用 |
| `map.model` | 可选，提供时用作地图 `props` 的实例模型；布局与坐标规则见[地图与布局](MapAuthoring.md) |
| `missile.model` / `launcher.model` / `device.model` | API 2 条目模型的可见外观；独立导弹、发射架、设备按各自契约填写并检查网格数 |
| `missile.flight_model` | 导弹飞行阶段使用的模型；和 `model` 一样接受 API 2 的 PackedScene 与网格检查 |
| `machine_gun.model` | 机枪外观模型；省略时沿用 `base` 或原版模型 |
| `part.model` | `0.84.0` 会做格式与资源检查，但安装与渲染**不使用**该字段；装饰件模型实际取 `base` 对应原版模型，缺省回退 `crate` |

## 资源重定向 assets_redirects

`mod.json` 的 `assets_redirects` 把原版 `res://assets/...` 路径映射到包内资源：

```json
{
  "assets_redirects": {
    "res://assets/sounds/engine_diesel.ogg": "Audio/EngineDiesel.ogg"
  }
}
```

- key 必须以 `res://assets/` 开头，且去掉 `res://` 后满足安全路径规则。
- value 必须是包内安全相对路径，目标文件必须存在，且扩展名与 key 完全相同。
- 重定向在资源加载入口生效，可以用来替换原版声音、贴图或模型；不能用它绕过条目字段校验。
- 多个包重定向同一个 key 时，后加载的包覆盖先加载的值；请通过依赖或加载顺序明确预期。
- 重定向目标文件不会通过条目资源字段流程加入 `sync_files`；联机时确保所有玩家本地安装同一重定向包。

## 本地资源与联机同步

- 非 `LOCAL` 条目通过资源字段引用的文件会按相对路径计入同步文件清单，参与联机内容校验。
- `LOCAL` 类条目（`template`、`voice`、`audio`、`music`、`crew_look`、`crew_head`、`theme`、`livery`、`decal`、`fx`）引用的资源只影响本机，不计入同步清单；本地资源可以引用 `settings` 中 `sync: false` 的配置。
- API 2 的 Lua 脚本 `scripts/*.lua` 会计入同步文件，但带脚本的包本身不能用于联机，详见[兼容性与版本边界](Compatibility.md)。

## 常见资源错误

| 报错 | 优先检查 |
| --- | --- |
| `资源缺失` | 路径是否相对包根、文件是否存在、是否用了 `..`、反斜杠或绝对路径 |
| `图片格式错误` | 扩展名是否为小写 `png`/`jpg`/`webp` |
| `模型格式错误` | 扩展名是否为小写 `glb`/`gltf`；文件是否能被解析成场景 |
| `声音格式错误` | 扩展名是否为小写 `ogg`/`wav`/`mp3` |
| `无法加载` | 文件是否损坏；glTF 是否外链了纹理/缓冲、是否用了不允许的扩展 |
| `模型需要 1 至 256 个网格` | 模型是否至少包含一个带 mesh 的 `MeshInstance3D`，且网格节点不超过 256 个 |
| `资源重定向错误` | key 是否以 `res://assets/` 开头、value 是否安全相对路径、两边扩展名是否一致 |
| `缺少重定向资源` | 重定向目标文件是否真实存在于包内 |

## 资源提交前检查清单

1. 所有资源路径都是包内相对路径、正斜杠、小写扩展名，没有中文空格或 Windows 保留名。
2. 图片尺寸不超过 2048×2048；地图资源比例符合[地图与布局](MapAuthoring.md)。
3. 模型使用内嵌 `data:` URI，不依赖外部纹理，扩展只使用白名单中的三项。
4. API 2 模型先确认 1~256 个非空 `MeshInstance3D`，音频能完整解码。
5. 需要联机的数据包不使用 `LOCAL` 资源保存关键玩法数值，也不依赖未同步的 `assets_redirects`。
