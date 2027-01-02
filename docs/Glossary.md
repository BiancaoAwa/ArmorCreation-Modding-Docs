# 术语表

本页按主题解释文档中反复出现的术语。字段名、类型名与报错文本保留英文原名，便于直接对照游戏。

## 基础概念

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| AC | ArmorCreation | 《装甲工程师》游戏 |
| 模组包 | mod package | 一个 `id` 对应的完整模组，目录名等于该 `id` |
| 包标识 | id | `作者.包名` 形式的小写标识，如 `example.pack`、`other.armor` |
| 清单 | manifest | 模组根目录的 `mod.json` |
| 版本 | version | 模组的 `x.y.z` 三段版本号，各包独立维护 |
| 游戏版本约束 | game_version | semver 规则字符串，建议写最低兼容下界，如 `>=0.71.0` |
| API 1 | API 1 data pack | 只能改数据条目的模组接口，`api_version=1`、`schema_version=1` |
| API 2 | API 2 data / Lua pack | 支持设备、发射架、独立弹种、组件、服务、事件和 Lua 的接口，`api_version=2`、`schema_version=2` |
| schema | schema version | 数据结构版本；必须与 `api_version` 相同 |
| 命名空间 | namespace | 条目 `id` 冒号前的部分，例如 `example.pack:duplex_steel` 中的 `example.pack` |
| 官方包 | official package | `official.base_lib`、`official.config_ui`、`official.compat_pack` 三个内置包，不占 `installed` |
| 统一气候 | unified climate | `0.84.0` 起同步驱动光影、天空、雾、降水、地表湿度、抓地力、能见度与环境温度的气候状态；旧 6 天气/4 时段仅作兼容映射 |
| 战术点图 | tactical node map | `0.84.0` 起由地图战术节点与地表采样生成占领掩体、侧翼路线、狙击观察、安全退路、车体隐蔽与转角探头 6 类 AI 点位；格距按地图对角线/32 自适应在 10~32 m，并按 7 m 半径预约互斥 |
| 车辆模拟分级 | simulation tier | `0.84.0` 起按焦点、瞄准镜、制导锁定、视距与视锥把车辆分为 0/1/2 三级，逐级降低履带、乘员、火控、热与物理更新频率；最低级跳过远程引擎音与部分碰撞检查 |

## 清单与配置

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 依赖 | dependencies | 必须安装并满足版本的依赖，同时授予跨包修改权限 |
| 可选依赖 | optional_dependencies | 未启用/未安装不报错；与组合同时启用时检查版本并参与加载顺序，不授予修改权限 |
| 互斥 | incompatible | 同时启用会报冲突的模组 id 列表 |
| 加载顺序约束 | load_before / load_after | 指定本包应排在哪些包之前或之后 |
| 资源重定向 | assets_redirects | `mod.json` 中把原版 `res://assets/...` 资源替换为包内文件 |
| 配置项 | settings | `mod.json` 中声明的可调配置，支持 `bool`、`text`、`choice`、`number` |
| 配置分组 | group / label | 配置项在界面中的分组与显示名 |
| 同步配置 | sync | `settings[].sync` 为 `true` 时参与联机同步与内容哈希 |
| 本地配置 | sync: false | 不参与联机同步的配置；只有 LOCAL 类内容可以引用 |
| 配置值文件 | configs/<id>.json | 存放配置项当前值的文件，修改后需重启 |
| 配置界面 | official.config_ui | 官方内置配置界面包；使用 `settings` 前需要启用 |
| 资源打包标记 | redistribute | 为 `true` 时导出整合包才会把本包打进子包 |

## 条目与字段

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 条目 | entry | `content/` 或 `patches/` 中带 `type`、`id`、`op`、`data` 的对象 |
| 条目类别 | type | 条目所属的数据类型，如 `armor`、`composite`、`plate`、`device` |
| 条目标识 | id | `命名空间:条目名`；`core:` 是原版条目 |
| 原版条目 | core entry | `id` 以 `core:` 开头的游戏内置条目 |
| 操作 | op | 对条目的操作：`add`、`patch`、`replace`、`remove` |
| 命名空间越权 | namespace violation | `add` 写到了 `core:` 或其他模组的命名空间，报“重复或越权新增” |
| 字段对象 | data | 条目的主体字段对象；`remove` 时可省略 |
| 继承模板 | base | 新条目继承的原版 `core:` 条目，用于补齐未写字段 |
| 官方模板 | template | 官方库 `official.base_lib` 提供的可复用模板，通过条目 `template` 字段引用 |
| 补丁 | patch | 在原对象上合并字段的 `op`，不丢弃未写字段 |
| 替换 | replace | 丢弃原对象并用 `data` 全新对象替代的 `op` |
| 移除 | remove | 把条目标记为 `removed` 的 `op`，之后引用它的条目会报缺件 |
| 字段类型 | field type | `str`、`num`、`pos`、`bool`、`list`、`map`、`color`、`vec` 八种 |

