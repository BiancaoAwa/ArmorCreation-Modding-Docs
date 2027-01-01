# 条目类型与字段速查

对应游戏 `0.80.0` 的 `fields.json`。表中没有列出的字段不允许写入；没有列出的 `type` 不能通过数据包新增。

## 按 API 分组

| 范围 | 类型 |
| --- | --- |
| 通用数据条目 | `armor`、`composite`、`machine_gun`、`ammo`、`research`、`economy`、`engine`、`suspension`、`part`、`aps`、`smoke`、`gun`、`autocannon`、`plate`、`hull`、`turret`、`airframe`、`wing`、`rotor`、`air_engine`、`map`、`crew_look`、`crew_head`、`voice`、`audio`、`music`、`theme`、`livery` |
| API 1 受限类型 | `missile` 只能写 `name`、`mass_kg`、`speed_m_s`、`cost`、`base` |
| API 2 专属/扩展 | 独立 `missile`、`launcher`、`device`、`component`、`service`、`event`；仅 API 2 可声明完整 `missile` 契约 |
| 仅官方库 | `template` |

API 1 的 `missile` 其余字段一律报“需要 API 2”；API 2 的 `device`、`launcher`、`component`、`service`、`event`、独立 `missile` 只能来自模组自己的命名空间。

## 全部类型

| type | 字段 |
| --- | --- |
| `armor` | `name`, `base`, `color`, `density_kg_m3`, `protection`(vec3≥0), `durability` |
| `composite` | `name`, `shell_mm`, `layers`(≥1：`[{material, thickness_mm>0}]`) |
| `machine_gun` | `name`, `base`, `caliber_mm`, `length_m`, `mass_kg`, `rate_rpm`, `reload_s`, `spread`, `recoil`, `heavy`, `model`, `scale`, `offset_m`(vec), `color`, `sound`, `ammo` |
| `ammo` | `name`, `speed_m_s`, `penetration_mm` |
| `missile` | `name`, `base`, `mass_kg`, `speed_m_s`, `cost`, `stock_m`(vec), `caliber_mm`, `penetration_mm`, `damage`, `flight_s`, `control`, `warhead`, `attack`, `model`, `flight_model`, `icon`, `sound`, `motor_sound`, `trail`, `interface`, `allow`, `deny`, `phase` |
| `launcher` | `name`, `model`, `icon`, `size_m`(vec), `mass_kg`, `cost`, `ports`, `style`, `interface`, `allow`, `deny`, `remote`, `phase`, `hosts` |
| `device` | `name`, `category`, `translations`(map), `model`, `icon`, `sound`, `size_m`, `mass_kg`, `center_m`, `collision_m`, `durability`, `vehicles`, `mounts`, `parameters`, `components`, `key`, `power`, `period_s`, `enabled`, `action` |
| `component` | `version`, `fields`, `handler`, `requires` |
| `service` | `version`, `fields`, `handler` |
| `event` | `version`, `fields` |
| `research` | `name`, `branch`, `era`, `lane`, `points`, `funds`, `requires`, `description` |
| `economy` | `name`, `cash_factor`, `research_factor`, `order_factor`, `enabled` |
| `engine` | `name`, `base`, `power_kw`, `mass_kg` |
| `suspension` | `name`, `base`, `spring`, `damping`, `travel_m`, `mass_kg` |
| `part` | `name`, `base`, `mass_kg`, `model`, `size_m` |
| `aps` | `name`, `base`, `mass_kg`, `cost`, `durability`, `armor_mm`, `charges`, `cooldown_s`, `range_m`, `half_angle_deg` |
| `smoke` | `name`, `count`, `pattern`, `spacing_m`, `fan_deg`, `elevation_deg` |
| `gun` | `name`, `caliber_mm`, `barrel_calibers` |
| `autocannon` | `name`, `caliber_mm`, `barrel_calibers`, `capacity` |
| `plate` | `name`, `width_m`(≤7.1), `height_m`(≤3.9), `thickness_mm`(≤150), `model` |
| `hull` / `turret` | `name`, `length_m`, `width_m`, `height_m` |
| `airframe` | `name`, `section`(0~5 整数), `length_m`, `width_m`, `height_m` |
| `wing` | `name`, `span_m`, `root_chord_m`, `tip_chord_m`, `sweep_deg` |
| `rotor` | `name`, `blades`(2~12), `radius_m`(≤20), `root_chord_m`, `tip_chord_m` |
| `air_engine` | `name`, `tune`, `diameter`, `length`, `air`, `pipe`, `radiator`；调校范围见 `aviation/powerplant.gd` 的 `LIMIT` |
| `map` | `name`, `layout`, `heightfield`, `surface_mask`, `minimap`, `preview`, `model` |
| `crew_look` | `binding_version`(1/2，默认 1), `name`, `model`, `avatar`, `portrait` |
| `crew_head` | `name`, `role`, `model`, `replace_headgear` |
| `voice` | `name`, `sound`, `event` |
| `audio` | `name`, `sound` |
| `music` | `name`, `place`(menu/field), `sound` |
| `theme` | `name`, `accent` |
| `livery` | `name`, `base`, `texture` |
| `template` | `name`, `bones`, `offset_m`, `color`, `metallic`, `base`（仅官方库） |

