# 条目类型与字段速查

对应游戏 `0.80.0` 的 `fields.json`。表中没有列出的字段不允许写入；没有列出的 `type` 不能通过数据包新增。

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

## 关键校验

- `part.size_m` 每维 `>0`；`armor.protection` 每项 `≥0`。
- `composite.layers` 不能为空；每层必须是 `{material: 字符串, thickness_mm: >0}`；缺材料报“缺少材料”。模组复合装甲没有 150 mm 总厚上限；`shell_mm` 只要求 `≥0` 有限数。
- `plate`：`width_m ≤7.1`、`height_m ≤3.9`、`thickness_mm ≤150`；默认宽 1、高 1、厚 30。
- `research`：`name` ≤64 字符；`branch` 取 `Tech.BRANCHES` 中的值（默认 `H`）；`era ≤5`；`requires` 只能引用存在的 `core:` 原版科技 id。
- `aps`：`base`（缺省取自身去 `core:`）必须在 `APS.PARTS` 中；`charges` 必须是整数；`half_angle_deg` 默认 90，`>180` 报错；`charges`、`cooldown_s`、`range_m`、`half_angle_deg` 仅在原型支持时允许写。
- `smoke`：参数必须通过 `Smoke.valid_part`。
- `music.place` 取 `menu` 或 `field`；`voice`、`audio`、`music` 必须有 `sound`，扩展名 `ogg/wav/mp3`。
- `crew_look.binding_version` 只支持 `1` 或 `2`；`crew_head` 必须有 `model`，`role` 取 `Crew.ROLES`；`airframe.section` 必须是 `0~5` 的整数；`rotor.blades` 取 `2~12`，`radius_m ≤20`；`air_engine` 各调校字段必须在 `LIMIT` 范围内。
- `part`、`crew_head`、`livery` 等类型的 `base` 必须是对应类型的 `core:` 原版 id。
- `missile` 分独立弹种和继承弹种：不写 `base` 且 id 不是 `core:*` 为独立弹种，必须满足 API 2 完整契约；写了 `base` 或 id 为 `core:*` 为继承弹种，只允许 `base/name/mass_kg/speed_m_s/cost`。
- API 2 的 `device`、`launcher`、`component`、`service`、`event`、独立 `missile` 只能来自模组自己的命名空间，且声明包必须是 API 2。

## 地图 map

`map` 的 `layout`、`heightfield`、`surface_mask`、`minimap`、`preview` 五项必填；`layout` 必须是 `.json` 并满足：

| 字段 | 规则 |
| --- | --- |
| `size_m` | 地图边长，50~4096 m |
| `relief_m` | 高差，有限数，默认 0 |
| `nodes` | 路网节点 `[[x,z], ...]`，2~4096 个，坐标绝对值 ≤`size_m/2` |
| `roads` | `[[a,b,width], ...]`，≤8192 条；`a`、`b` 为 `nodes` 下标且不相等；`width >0` |
| `spawns` | 恰好 2 个 `[x,z]`，都在地图内且不重合 |
| `objective` | 恰好 3 个数字 `[x,z,radius]`，`radius >0` |
| `buildings` | `[[x,z,w,h,d], ...]`，≤512 个，坐标在地图内，`w/h/d` 为正 |
| `props` | `[[x,z], ...]`，≤512 个，坐标在地图内；需同时配置 `map.model` 才会生成 |

- 除 `roads` 和 `objective` 外，上述坐标的 `[0]`、`[1]` 都必须在 `[-size_m/2, size_m/2]` 内。
- `heightfield` 的红色通道乘以 `relief_m` 得到地形高度；`surface_mask` 用作地形贴图；`model` 可选，提供时用作 `props` 的实例模型。

## 字段类型

`str`：非空字符串；`num`：≥0 有限数；`pos`：>0 有限数；`bool`：布尔；`list`：数组；`map`：对象；`color`：合法 HTML 颜色；`vec`：恰好 3 个数字的数组。

完整原版 `core:` id 可在游戏 **MOD 管理器 → 开发者** 面板直接查看。