## 护甲与物理

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 护甲材料 | armor | 单种装甲材料条目，字段含 `base`、`density_kg_m3`、`protection`、`durability` |
| 防护向量 | protection | `[动能, 破甲, 高爆]` 三轴防护系数；原版轧制钢为 `1.00/1.00/1.00` |
| 材料密度 | density_kg_m3 | 单位为 kg/m³；只影响装甲质量，不参与防护系数计算 |
| 结构耐久 | durability | 复合装甲/模块化内层受击后结构血量损失公式的系数；越高掉血越慢，不是穿透系数 |
| 复合装甲 | composite | 多层结构条目，由 `shell_mm` 与 `layers[].material` / `thickness_mm` 组成 |
| 外壳厚度 | shell_mm | 复合装甲两侧各一层同厚轧制钢外壳的单片厚度；总厚 = `2×shell_mm + Σ层厚` |
| 复合层 | layer | `composite.layers` 中的一层，含 `material` 与 `thickness_mm` |
| 附加板 | plate | 车间披挂板件条目，宽 ≤7.1 m、高 ≤3.9 m、厚 ≤150 mm |
| RHA | Rolled Homogeneous Armor | 均质轧制装甲钢，原版 `core:rolled`，防护基准 1.00/1.00/1.00 |
| HHA | High Hardness Armor | 高硬度装甲钢，原版 `core:hard` |
| KE | Kinetic Energy | 动能弹；`protection` 第一轴 |
| HEAT | High-Explosive Anti-Tank | 破甲弹；`protection` 第二轴 |
| HE / HESH | High-Explosive / HESH | 高爆/碎甲弹；`protection` 第三轴 |
| 等效厚度 | effective thickness | 命中时用于和剩余穿深比较的装甲厚度，包含倾角、转正、接缝、过匹配、复合层路径等修正 |
| 跳弹窗口 | bounce window | 判定跳弹或 HEAT 高倾角失效的倾角阈值，作用在 `1−cosθ` 上而不是角度上 |
| 转正 | normalization | 弹种对倾角的修正系数；正数减轻斜置等效厚度，负数加重 |
| 过匹配 | overmatch / thin cover | 大口径弹打薄板时降低跳弹概率并减轻角度惩罚的修正，按口径/厚度比 `1.5~4.3` 过渡 |
| NERA | Non-Explosive Reactive Armor | 非爆炸反应装甲；AC 中用 `composite` 多层结构表达，没有独立类型 |
| ERA | Explosive Reactive Armor | 爆炸反应装甲；游戏内置 7 种原版模块（Kontakt-1/5、Relikt、ARAT I/II、Nozh、FY-5），模组没有独立 ERA 内容类型 |
| APS | Active Protection System | 主动防御系统，对应 `aps` 条目 |

## 武器与火控

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 炮族 | cannon family | 线膛炮 `rifled`、滑膛炮 `smoothbore`、榴弹炮 `howitzer` 三类，决定可用弹种、母胚与口径上限 |
| 倍径 | calibers | 炮管长度与口径的比值；蓝图字段 `calibers`，与口径共同决定穿深、初速、质量、后坐与装填 |
| 母胚 | gun pattern | 火炮的预设基准，含管壁阶梯、默认炮闩/后坐机与质量、速度、装填等倍率 |
| 炮闩 | breech | 开闩与闭锁机构；横向/垂直/旋转三种样式影响装填基准，状态低于 0.44 时可能卡滞 |
| 后坐机 | recoil unit / recuperator | 单筒、双筒或紧凑摇架；影响后坐行程、传递系数、回位时间与默认选型 |
| 制退器 | muzzle brake | 炮口装置，按样式把后坐冲量乘以 `0.68–1.0`；损坏时视为无制退器 |
| 分装弹 | split load | `split_load` 开关；手动装填多加固定操作时间，但可让线膛炮在较短身管下获得 APFSDS |
| 自动装填机 | autoloader | 转盘、尾舱、单/双鼓、链式、机械臂等模块；受弹位、供弹几何、供电与部件状态影响 |
| 测距仪 | rangefinder | 光学（480 m / 10 m / 0.95 s）或激光（850 m / 1 m / 0.3 s）设备，读数按有效精度取整 |
| 稳定器 | stabilizer | 方位/俯仰两轴独立模块，按车体角速度补偿瞄准误差；需要供电且非刚性炮架 |
| 散布 | dispersion | 出膛方向在准直方向周围按圆盘均匀采样；受基础散布、炮管状态与炮手效率影响 |
| 后坐冲量 | recoil impulse | 由弹种冲量、后坐机传递、后坐行程受限与制退器系数共同决定，影响车体/炮塔后坐 |