## 通用规则

- 字段类型：`str` 非空字符串；`num` ≥0 有限数；`pos` >0 有限数；`bool` 布尔；`list` 数组；`map` 对象；`color` 合法 HTML 颜色；`vec` 恰好 3 个数字的数组。
- `base`：必须是 `core:` 下已存在的原版 id（独立 `missile` 除外）。
- 资源字段：包内相对路径且文件存在；`png/jpg/webp`、`glb/gltf`、`ogg/wav/mp3`、`layout` 为 `.json`。
- `data` 顶层字段值可写 `{"setting": "配置键"}`；非 LOCAL 类型不能引用 `sync: false` 的配置。
- `template` 只引用 `official.base_lib` 的官方模板；需要在 `dependencies` 中声明 `official.base_lib`。

## 关键校验

- `armor`：`protection` 每项 ≥0；`density_kg_m3`、`durability` 为有限非负数。
- `composite`：`layers` 不能为空；每层必须是 `{material: 字符串, thickness_mm: >0}`；缺材料报“缺少材料”。模组复合装甲没有 150 mm 总厚上限；`shell_mm` 只要求 ≥0 有限数。
- `plate`：`width_m ≤7.1`、`height_m ≤3.9`、`thickness_mm ≤150`；默认宽 1、高 1、厚 30；超出报“装甲板超出车间尺寸”。
- `research`：`name` ≤64 字符；`branch` 取 `Tech.BRANCHES`（默认 `H`）；`era ≤5`；`requires` 只能引用存在的 `core:` 原版科技 id。
- `aps`：`base`（缺省取自身去 `core:`）必须在 `APS.PARTS` 中；`charges` 必须是整数；`half_angle_deg` 默认 90，`>180` 报错；`charges`、`cooldown_s`、`range_m`、`half_angle_deg` 仅在原型支持时允许写。
- `smoke`：参数必须通过 `Smoke.valid_part`。
- `music.place` 取 `menu` 或 `field`；`voice`、`audio`、`music` 必须有 `sound`，扩展名 `ogg/wav/mp3`。
- `crew_look.binding_version` 只支持 `1` 或 `2`；`crew_head` 必须有 `model`，`role` 取 `Crew.ROLES`；`airframe.section` 必须是 `0~5` 的整数；`rotor.blades` 取 `2~12`，`radius_m ≤20`；`air_engine` 各调校字段必须在 `LIMIT` 范围内。
- `part`、`crew_head`、`livery` 等类型的 `base` 必须是对应类型的 `core:` 原版 id。
- `part.size_m` 每维必须 `>0`。

## API 2 条目要点

| type | 要点 |
| --- | --- |
| `missile` 独立弹种 | 不写 `base` 且 id 不是 `core:*`；必填 `name mass_kg speed_m_s cost stock_m caliber_mm penetration_mm damage flight_s control warhead model icon` |
| `missile` 继承弹种 | 写了 `base` 或 id 为 `core:*`；只允许 `base/name/mass_kg/speed_m_s/cost` |
| `launcher` | 必填 `name model icon mass_kg cost size_m ports style`；`style` 取 `tube/box/rail`；`ports` 1~16 个 `[x,y,z]`；`hosts` 取 `hull/turret` 或省略 |
| `device` | 必填 `name category model size_m mass_kg vehicles`；`vehicles` ⊆ `tank/helicopter` 且非空；`components` ≤12 |
| `component` | `version` 三段版本、`handler` 函数名、`fields` ≤24 个字段定义；`requires` 为权限数组 |
| `service` | `version` 三段版本、`handler` 函数名、`fields` ≤24 个字段定义 |
| `event` | `version` 三段版本、`fields` ≤24 个字段定义；不需要 `handler` |

`missile` 通用范围：`control` ∈ `manual/sight/lock`；`warhead` ∈ `HE/HEAT/TANDEM`；`attack` ∈ `arc/direct`（默认 `direct`）；`flight_s ≤120`；`speed_m_s ≤10000`；`trail ≤3.0`（默认 `1.0`）；`mass_kg ≤100000`；`phase` 整数且 ≤2；`stock_m` 每维 0.001~40；`caliber_mm`、`penetration_mm` ≥0；`damage >0`。

`launcher`：`size_m` 每维 0.001~40；`ports` 每个分量绝对值 ≤20；`phase` 整数 ≤2。

`device`：`size_m` 与 `collision_m` 每维 0.001~40；`center_m` 每维绝对值 ≤20；`power` ∈ `none/engine/electric`（默认 `none`）；`period_s` 0.05~10（默认 0.2）；`key` ≤24 字符且可被 `OS.find_keycode_from_string` 识别；`sound` 扩展名 `ogg/wav/mp3`；`parameters` ≤24 个字段定义，键满足 `^[a-z][a-z0-9_]{0,31}$`。

## 地图 map

完整创建流程、布局示例与排错见[地图与布局](map-authoring.md)。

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
- 地图注册进 `Protocol.MAPS` 与地图选择列表。

完整原版 `core:` id 可在游戏 **MOD 管理器 → 开发者** 面板直接查看。
