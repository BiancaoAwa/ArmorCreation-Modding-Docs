# 条目类型与字段速查

对应游戏 `0.80.0` 的条目规范。本页把 `fields.json` 允许的字段与类型集中列出：**表中没有列出的字段不允许写入；没有列出的 `type` 不能通过数据包新增。**

## 怎么读这页

- 字段名、类型名与报错文本保留英文原名，便于直接对照游戏与开发者面板。
- 字段后的括号是字段类型，例如 `mass_kg`（pos）表示必须大于 0。
- 先按 [API 分组](#按-api-分组) 确认类型是否可用，再查 [全部类型与字段类型](#全部类型与字段类型)。
- 各类型的详细用法见对应专题页：[护甲、复合装甲与附加板](ArmorCompositePlate.md)、[地图与布局](MapAuthoring.md)、[视觉、音频与本地内容](VisualsAudioLocale.md)、[API 2 与 Lua](Api2.md)。

## 字段类型系统

| 类型标签 | 含义 | 规则 |
| --- | --- | --- |
| `str` | 字符串 | 非空字符串；资源路径字段还要求文件存在且路径安全 |
| `num` | 非负数 | ≥0 的有限数，可为小数 |
| `pos` | 正数 | >0 的有限数，可为小数 |
| `bool` | 布尔值 | `true` / `false` |
| `list` | 数组 | JSON 数组，元素要求由具体类型另定 |
| `map` | 对象 | JSON 对象，键与值要求由具体类型另定 |
| `color` | 颜色 | 合法 HTML 颜色字符串，如 `#7f8b86` |
| `vec` | 三维向量 | 恰好 3 个数字的数组；`protection` 每项还要求 ≥0 |

`data` 顶层字段值可以写成 `{"setting": "配置键"}`，加载时替换为配置值；只有 LOCAL 类内容可以引用 `sync: false` 的本地配置。

## 按 API 分组

| 范围 | 类型 |
| --- | --- |
| 通用数据条目 | `armor`、`composite`、`machine_gun`、`ammo`、`research`、`economy`、`engine`、`suspension`、`part`、`aps`、`smoke`、`gun`、`autocannon`、`plate`、`hull`、`turret`、`airframe`、`wing`、`rotor`、`air_engine`、`map`、`crew_look`、`crew_head`、`voice`、`audio`、`music`、`theme`、`livery` |
| API 1 受限类型 | `missile` 只能写 `name`、`mass_kg`、`speed_m_s`、`cost`、`base` |
| API 2 专属/扩展 | 独立 `missile`、`launcher`、`device`、`component`、`service`、`event`；仅 API 2 可声明完整 `missile` 契约 |
| 仅官方库 | `template` |

API 1 的 `missile` 写其余字段一律报“需要 API 2”；API 2 的 `device`、`launcher`、`component`、`service`、`event`、独立 `missile` 只能来自模组自己的命名空间。

## 全部类型与字段类型

| type | 字段（类型） |
| --- | --- |
| `armor` | `name`(str), `base`(str), `color`(color), `density_kg_m3`(num), `protection`(vec), `durability`(num) |
| `composite` | `name`(str), `shell_mm`(num), `layers`(list) |
| `machine_gun` | `name`(str), `base`(str), `caliber_mm`(pos), `length_m`(pos), `mass_kg`(pos), `rate_rpm`(pos), `reload_s`(pos), `spread`(num), `recoil`(num), `heavy`(bool), `model`(str), `scale`(pos), `offset_m`(vec), `color`(color), `sound`(str), `ammo`(str) |
| `ammo` | `name`(str), `speed_m_s`(pos), `penetration_mm`(num) |
| `missile` | `name`(str), `base`(str), `mass_kg`(pos), `speed_m_s`(pos), `cost`(num), `stock_m`(vec), `caliber_mm`(pos), `penetration_mm`(num), `damage`(pos), `flight_s`(pos), `control`(str), `warhead`(str), `attack`(str), `model`(str), `flight_model`(str), `icon`(str), `sound`(str), `motor_sound`(str), `trail`(num), `interface`(str), `allow`(list), `deny`(list), `phase`(num) |
| `launcher` | `name`(str), `model`(str), `icon`(str), `size_m`(vec), `mass_kg`(pos), `cost`(num), `ports`(list), `style`(str), `interface`(str), `allow`(list), `deny`(list), `remote`(bool), `phase`(num), `hosts`(list) |
| `device` | `name`(str), `category`(str), `translations`(map), `model`(str), `icon`(str), `sound`(str), `size_m`(vec), `mass_kg`(pos), `center_m`(vec), `collision_m`(vec), `durability`(pos), `vehicles`(list), `mounts`(list), `parameters`(map), `components`(list), `key`(str), `power`(str), `period_s`(pos), `enabled`(bool), `action`(str) |
| `component` | `version`(str), `fields`(map), `handler`(str), `requires`(list) |
| `service` | `version`(str), `fields`(map), `handler`(str) |
| `event` | `version`(str), `fields`(map) |
| `research` | `name`(str), `branch`(str), `era`(num), `lane`(num), `points`(num), `funds`(num), `requires`(list), `description`(str) |
| `economy` | `name`(str), `cash_factor`(num), `research_factor`(num), `order_factor`(num), `enabled`(bool) |
| `engine` | `name`(str), `base`(str), `power_kw`(pos), `mass_kg`(pos) |
| `suspension` | `name`(str), `base`(str), `spring`(num), `damping`(num), `travel_m`(pos), `mass_kg`(pos) |
| `part` | `name`(str), `base`(str), `mass_kg`(pos), `model`(str), `size_m`(vec) |
| `aps` | `name`(str), `base`(str), `mass_kg`(pos), `cost`(num), `durability`(pos), `armor_mm`(num), `charges`(pos), `cooldown_s`(pos), `range_m`(pos), `half_angle_deg`(pos) |
| `smoke` | `name`(str), `count`(pos), `pattern`(num), `spacing_m`(pos), `fan_deg`(num), `elevation_deg`(num) |
| `gun` | `name`(str), `caliber_mm`(pos), `barrel_calibers`(pos) |
| `autocannon` | `name`(str), `caliber_mm`(pos), `barrel_calibers`(pos), `capacity`(pos) |
| `plate` | `name`(str), `width_m`(pos), `height_m`(pos), `thickness_mm`(pos), `model`(str) |
| `hull` / `turret` | `name`(str), `length_m`(pos), `width_m`(pos), `height_m`(pos) |
| `airframe` | `name`(str), `section`(num), `length_m`(pos), `width_m`(pos), `height_m`(pos) |
| `wing` | `name`(str), `span_m`(pos), `root_chord_m`(pos), `tip_chord_m`(pos), `sweep_deg`(num) |
| `rotor` | `name`(str), `blades`(num), `radius_m`(pos), `root_chord_m`(pos), `tip_chord_m`(pos) |
| `air_engine` | `name`(str), `tune`(pos), `diameter`(pos), `length`(pos), `air`(pos), `pipe`(pos), `radiator`(pos) |
| `map` | `name`(str), `layout`(str), `heightfield`(str), `surface_mask`(str), `minimap`(str), `preview`(str), `model`(str) |
| `crew_look` | `binding_version`(num), `name`(str), `model`(str), `avatar`(str), `portrait`(str) |
| `crew_head` | `name`(str), `role`(str), `model`(str), `replace_headgear`(bool) |
| `voice` | `name`(str), `sound`(str), `event`(str) |
| `audio` | `name`(str), `sound`(str) |
| `music` | `name`(str), `place`(str), `sound`(str) |
| `theme` | `name`(str), `accent`(color) |
| `livery` | `name`(str), `base`(str), `texture`(str) |
| `template` | `name`(str), `bones`(list), `offset_m`(vec), `color`(color), `metallic`(num), `base`(str)（仅官方库） |

## 通用规则

- 条目结构：`type`、`id` 必填，`op` 默认 `add`，`data` 按 `op` 提供，`template` 可选。
- `id` 必须匹配 `^[a-z0-9_.]+:[A-Za-z0-9_.-]+$`；`add` 的冒号前必须是本包 `id`。
- `base`：必须是 `core:` 下已存在的原版 id（独立 `missile` 除外）；`base` 不能指向模组条目。
- 资源字段：包内相对路径且文件存在；图片 `png/jpg/webp`、模型 `glb/gltf`、声音 `ogg/wav/mp3`、`layout` 为 `.json`。
- `data` 顶层字段值可写 `{"setting": "配置键"}`；非 LOCAL 类型不能引用 `sync: false` 的配置。
- `template` 只引用 `official.base_lib` 的官方模板；需要在 `dependencies` 中声明 `official.base_lib`。
- 枚举与非空列表：`incompatible`、`load_before`、`load_after` 的元素必须是合法模组 id；`vehicles`、`hosts` 这类列表必须使用文档中列出的取值。

## 关键校验

### 护甲与板件

- `armor`：`protection` 每项 ≥0；`density_kg_m3`、`durability` 为有限非负数；`base` 必须是原版护甲 id。
- `composite`：`layers` 不能为空；每层必须是 `{material: 字符串, thickness_mm: >0}`；`material` 可写 `core:`、无前缀核心 id 或已加载模组材料；缺材料报“缺少材料”。模组复合装甲没有 150 mm 总厚上限；`shell_mm` 只要求 ≥0 有限数。
- `plate`：`width_m ≤7.1`、`height_m ≤3.9`、`thickness_mm ≤150`；默认宽 1、高 1、厚 30；超出报“装甲板超出车间尺寸”。
- `part`：`size_m` 每维必须 `>0`；`base` 必须是对应类型的 `core:` 原版 id。

### 武器、乘员与科技

- `research`：`name` ≤64 字符；`branch` 取原版科技分支代码（默认 `H`）；`era ≤5`；`requires` 只能引用存在的 `core:` 原版科技 id。
- `aps`：`base`（缺省取自身去 `core:`）必须是原版 APS 原型 id；`charges` 必须是整数；`half_angle_deg` 默认 90，`>180` 报错；`charges`、`cooldown_s`、`range_m`、`half_angle_deg` 仅在原型支持时允许写。
- `smoke`：参数必须符合原版发烟装置的合法范围。
- `crew_look.binding_version` 只支持 `1` 或 `2`；`crew_head` 必须有 `model`，`role` 取原版乘员岗位列表。
- `music.place` 取 `menu` 或 `field`；`voice`、`audio`、`music` 必须有 `sound`，扩展名 `ogg/wav/mp3`。
- `part`、`crew_head`、`livery` 等类型的 `base` 必须是对应类型的 `core:` 原版 id。

### 航空与地图

- `airframe.section` 必须是 `0~5` 的整数；`rotor.blades` 取 `2~12`，`radius_m ≤20`；`air_engine` 各调校字段必须在原版允许范围内。
- `map`：`layout`、`heightfield`、`surface_mask`、`minimap`、`preview` 五项必填；`layout` 必须是 `.json` 且满足下方地图规则；`model` 可选，提供时用作 `props` 的实例模型。

## API 2 条目要点

| type | 要点 |
| --- | --- |
| `missile` 独立弹种 | 不写 `base` 且 id 不是 `core:*`；必填 `name`、`mass_kg`、`speed_m_s`、`cost`、`stock_m`、`caliber_mm`、`penetration_mm`、`damage`、`flight_s`、`control`、`warhead`、`model`、`icon` |
| `missile` 继承弹种 | 写了 `base` 或 id 为 `core:*`；只允许 `base`、`name`、`mass_kg`、`speed_m_s`、`cost` |
| `launcher` | 必填 `name`、`model`、`icon`、`mass_kg`、`cost`、`size_m`、`ports`、`style`；`style` 取 `tube/box/rail`；`ports` 为 1~16 个 `[x,y,z]`；`hosts` 取 `hull/turret` 或省略 |
| `device` | 必填 `name`、`category`、`model`、`size_m`、`mass_kg`、`vehicles`；`vehicles` ⊆ `tank/helicopter` 且非空；`components` ≤12 |
| `component` | `version` 三段版本、`handler` 函数名、`fields` ≤24 个字段定义；`requires` 为权限数组 |
| `service` | `version` 三段版本、`handler` 函数名、`fields` ≤24 个字段定义 |
| `event` | `version` 三段版本、`fields` ≤24 个字段定义；不需要 `handler` |

`missile` 通用范围：`control` ∈ `manual/sight/lock`；`warhead` ∈ `HE/HEAT/TANDEM`；`attack` ∈ `arc/direct`（默认 `direct`）；`flight_s ≤120`；`speed_m_s ≤10000`；`trail ≤3.0`（默认 `1.0`）；`mass_kg ≤100000`；`phase` 整数且 ≤2；`stock_m` 每维 0.001~40；`caliber_mm`、`penetration_mm` ≥0；`damage >0`。同一 API 2 模组里，`missile` 与 `launcher` 不能共用同一个 id。

`launcher`：`size_m` 每维 0.001~40；`ports` 每个分量绝对值 ≤20；`phase` 整数 ≤2；`hosts` 显式填写时必须非空；`deny` 优先于 `allow`/`interface`。

`device`：`size_m` 与 `collision_m` 每维 0.001~40；`center_m` 每维绝对值 ≤20；`mounts` 省略时允许 `hull`、`turret`、`airframe`；`power` ∈ `none/engine/electric`（默认 `none`）；`period_s` 0.05~10（默认 0.2）；`key` ≤24 字符且是游戏可识别的按键名；`sound` 扩展名 `ogg/wav/mp3`；`parameters` ≤24 个字段定义，键满足 `^[a-z][a-z0-9_]{0,31}$`。

`component`/`service`：`handler` 满足 `^[A-Za-z_][A-Za-z0-9_]{0,48}$`；`fields` 键规则同 `parameters`，字段定义采用 `settings` 同款结构且 `default` 必须通过校验；声明 `component`/`service` 的包必须有 `script`，`requires` 权限必须在 `capabilities` 中。

## 地图 map

完整创建流程、布局示例与排错见[地图与布局](MapAuthoring.md)。

`map` 的 `layout`、`heightfield`、`surface_mask`、`minimap`、`preview` 五项必填；`layout` 必须是 `.json` 并满足：

| 字段 | 规则 |
| --- | --- |
| `size_m` | 地图边长，50~4096 m |
| `relief_m` | 高差，有限数，默认 0 |
| `nodes` | 路网节点 `[[x,z], ...]`，2~4096 个，坐标绝对值 ≤`size_m/2` |
| `roads` | `[[a,b,width], ...]`，≤8192 条；`a`、`b` 为 `nodes` 下标且不相等；`width >0` |
| `spawns` | 恰好 2 个 `[x,z]`，都在地图内且不重合 |
| `objective` | 恰好 3 个数字 `[x,z,radius]`，`radius >0`；不做地图坐标范围校验 |
| `buildings` | `[[x,z,w,h,d], ...]`，≤512 个，坐标在地图内，`w/h/d` 为正 |
| `props` | `[[x,z], ...]`，≤512 个，坐标在地图内；需同时配置 `map.model` 才会生成 |

- 除 `roads` 和 `objective` 外，上述坐标的 `[0]`、`[1]` 都必须在 `[-size_m/2, size_m/2]` 内。
- `heightfield` 的红色通道乘以 `relief_m` 得到地形高度；`surface_mask` 用作地形贴图；`model` 可选，提供时用作 `props` 的实例模型。
- 地图注册进游戏地图列表，并出现在地图选择界面。

## 按错误定位字段

| 报错 | 优先检查 |
| --- | --- |
| `字段无效 xxx` | 字段是否不在上方字段表，或类型/范围不符合（例如 `pos` 写成 0、`vec` 不是 3 个数） |
| `缺少 data.xxx` | 必填字段是否漏写；`base`/`template` 是否无法补齐该字段 |
| `资源缺失` | 资源路径是否在包内、扩展名是否允许、文件是否存在 |
| `需要 API 2` | API 1 的 `missile` 是否写了五个允许字段之外的内容 |
| `继承模式不支持 data.xxx` | 继承弹种是否写了 `base/name/mass_kg/speed_m_s/cost` 之外的字段 |
| `主动防御需要原型 base` | `aps.base` 是否在原版 APS 原型列表中 |
| `装甲板超出车间尺寸` | `plate` 是否超出 7.1 / 3.9 / 150 上限 |
| `缺少材料` | `composite.layers[].material` 是否拼错或目标材料未加载 |
| `条目格式错误` | JSON 是否可解析、是否 UTF-8 无 BOM、顶层是否为对象或数组、是否缺 `type`/`id` |
| `坐标不在地图内 xxx` / `地图边长范围 50–4096 m` | `map.layout` 坐标或 `size_m` 是否越界 |

完整原版 `core:` id 可在游戏 **MOD 管理器 → 开发者** 面板直接查看。