## 动力与机动

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 发动机族 | engine family | `v_gas`、`v_diesel`、`radial_gas`、`inline`、`turbine_compact`、`turbine_heavy` 六类；数据包 `engine` 条目映射功率与质量 |
| 多机权重 | engine bank share | 多台发动机按额定功率排序，权重依次 `1.0 / 0.56 / 0.56² …`，决定功率、扭矩与油耗/发热分配 |
| 备用发动机 | reserve engine | `engine_reserve` 标记的发动机，仅在常规发动机全部失效时接管 |
| 热输出衰减 | thermal output | 温度超过 102 °C 后从 1.0 线性降到 134 °C 时的 0.15，并叠加在发动机功率上 |
| 主减速比 | final ratio | 变速箱输出到主动轮的减速比；自动匹配会按吨功率、齿轮、半径与阻力估算，或由 `final_ratio_override` 指定 |
| 起步牵引比 | launch traction ratio | 1 挡最大轮缘牵引力除以车重；诊断阈值低于 0.48 提示主减速比偏小 |
| 转向机构 | steering type | 单侧制动（0）、双侧差速（1）、双侧静液双流（2）；后两者带额外质量 |
| 静沉比 | sag ratio | 静载下悬挂压缩量除以平均行程；超过 0.72 或剩余行程不足 3.5 cm 时有过底风险 |
| 接地压力 | ground pressure | 总重除以履带接地区面积得到的 kPa，会修正滚动阻力并进入地形牵引计算 |
| 液力变矩器 | torque converter | `clutch_type = 1`；起步倍率 1.42、换挡动力保持 0.78，高于机械离合器 |
| 燃气轮机 | gas turbine | 无气缸的发动机，靠 `spool` 起转；起步倍率 1.48、响应较慢且怠速油耗高 |

## 散热与热管理

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 冷却方式 | `cooling_mode` | 发动机散热路径：`0` 液冷、`1` 自然风冷、`2` 强制风冷、`3` 燃机进排/强制（燃气轮机固定） |
| 热管理网络 | thermal network | `0.84.0` 由芯体、风扇、水泵、管路、车体风口组成的实时散热求解网络；无组件时发动机可回退简化模型 |
| 换热芯体 | `heat_core` | 冷却液/机油/增压进气换热器，参数含尺寸、翅片、层/排、储液量、材质、端口、用途、备用 |
| 集成风扇总成 | `heat_fan`（integrated） | 带内置换热芯的风扇总成（预设 CM-200/CM-310/TG-180 等），提供风量与风阻 |
| 循环泵 | `heat_pump` | 液冷回路动力，按 `loop`、管径、驱动方式与健康度限制流量 |
| 冷却管路 | `heat_pipe` | 热侧 `role=0` 与冷侧 `role=1` 管路，决定回路长度、流阻与漏液 |
| 回路编号 | `loop` | 芯体/泵/管路共用的 1~32 编号；必须同号形成完整循环 |
| 百叶/散热盖板 | louver / vent cover | 车体开口的风门样式与开度，决定净通风面积、防护与热信号 |
| 过芯风量 | vent / `q_air` | 芯体或发动机实际获得的气流；受车速、风扇增益、风口开度与污染/积水影响 |
| 液量 | `fluid[loop]` | 回路冷却液充盈比例，由芯体储液量初始化，战损渗漏降低、修理后恢复 |
| 有效散热不足 | cooling warning | 配车诊断估算 `effective+0.05 < 所需散热` 时给出的过热风险提示 |
| 热信号 | thermal signal | 发动机表面温度/火焰/残骸余热形成的红外信号，影响热成像与制导锁定 |

