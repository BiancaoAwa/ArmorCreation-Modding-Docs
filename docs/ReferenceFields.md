# 条目类型与字段速查

对应游戏 `0.81.1` 的条目规范。本页把 `fields.json` 允许的字段与类型集中列出：**表中没有列出的字段不允许写入；没有列出的 `type` 不能通过数据包新增。**

## 怎么读这页

- 字段名、类型名与报错文本保留英文原名，便于直接对照游戏与开发者面板。
- 字段后的括号是字段类型，例如 `mass_kg`（pos）表示必须大于 0。
- 先按[系统分类](#all-fields)定位条目用途，再查 [API 分组](#api-groups)确认版本与权限边界，最后核对[实际作用与限制](#usage-scope)。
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

## 按系统分类的全部类型与字段 {: #all-fields }

下表按游戏系统归类，同一系统内的条目放在一起；API 版本与命名空间限制另见下节。

### 装甲与板件

| type | 字段（类型） |
| --- | --- |
| `armor` | `name`(str), `base`(str), `color`(color), `density_kg_m3`(num), `protection`(vec), `durability`(num) |
| `composite` | `name`(str), `shell_mm`(num), `layers`(list) |
| `plate` | `name`(str), `width_m`(pos), `height_m`(pos), `thickness_mm`(pos), `model`(str) |

### 主动防护与烟幕

| type | 字段（类型） |
| --- | --- |
| `aps` | `name`(str), `base`(str), `mass_kg`(pos), `cost`(num), `durability`(pos), `armor_mm`(num), `charges`(pos), `cooldown_s`(pos), `range_m`(pos), `half_angle_deg`(pos) |
| `smoke` | `name`(str), `count`(pos), `pattern`(num), `spacing_m`(pos), `fan_deg`(num), `elevation_deg`(num) |

### 火炮、机枪与弹药

| type | 字段（类型） |
| --- | --- |
| `gun` | `name`(str), `caliber_mm`(pos), `barrel_calibers`(pos) |
| `autocannon` | `name`(str), `caliber_mm`(pos), `barrel_calibers`(pos), `capacity`(pos) |
| `machine_gun` | `name`(str), `base`(str), `caliber_mm`(pos), `length_m`(pos), `mass_kg`(pos), `rate_rpm`(pos), `reload_s`(pos), `spread`(num), `recoil`(num), `heavy`(bool), `model`(str), `scale`(pos), `offset_m`(vec), `color`(color), `sound`(str), `ammo`(str) |
| `ammo` | `name`(str), `speed_m_s`(pos), `penetration_mm`(num) |

### 导弹与发射架

| type | 字段（类型） |
| --- | --- |
| `missile` | `name`(str), `base`(str), `mass_kg`(pos), `speed_m_s`(pos), `cost`(num), `stock_m`(vec), `caliber_mm`(pos), `penetration_mm`(num), `damage`(pos), `flight_s`(pos), `control`(str), `warhead`(str), `attack`(str), `model`(str), `flight_model`(str), `icon`(str), `sound`(str), `motor_sound`(str), `trail`(num), `interface`(str), `allow`(list), `deny`(list), `phase`(num) |
| `launcher` | `name`(str), `model`(str), `icon`(str), `size_m`(vec), `mass_kg`(pos), `cost`(num), `ports`(list), `style`(str), `interface`(str), `allow`(list), `deny`(list), `remote`(bool), `phase`(num), `hosts`(list) |

### 车体结构、行走与动力

| type | 字段（类型） |
| --- | --- |
| `hull` / `turret` | `name`(str), `length_m`(pos), `width_m`(pos), `height_m`(pos) |
| `part` | `name`(str), `base`(str), `mass_kg`(pos), `model`(str), `size_m`(vec) |
| `engine` | `name`(str), `base`(str), `power_kw`(pos), `mass_kg`(pos) |
| `suspension` | `name`(str), `base`(str), `spring`(num), `damping`(num), `travel_m`(pos), `mass_kg`(pos) |

### 航空器结构与动力

| type | 字段（类型） |
| --- | --- |
| `airframe` | `name`(str), `section`(num), `length_m`(pos), `width_m`(pos), `height_m`(pos) |
| `wing` | `name`(str), `span_m`(pos), `root_chord_m`(pos), `tip_chord_m`(pos), `sweep_deg`(num) |
| `rotor` | `name`(str), `blades`(num), `radius_m`(pos), `root_chord_m`(pos), `tip_chord_m`(pos) |
| `air_engine` | `name`(str), `tune`(pos), `diameter`(pos), `length`(pos), `air`(pos), `pipe`(pos), `radiator`(pos) |

### 生涯、科技与经济

| type | 字段（类型） |
| --- | --- |
| `research` | `name`(str), `branch`(str), `era`(num), `lane`(num), `points`(num), `funds`(num), `requires`(list), `description`(str) |
| `economy` | `name`(str), `cash_factor`(num), `research_factor`(num), `order_factor`(num), `enabled`(bool) |

### 乘员与外观

| type | 字段（类型） |
| --- | --- |
| `crew_look` | `binding_version`(num), `name`(str), `model`(str), `avatar`(str), `portrait`(str) |
| `crew_head` | `name`(str), `role`(str), `model`(str), `replace_headgear`(bool) |
| `livery` | `name`(str), `base`(str), `texture`(str) |

### 视觉、音频与本地化

| type | 字段（类型） |
| --- | --- |
| `voice` | `name`(str), `sound`(str), `event`(str) |
| `audio` | `name`(str), `sound`(str) |
| `music` | `name`(str), `place`(str), `sound`(str) |
| `theme` | `name`(str), `accent`(color) |

### 地图与场景

| type | 字段（类型） |
| --- | --- |
| `map` | `name`(str), `layout`(str), `heightfield`(str), `surface_mask`(str), `minimap`(str), `preview`(str), `model`(str) |

### API 2 设备与脚本

| type | 字段（类型） |
| --- | --- |
| `device` | `name`(str), `category`(str), `translations`(map), `model`(str), `icon`(str), `sound`(str), `size_m`(vec), `mass_kg`(pos), `center_m`(vec), `collision_m`(vec), `durability`(pos), `vehicles`(list), `mounts`(list), `parameters`(map), `components`(list), `key`(str), `power`(str), `power_spec`(map), `period_s`(pos), `enabled`(bool), `action`(str) |
| `component` | `version`(str), `fields`(map), `handler`(str), `requires`(list) |
| `service` | `version`(str), `fields`(map), `handler`(str) |
| `event` | `version`(str), `fields`(map) |

### 官方基础库模板

| type | 字段（类型） |
| --- | --- |
| `template` | `name`(str), `bones`(list), `offset_m`(vec), `color`(color), `metallic`(num), `base`(str)（仅官方库） |

## 按 API 分组 {: #api-groups }

| 范围 | 类型 |
| --- | --- |
| 通用数据条目 | `armor`、`composite`、`machine_gun`、`ammo`、`research`、`economy`、`engine`、`suspension`、`part`、`aps`、`smoke`、`gun`、`autocannon`、`plate`、`hull`、`turret`、`airframe`、`wing`、`rotor`、`air_engine`、`map`、`crew_look`、`crew_head`、`voice`、`audio`、`music`、`theme`、`livery` |
| API 1 受限类型 | `missile` 只能写 `name`、`mass_kg`、`speed_m_s`、`cost`、`base` |
| API 2 专属/扩展 | 独立 `missile`、`launcher`、`device`、`component`、`service`、`event`；仅 API 2 可声明完整 `missile` 契约 |
| 仅官方库 | `template` |

API 1 的 `missile` 写其余字段一律报“需要 API 2”；API 2 的 `device`、`launcher`、`component`、`service`、`event`、独立 `missile` 只能来自模组自己的命名空间。

## 按系统的实际作用与限制 {: #usage-scope }

下表按 `0.81.1` 的实际用途与限制归类。能写进文件不等于一定会写入全局注册表或实际生效。

| 系统 | 类型/字段 | 实际作用与边界 |
| --- | --- | --- |
| 装甲与板件 | `armor`、`composite`、`plate` | `armor` 写入护甲材料表；`composite` 作为车间方案受层数、单层厚度与 150 mm 总厚上限约束；`plate` 作为编辑器 `MOD` 预设写入当前设计，并受 7.1 / 3.9 / 150 上限约束 |
| 主动防护与烟幕 | `aps`、`smoke` | `aps` 以原版 APS 原型扩充并受原型能力限制；`smoke` 是编辑器发烟器预设，缺省值取自原版发烟器默认配置 |
| 火炮、机枪与弹药 | `gun`、`autocannon`、`machine_gun`、`ammo` | `gun`、`autocannon` 在编辑器显示为 `MOD` 预设按钮；`machine_gun` 写入机枪数据并可通过 `ammo` 绑定机枪弹种；`ammo` 只用于 `machine_gun.ammo`，不能给坦克炮、榴弹炮、机炮或导弹新增弹种 |
| 导弹与发射架 | `missile`、`launcher` | API 1 的 `missile` 只写 `name`、`mass_kg`、`speed_m_s`、`cost`、`base`；完整弹种参数、模型、制导与战斗部需要 API 2；`launcher` 与独立 `missile` 仅 API 2 可用 |
| 车体结构、行走与动力 | `hull`、`turret`、`part`、`engine`、`suspension` | `hull`、`turret`、`part` 在编辑器显示为 `MOD` 预设，不是全局注册表或原生总成；`engine`、`suspension` 只扩展现代表；`part.model` 会通过格式与资源校验，但 `0.81.1` 运行时不用于替换外观模型，实际模型取 `base` 对应原版件，无有效 `base` 时用 `crate` |
| 航空器结构与动力 | `airframe`、`wing`、`rotor`、`air_engine` | 全部是编辑器 `MOD` 预设，点击后把字段写进当前设计或当前部件；不是全局注册表，也不等同于兵工厂产品或原生总成 |
| 生涯、科技与经济 | `research`、`economy` | `research` 只新增科技组节点，无关联可研发型号，也不为其他模组条目提供研发前置；`economy` 为全局结算倍率，`cash_factor`/`research_factor` 只作用于 `Growth.amount`，`order_factor` 作用于订单/采购合同的客户支付金额；作用与边界见[生涯、科技树与经济](CareerResearchEconomy.md) |
| 乘员与外观 | `crew_look`、`crew_head`、`livery` | 由乘员外观与涂装系统读取；`crew_look.binding_version` 取 `1` 时使用官方一代骨架骨名集合，取 `2` 时使用新版骨架；`crew_head`、`livery` 依赖对应原版 `core:` 条目 |
| 视觉、音频与本地化 | `theme`、`audio`、`music`、`voice` | 由对应系统与 LOCAL 内容读取；`music.place` 取 `menu` 或 `field`；`voice` 的 `event` 可选，缺省 `battle_ready` |
| 地图与场景 | `map` | 写入地图目录并读取布局、地形与资源；`layout`、`heightfield`、`surface_mask`、`minimap`、`preview` 五项必填 |
| API 2 设备与脚本 | `device`、`component`、`service`、`event`、`device.power_spec` | 只能来自模组自己的命名空间；`device.power_spec` 仅 `power:"electric"` 的坦克设备可写，声明该设备接入车载直流电网时的待机/工作/峰值功率、优先级、启动门槛、电压与活动度来源，详见[电力、蓄电池与辅助动力](ElectricalPowerSystem.md#mod-power-spec) |
| 官方基础库模板 | `template` | 只能由 `official.base_lib` 写入；第三方包声明依赖后可引用，不能新增或改写 |
| 旧版兼容 | 不属于模组 `type` | 旧蓝图发动机、旧版基础/四挡传动、旧式变速箱、旧版散热器、旧版自动装弹机、旧版分层装甲、旧版固定顶盖观察塔等已弃用，弃用时间与 `0.81.1` 兼容方式见各主题页与[兼容性与版本边界](Compatibility.md) |

## 通用规则

- 条目结构：`type`、`id` 必填，`op` 默认 `add`，`data` 按 `op` 提供，`template` 可选。
- `id` 必须匹配 `^[a-z0-9_.]+:[A-Za-z0-9_.-]+$`；`add` 的冒号前必须是本包 `id`。
- `base`：必须是 `core:` 下已存在的原版 id（独立 `missile` 除外）；`base` 不能指向模组条目。
- 资源字段：包内相对路径且文件存在；扩展名必须小写，图片 `png/jpg/webp`、模型 `glb/gltf`、声音 `ogg/wav/mp3`、`layout` 为 `.json`。
- `data` 顶层字段值可写 `{"setting": "配置键"}`；非 LOCAL 类型不能引用 `sync: false` 的配置。
- `template` 只引用 `official.base_lib` 的官方模板；需要在 `dependencies` 中声明 `official.base_lib`。
- 具体类型的必填项、范围与枚举以[内容条目](Content.md)和各专题页为准；清单字段（`incompatible`、`load_before`、`load_after` 等）见[mod.json 清单](Manifest.md)。

## 关键校验

### 校验：装甲与板件

- `armor`：`protection` 每项 ≥0；`density_kg_m3`、`durability` 为有限非负数；`base` 必须是原版护甲 id。
- `composite`：`layers` 不能为空；每层必须是 `{material: 字符串, thickness_mm: >0}`；`material` 必须写 `core:` 原版材料或完整模组材料 id，无前缀核心 id 会报“缺少材料”；`shell_mm` 只要求 ≥0 有限数。内容加载校验较宽松，但作为车间可用方案必须满足：层数 `1~12`、每层 `≥2 mm`、`shell_mm` 为 `0` 或 `2~32 mm`、总厚 `2×shell_mm + Σ层厚 ≤150 mm`、方案名不超过 48 字符；`shell_mm` 是两侧各一层同厚轧制钢的单片厚度，计入总厚、质量与防护。
- `plate`：`width_m ≤7.1`、`height_m ≤3.9`、`thickness_mm ≤150`；默认宽 1、高 1、厚 30；超出报“装甲板超出车间尺寸”。

### 校验：主动防护与烟幕

- `aps`：`base`（缺省取自身去 `core:`）必须是原版 APS 原型 id；`charges` 必须是整数；`half_angle_deg` 默认 90，`>180` 报错；`charges`、`cooldown_s`、`range_m`、`half_angle_deg` 仅在原型支持时允许写。
- `smoke`：`count` 1~16、`pattern` 0~5、`spacing_m` 0.13~0.48、`fan_deg` 0~120、`elevation_deg` -15~75、`name` ≤18 字符；缺省值取自原版发烟器默认配置。

### 校验：火炮、机枪与弹药

- `ammo`：只为 `machine_gun.ammo` 提供 `speed_m_s`/`penetration_mm`，不会影响坦克炮、导弹或已有核心弹药表；`machine_gun.ammo` 必须指向已加载的 `ammo` 完整 id。
- 炮族、装填、弹药缩放与火控判定见[武器、装填与火控逻辑](WeaponFireControl.md)。

### 校验：车体结构、行走与动力

- `part`：`size_m` 每维必须 `>0`；`base` 必须是对应类型的 `core:` 原版 id。省略 `base` 时数据回退 `crate`；`model` 字段在 `0.81.1` 只做格式与资源校验，运行时不用于替换装饰件模型。
- 缺省回退：省略 `base` 的 `armor`、`engine`、`suspension`、`machine_gun` 分别沿用 `rolled`、`v_gas`、`S06`、`mg_0` 的数据；如果本意是新建独立参数，建议显式写 `base`，避免静默继承。

### 校验：生涯、科技与经济

- `research`：`name` ≤64 字符；`branch` 取原版科技分支代码（默认 `H`）；`era ≤5`（建议写 `0~5` 整数）；`requires` 只能引用存在的 `core:` 原版科技 id。模组 `research` 只新增一个科技组节点，不会生成可研发型号，也不会为其他模组条目提供研发前置。
- `economy`：`cash_factor`、`research_factor`、`order_factor` 是非负结算倍率；`enabled: false` 时不生效。`order_factor` 作用于订单/采购合同的客户支付金额，不是采购支出；`cash_factor`/`research_factor` 只作用于 `Growth.amount` 结算项。详见[生涯、科技树与经济](CareerResearchEconomy.md)。

### 校验：乘员、视听与本地内容

- `crew_look.binding_version` 取 `1` 时使用官方一代骨架骨名集合，取 `2` 时使用新版骨架；`crew_head` 必须有 `model`，`role` 取原版乘员岗位列表。
- `music.place` 取 `menu` 或 `field`；`voice`、`audio`、`music` 必须有 `sound`，扩展名 `ogg/wav/mp3`。`voice` 的 `event` 可选，缺省 `battle_ready`，一个条目只替换一个语音事件；可用事件见[视觉、音频与本地内容](VisualsAudioLocale.md#voice)。
- `crew_head`、`livery` 等类型的 `base` 必须是对应类型的 `core:` 原版 id。

### 校验：航空器与地图

- `airframe.section` 必须是 `0~5` 的整数；`rotor.blades` 取 `2~12`，`radius_m ≤20`；`air_engine` 各调校字段必须在原版允许范围内。
- `map`：`layout`、`heightfield`、`surface_mask`、`minimap`、`preview` 五项必填；`layout` 必须是 `.json` 且满足下方地图规则；`model` 可选，提供时用作 `props` 的实例模型。

## API 2 条目要点

| type | 要点 |
| --- | --- |
| `missile` 独立弹种 | 不写 `base` 且 id 不是 `core:*`；必填 `name`、`mass_kg`、`speed_m_s`、`cost`、`stock_m`、`caliber_mm`、`penetration_mm`、`damage`、`flight_s`、`control`、`warhead`、`model`、`icon` |
| `missile` 继承弹种 | 写了 `base` 或 id 为 `core:*`；只允许 `base`、`name`、`mass_kg`、`speed_m_s`、`cost` |
| `launcher` | 必填 `name`、`model`、`icon`、`mass_kg`、`cost`、`size_m`、`ports`、`style`；`style` 取 `tube/box/rail`；`ports` 为 1~16 个 `[x,y,z]`；`hosts` 取 `hull/turret` 或省略 |
| `device` | 必填 `name`、`category`、`model`、`size_m`、`mass_kg`、`vehicles`；`vehicles` ⊆ `tank/helicopter` 且非空；`components` ≤12；电气设备可选 `power_spec`（仅 `power:"electric"`） |
| `component` | `version` 三段版本、`handler` 函数名、`fields` ≤24 个字段定义；`requires` 为权限数组 |
| `service` | `version` 三段版本、`handler` 函数名、`fields` ≤24 个字段定义 |
| `event` | `version` 三段版本、`fields` ≤24 个字段定义；不需要 `handler` |

`missile` 通用范围：`control` ∈ `manual/sight/lock`；`warhead` ∈ `HE/HEAT/TANDEM`；`attack` ∈ `arc/direct`（默认 `direct`）；`flight_s ≤120`；`speed_m_s ≤10000`；`trail ≤3.0`（默认 `1.0`）；`mass_kg ≤100000`；`phase` 整数且 ≤2；`stock_m` 每维 0.001~40；`caliber_mm`、`penetration_mm` ≥0；`damage >0`。同一 API 2 模组里，`missile` 与 `launcher` 不能共用同一个 id。

`launcher`：`size_m` 每维 0.001~40；`ports` 每个分量绝对值 ≤20；`phase` 整数 ≤2；`hosts` 显式填写时必须非空；发射架与弹种双方 `deny` 任一命中即拒绝，否则任一方 `allow` 命中或 `interface` 相同即接受。

`device`：`size_m` 与 `collision_m` 每维 0.001~40；`center_m` 每维绝对值 ≤20；`mounts` 省略时允许 `hull`、`turret`、`airframe`；`power` ∈ `none/engine/electric`（默认 `none`），含 `helicopter` 时不能为 `electric`；`engine` 要求引擎运转，`electric` 在 `0.81.1` 按该设备在车载电网中实际分到的供电比例 `ratio>0` 判在线（不是只看全车有电）；`power_spec` 只能配合 `power:"electric"` 使用，须为对象，可写 `standby_w`、`work_w`、`peak_w`、`peak_s`、`minimum`、`priority`、`volts`、`activity`：数值字段有限且 0~1,000,000，`peak_s ≤60`，`priority 0~4`，`minimum ≤1`（运行时夹到 0.01~1.0），`volts` 取 0/12/24/48，`activity` 为字符串（`engine/motion/lights` 或其它常开值）；不写时模组设备默认待机 8 W、工作 60 W、峰值 60 W、优先级 3、启动门槛 1.0、常开、电压不挑；非法时报“data.power_spec 需要电气设备和有限非负参数”；详见[电力、蓄电池与辅助动力](ElectricalPowerSystem.md#mod-power-spec)。`period_s` 0.05~10（默认 0.2）；`key` ≤24 字符且是游戏可识别的按键名，写 `key` 必须同时声明 `input` 权限；`sound` 扩展名 `ogg/wav/mp3`；`parameters` ≤24 个字段定义，键满足 `^[a-z][a-z0-9_]{0,31}$`。直升机设备随设计存入 `mod_devices`：最多 32 个，坐标 `x/y/z` 绝对值 ≤20 m、旋转 `rx/ry/rz` 绝对值 ≤180°，`decor_id` 为 1~99999999 的唯一整数。

`component`/`service`：`handler` 满足 `^[A-Za-z_][A-Za-z0-9_]{0,48}$`；`fields` 键规则同 `parameters`，字段定义采用 `settings` 同款结构且 `default` 必须通过校验；声明 `component`/`service` 的包必须有 `script`，`requires` 权限必须在 `capabilities` 中。

## 地图 map

完整字段规则、布局示例、自检脚本与排错见[地图与布局](MapAuthoring.md)。

`map` 的 `layout`、`heightfield`、`surface_mask`、`minimap`、`preview` 五项必填；`layout` 必须是 `.json`。`layout` 顶层包含 `size_m`（50~4096 m）、`relief_m`、`nodes`、`roads`、`spawns`、`objective`、`buildings`、`props`，各字段数量与坐标范围以地图页为准；`heightfield` 的红色通道乘以 `relief_m` 得到地形高度，`surface_mask` 用作地形贴图，`model` 可选且提供时用作 `props` 的实例模型。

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
| `缺少材料` | `composite.layers[].material` 是否拼错、未写 `core:` 或写成了无前缀核心 id，或目标材料未加载/被移除 |
| `data.power_spec 需要电气设备和有限非负参数` | 设备 `power` 是否为 `electric`，`power_spec` 是否为对象，字段是否为有限非负数且不超过 0~1,000,000，`volts`/`priority`/`minimum`/`peak_s`/`activity` 是否符合枚举和上限 |
| `条目格式错误` | JSON 是否可解析、是否 UTF-8 无 BOM、顶层是否为对象或数组、是否缺 `type`/`id` |
| `坐标不在地图内 xxx` / `地图边长范围 50–4096 m` | `map.layout` 坐标或 `size_m` 是否越界 |

完整原版 `core:` id 可在游戏 **MOD 管理器 → 开发者** 面板直接查看。