## 车载电力

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 车载直流电网 | DC power grid | `0.84.0` 的发电/蓄电池/转换器/负载统一功率预算系统；按负载优先级与启动门槛分配，设备按实际分配比例 `ratio` 运行 |
| 基础发电 | engine generator | 每台发动机自带的电源；额定功率按排量、气缸数与机型系数计算，怠速约 39%，与附属发电机共享该发动机 25% 机械功率上限 |
| 附属发电机 | alternator | 吸附安装在车体发动机旁的 `alternator_*` 模块，提供 3/8/18 kW 发电，需绑定可用发动机 |
| 辅助动力单元 | APU / auxiliary power unit | `service_apu` 模块，独立 6 kW 发电，依靠燃油独立运行，不占发动机轴功率；支持 20%/80% 自动启停策略 |
| 牵引降压电源 | traction DC supply | `traction_dc` 模块，仅在存在可用电传动路径时从牵引发电机取电，额定 12.5 kW |
| 低压隔离转换器 | low-voltage isolation converter | `bus_dc` 模块，用于跨 12/24/48 V 适配并让电池串自动适配母线电压；自身也是优先级 0 的转换器负载 |
| 历史供电模块 | legacy power module (`power_module`) | `0.81.0` 及更早的“备用供电”产物；0.81.1 起仅旧设计兼容保留，不能新增/复制/研发，升级并正式保存读回后永久退役 |

## 经典款与旧版术语

| 术语 | 英文/缩写 | 时间与 0.84.0 状态 | 含义 |
| --- | --- | --- | --- |
| 经典款 | classic catalog | 正常可用；模组不能新增 | 悬挂目录中保留的经典履带 T0~T2、轮式 R0~R2，以及可选的经典轮型 |
| 旧蓝图兼容配置 | legacy blueprint engine | 不晚于 0.76.2 弃用；0.84.0 兼容保留，仅旧载具 | 没有现代 `engine_family` 的旧发动机，按旧型号 0/1/2 沿用原功率/重量/安装空间；可继续用，不能新建 |
| 旧版基础传动 / 旧式变速箱 | legacy basic transmission | 0.81.0 起弃用；0.84.0 兼容保留，仅旧载具 | 旧传动/变速箱可继续试车、参战和另存，不能复制或新增，拆除保存后永久退役 |
| 旧版散热器 | legacy radiator | 不晚于 0.76.2 弃用；0.84.0 兼容保留，仅旧载具 | 旧载具保留的散热器，可继续用，不能新增，拆除并保存后无法重装 |
| 旧版自动装弹机 | legacy autoloader | 0.80.0 起弃用；0.84.0 兼容保留，仅旧载具 | 保留原性能，不能新增或复制，拆除并保存后永久退役 |
| 旧版分层装甲 | legacy spaced armor | 不晚于 0.76.2 弃用；0.84.0 仅旧载具兼容保留 | 传统装甲板的旧“间隙装甲”预设，不能新建；新建间隙装甲用新版「间隙装甲」 |
| 旧版固定顶盖观察塔 | legacy fixed cupola | 不晚于 0.76.2 弃用；0.84.0 仅旧存档兼容保留 | 旧版观察塔（多观察缝/环形棱镜），固定封顶不能开舱探身，可升级为模块化指挥塔 |
| 旧版弹药兼容模式 | legacy ammo compatibility | 不晚于 0.76.2 弃用；0.84.0 兼容保留 | 兵工厂旧产品的“全部候选兼容”；现有产品保留使用，重新定型前须迁移为固定 4 名额清单 |
| 旧版早期测试舰船档案 | legacy naval archive | 0.72.7 起弃用；0.84.0 不再支持加载 | `0.72.6` 及更早的旧舰船/旧蓝图记录；档案库可识别并标记，但只能保留或清理，不能加载进造船厂 |
| 历史供电模块 | legacy power module | 0.81.1 起弃用与改标；0.84.0 仅旧设计兼容保留 | `power_module` 只维持旧设计原有发电/用电关系与每件 30 秒存量缓冲；不能新增、复制或研发，新增设备按新电网预算；一键升级并正式保存读回后永久退役 |

## API 2、Lua 与设备

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 能力 | capability | API 2 在 `capabilities` 中声明的权限，例如 `lua`、`hud`、`observe` |
| 脚本 | script | `scripts/*.lua` 文件；声明 `lua` 时必须提供且只能有这一份，不超过 64 KiB |
| 处理器 | handler | 条目声明的 Lua 函数名；设备固定为 `device`，脚本入口为 `register` |
| 上下文 | ctx | Lua 函数收到的环境表，包含事件、设备状态、参数与权限附带字段 |
| 状态表 | state | 脚本返回的 `state`，下次调用从 `ctx.state` 读取，用于会话内保存 |
| 标量表 | scalar table | 只含有限数、布尔、短字符串的扁平表；用于 `state`、`save`、`output`、`ctx.saved` |
| 持久化 | persist | 脚本通过 `save`/`saved` 跨会话保存的数据 |
| 持久化文件 | storage/<owner>/<hash>.json | 脚本持久化数据写入的路径，需要 `persist` 权限与玩家操控过设备 |
| 服务结果 | reply | 上一次 `service` 调用的结果，下次调用可从 `ctx.reply` 读取 |
| 服务 | service | 可由其他脚本或条目调用的 API 2 条目，需要 `handler` |
| 组件 | component | 可复用的设备组件条目，带 `version`、`fields`、`handler` 与可选 `requires` |
| 事件定义 | event | 描述事件载荷字段的 API 2 条目，需要 `version` 与 `fields` |
| 设备 | device | API 2 的可安装装置条目，由内置组件或 Lua 脚本驱动 |
| 设备挂点 | mounts | 设备可安装位置：`hull`、`turret`、`airframe` |
| 发射架 | launcher | API 2 的导弹发射装置条目，有 `ports`、`style`、`hosts` 等字段 |
| 独立弹种 | standalone missile | 不写 `base`、id 不是 `core:*` 的 API 2 完整导弹条目 |
| 继承弹种 | inherited missile | 写 `base` 或 id 为 `core:*` 的导弹条目，只允许改 `base`、`name`、`mass_kg`、`speed_m_s`、`cost` |
| 输出表 | output / outputs | 设备脚本写入的 `output`，以及同包或依赖包读取的 `ctx.outputs` |
| 脚本事件 | emit / payload / events | 脚本广播事件、事件载荷与收到的同包事件列表 |
| 虚拟机 | VM | 游戏内置 Lua 运行时为脚本/组件创建的执行实例 |
| 周期 | tick | 设备按 `period_s` 触发的周期事件 |

## 生命周期、诊断与发布

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| 启用列表 | enabled | `profiles.json` 中当前启用的模组 id 数组，顺序即初始加载顺序 |
| 组合 | profile | `profiles.json` 中的命名启用列表，切换后需重启 |
| 一键纯净 | clean profile | MOD 管理器顶部的组合管理操作；执行后需重启生效 |
| 快捷键覆盖 | bindings | `profiles.json` 中的设备按键覆盖表，不能与战斗/界面/通用动作冲突 |
| 设备面板位置 | device_layout | 设备 HUD 面板的归一化位置 `{"x": 0~1, "y": 0~1}` |
| 安全启动 | safe mode | `-- --safe-mods` 或 `safe_scripts: true`，跳过第三方脚本 |
| 诊断报告 | diagnostics | `-- --mod-report` 写出的 `diagnostics.json`，包含 `active`、`errors`、`safe`、`scripts`、`kinds`、`stats` |
| 受保护草稿 | protected draft | 停用含模组设备的包后，存档中保留的缺件设计 |
| 草稿目录 | drafts/ | 游戏自动生成的缺件设计草稿目录，不属于模组包 |
| 依赖链 | mod_dependencies / mod_chain | 存档记录的模组依赖信息，用于恢复缺件与依赖关系 |
| 单包 | `.aemod` | 单个模组的 zip 包，根目录直接放 `mod.json` 与内容 |
| 整合包 | bundle / `.aemodpack` | 包含 `bundle.json` 和若干 `.aemod` 子包的 zip |
| 整合包清单 | bundle.json | 根目录的记录文件，含 `format` 与 `packages` 列表 |
| 模组工具 | ModKit | 提供 `check`、`pack`、`install`、`new` 的本地工具 |
| 同步内容哈希 | content hash | 联机时覆盖非本地内容、资源、脚本、`mod.json` 与同步配置的指纹 |
| 本地内容 | LOCAL | 可引用 `sync: false` 配置的内容类别；见[视觉、音频与本地内容](VisualsAudioLocale.md) |

字段名、类型名与报错文本保留英文原名，便于直接对照游戏。
