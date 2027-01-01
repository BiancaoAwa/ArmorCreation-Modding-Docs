# 常见问题

本页按主题汇总常见问答。需要逐字段规则时请转到[条目类型与字段速查](ReferenceFields.md)；需要按报错排查时请看[调试与常见错误](Debugging.md)。

## 安装、启用与加载

**模组启用了但进游戏没有效果？**
先确认已完全退出并重启；再看 **MOD 管理器 → 开发者** 的 `errors`。常见原因是 `id` 与目录名不一致、`game_version` 不满足、依赖缺失或版本不满足、条目 id 越权、资源缺失或字段无效。

**只加材料和复合装甲，需要 API 2 吗？**
不需要。纯数据用 API 1（`api_version` 与 `schema_version` 都填 `1`）即可；只有需要设备、发射架、独立弹种、组件、服务、事件或 Lua 时才用 API 2。

**`id` 应该怎么写？目录名要一致吗？**
写成 `作者.包名`，例如 `example.pack` 或 `other.armor`；只用小写字母、数字、下划线，至少包含一个点。第三方不能以 `official.` 开头，安装目录名必须与 `id` 完全一致。

**改完 `mod.json` 或配置为什么不生效？**
改包、换包、切换启用组合、修改配置后都需要重启游戏。配置当前值在 `mods/configs/<id>.json`。

**加载顺序成环怎么办？**
检查 `dependencies`、`load_before`、`load_after`，确保没有 A 等 B、B 等 A 的环。相互独立的包不要硬写顺序约束。

**导入 `.aemodpack` 后为什么没有自动启用？**
导入整合包只会在 `profiles.json.profiles` 追加一个名为“导入组合 YYYY-MM-DD HH:MM:SS”的命名组合，不会自动切换当前勾选；需要到 MOD 管理器“组合”页手动切换并重启。

## 条目、继承与配置

**怎么新增一种装甲材料，而不是改掉原版？**
用 `op: "add"`，id 写成 `你的包id:材料名`，`base` 选一个原版护甲模板（如 `core:rolled`、`core:ceramic`），再在 `data` 里覆盖 `name`、`density_kg_m3`、`protection`、`durability`、`color`。不要 `patch` `core:` 条目，除非你确实想改变原版条目本身。

**为什么 `base` 写了模组材料报错？**
`base` 只接受 `core:` 原版 id。模组材料只能作为复合装甲的 `layers[].material` 等引用，不能作为 `base`。

**`composite` 和 `plate` 怎么选？**
多种材料按层叠加、含陶瓷/间隙/背板，用 `composite`；车间里披挂的整块附加板且厚度不超过 150 mm，用 `plate`。单种新材料用 `armor`；只想复用已有材料做一层，直接写进 `composite.layers`，不要复制成新的 `armor`。

**为什么复合装甲也受 150 mm 上限约束？外壳厚度怎么算？**
模组内容加载时对 `composite` 的校验较宽松，只要求 `layers` 非空、每层 `thickness_mm >0`；但方案布置进车间并写入车辆设计时，必须满足层数 `1~12`、每层 `≥2 mm`、`shell_mm` 为 `0` 或 `2~32 mm`、总厚 `2×shell_mm + Σ层厚 ≤150 mm`、名称不超过 48 字符。`shell_mm` 不是附加项：游戏会在最前和最后各加一层同厚 `rolled` 钢，因此两侧合计 `2×shell_mm`。需要超过 150 mm 的整体结构装甲时，用基础结构装甲（原版 `8~300 mm`）或模块化装甲，而不是 `composite`。

**为什么同样 60 mm 钢，斜着打更厚、有时候还跳弹？**
结算时等效厚度是 `厚度 × 防护系数 / 调整后入射系数`：倾斜会放大厚度，APCR/APDS 的负转正会进一步加重；动能弹另有基于 `口径/厚度` 的过匹配修正（`1.5~4.3` 倍过渡），大口径打薄板会降低跳弹概率。完整公式、弹种表和复合层/磨损规则见[装甲与弹道结算逻辑](ArmorBallistics.md)。

**为什么改了 `gun` 预设的口径或倍径，穿深、装填、后坐全变了？**
`gun` 预设只映射 `caliber_mm` 与 `barrel_calibers`，但这两个值同时参与穿深、初速、质量、后坐冲量/行程、装填基准与散布计算；超过刻度参考速度 `220` 后还有软上限。速度、母胚、装填系数与部件状态的完整公式见[武器、装填与火控逻辑](WeaponFireControl.md)。

**为什么 `ammo` 条目不能给坦克炮加一种新弹？**
`ammo` 条目只给 `machine_gun.ammo` 提供 `speed_m_s` 与 `penetration_mm`，不会进入坦克炮/榴弹炮的弹种表；炮射导弹走 API 2 的导弹与发射架条目。坦克炮当前可用弹种由炮族、口径、倍径和分装/炮射制导兼容决定，见[武器、装填与火控逻辑](WeaponFireControl.md)。

**为什么装了两台同功率发动机，功率没有翻倍？**
多台发动机按额定功率排序后权重依次乘 `1.0 / 0.56 / 0.56² …`，两台同功率只得到 1.56 倍标定功率，而怠速油耗、额定油耗与发热仍按各发动机累加。备用发动机也不参与并联，只在常规发动机全部失效后接管。完整权重、散热与油耗公式见[动力、传动与机动逻辑](MobilityPowertrain.md)，新液冷/风冷网络见[散热、液冷回路与热管理](CoolingThermalManagement.md)。

**为什么发动机过热、水温飙升，风扇/水泵好像没转或液冷回路不工作？**
先看驾驶面板“车窗 / 热管理 / 传动”：确认发动机温度与输出、有效风量、机械/电动风扇 rpm 或“未供电/损毁”、以及冷却页四步诊断。常见原因：液冷发动机缺芯体/水泵/热管或冷管；电动风扇/水泵电网供电不足或优先级被抢；风扇未对准芯体/方向反了/缺导流罩；车体百叶或盖板关闭、被装甲挡住或进排风不连通；芯体储液 0 或管路健康 ≤92% 漏液。完整公式、组件参数、冷却方式、试算与修理流程见[散热、液冷回路与热管理](CoolingThermalManagement.md)。

**冷却方式怎么选？燃气轮机为什么不能改液冷？**
活塞发动机可选液冷（0，需要芯体+泵+双管）、自然风冷（1）或强制风冷（2）；只装发动机而没有冷却组件/`cooling_mode` 字段时走简化模型。燃气轮机固定使用 `3` 燃机进排/强制冷却，会按进气流量调整进气温度与耗热，不能改为液冷。模组不能用数据包定义散热部件或自定义冷却液；`engine` 条目仍可声明机型并由原生系统套用散热。

**为什么发动机功率很高，极速还是被卡住或起步很肉？**
极速取“挡位极速”和“动力平衡极速”的较小值，还受履带 `108 km/h`、轮式 `142 km/h` 上限约束；起步则看 1 挡牵引比，低于 0.48 会提示主减速比偏小。主减速比、齿比、主动轮半径、接地压力与车重都会参与，见[动力、传动与机动逻辑](MobilityPowertrain.md)。

**复合装甲引用别的模组材料，为什么报“缺少材料”或“未声明依赖”？**
报“缺少材料”时，先确认目标材料 id 没拼错（原版写 `core:`，模组写完整 `<包id>:<条目名>`）且目标模组已启用并在本包之前加载；建议在 `dependencies` 写入目标包及版本以保证顺序。报“未声明依赖”通常是因为 `patch`/`replace`/`remove` 了其他包的条目，或 `uses_services`/`uses_events` 引用了其他包，这些情况必须写入 `dependencies`；`optional_dependencies` 只表示可选，不提供修改或服务引用授权，也可能未安装。

**为什么引用别的模组报“未声明依赖”？**
跨包修改条目（`patch`/`replace`/`remove`）或 `uses_services`/`uses_events` 引用必须在 `dependencies` 写入目标包及版本；`optional_dependencies` 只表示可选，不提供修改权限。要改可选依赖的条目时，把它挪到 `dependencies`。

**`patch`、`replace` 和 `remove` 怎么选？**
只改少数字段用 `patch`；要整体重写对象用 `replace`（必须提供完整有效字段）；要删除条目用 `remove`，并确认没有其他条目引用它。新增自己的条目用 `add`。

**为什么 `patch` 了一个原版条目，别的材料也变了？**
`patch` 修改的是原版条目本身；之后加载的、以该 `core:` 条目为 `base` 的派生条目会读到修改后的数值，加载顺序不同影响范围也不同。只改原版会有全局影响；想新增材料请用 `add` + `base`。

**`game_version` 怎么填？**
规则支持 `>= > <= < = ^` 和空格 AND；建议只写最低兼容下界，例如 `">=0.71.0"`，不写上界，避免未来版本被无关拦截（游戏本身不禁止上界）。

**为什么 `sync: false` 的配置报“同步内容不可引用本地配置”？**
只有 LOCAL 类内容（`template`、`voice`、`audio`、`music`、`crew_look`、`crew_head`、`theme`、`livery`、`decal`、`fx`）可以引用 `sync: false` 的本地配置。`armor`、`composite`、`device` 等非 LOCAL 条目请使用 `sync: true`（默认）或直接写值。

**配置项 `settings` 不显示或报错？**
确认已启用 `official.config_ui`；配置键名符合 `^[a-z][a-z0-9_]*$`；`default` 在 `min~max` 内、`choice` 的默认值在 `options` 中；修改配置后需要重启。只有 LOCAL 类内容能引用 `sync: false` 的配置。

**`device.parameters` 和 `settings` 是同一套结构吗？**
是的。`device.parameters` 最多 24 个字段定义，每项采用 `settings` 同款 `{type, default, label, ...}` 结构，默认值必须通过同类型校验；键必须匹配 `^[a-z][a-z0-9_]{0,31}$`。

## 资源、模型与外观

**`assets_redirects` 能替换什么？**
用于把 `res://assets/...` 原版资源路径重定向到包内文件，例如声音、贴图或模型。key 必须以 `res://assets/` 开头，value 必须是包内相对路径，扩展名必须相同且文件存在；不能用它绕过字段校验。完整规则见[资源与模型规范](AssetsAndResources.md#assets_redirects)。

**`preview` 图片为什么报资源缺失？**
`preview` 是包内相对路径，文件必须存在、扩展名为 `png/jpg/webp` 且通过安全路径检查；不要写绝对路径或 `..`。

**自定义模型为什么加载失败？**
模型必须是包内 `glb/gltf`，实际存在；API 2 加载时会检查为 PackedScene、含 1~256 个非空 `MeshInstance3D`；glTF 外部 `uri` 要内嵌 `data:`，`extensionsUsed` 只能包含允许的扩展。详见[资源与模型规范](AssetsAndResources.md)。

**为什么 `part` 的 `model` 写了却没有换外观？**
`0.81.1` 会校验 `part.model` 的格式与资源存在，但安装与渲染不使用它；装饰件外观实际由 `base` 对应的原版模型决定，省略或无效 `base` 时回退 `crate`。要换外观请改用其他支持模型的 `device` 等条目，或等游戏版本更新。

**`voice` 能整包替换一套车组语音吗？**
不能。一个 `voice` 条目只有一段 `sound` 和一个 `event`（缺省 `battle_ready`）；新增语言以原版中文车组语音包为底，只替换匹配的那个事件，其余事件继续用中文语音；`ja` 日语声库不经过该替换路径。完整规则与 92 个事件见[视觉、音频与本地内容](VisualsAudioLocale.md#voice)。

**为什么 `theme.accent` 只改了一部分界面颜色？**
`0.81.1` 中 `accent` 只写入部分控件的悬停/按下文字颜色；焦点框、`PrimaryAction` 按钮背景、进度条等仍使用内置 `ACCENT` 常量，不受 `theme` 条目控制。

## 生涯、生产与市场

**为什么产品不能排产？**
先确认产品已在产品档案登记为正式供应（原型车排产合同批次时会自动登记；停产型号需先恢复供应），并且工位等级足够：车长 >8.5 m、车宽 >4.1 m 或质量 >72 t 需要 2 级工位，车长 >12 m、车宽 >5 m 或质量 >100 t 需要 3 级工位，否则要升级工位或选择“委托生产”。另外破产重整前不能新排产。规则见[生产、合同与市场经营](ProductionContractsMarket.md#production-plan)。

**合同验收通过后为什么还不能收款？**
验收通过只代表产品指标合格，合同进入“已通过/可交付”；非试验合同还要排产并质检出足量“合格”成品，再按批次交付才会收款。开发/改型合同使用未登记原型车时，排产会先自动扣除登记费；交付时仍是原型也要先补登记。详见[生产、合同与市场经营](ProductionContractsMarket.md#contracts-orders)。

**重涂装、换乘员语言或调整装饰件后，原有试验记录还能用吗？**
能用。同版本判定取完整设计键、`test_key`（忽略涂装与乘员语言）、`engineering_key`（再忽略站台编号与装饰附件）三者之一，任一相同即可沿用试验记录；改动结构、装备或材料则需按新版本重新试验。详见[试验、展会、竞赛与自主科研](TrialsExposCompetitionsResearch.md#trial-records)。

**展会、设计评选、企业竞赛和自主科研分别怎么开始？**
展会和设计评选从企业活动页选择产品参加，注意各展会的周期、声望、试验/交付门槛，以及设计评选要求的同版本通过记录；企业竞赛按赛事门槛报名一款在售正式产品，测试类赛事现场跑试车任务，战斗类赛事用实车参战；自主科研项目免费登记，也没有数量限制，满足新增成果目标后会在下一次操作提交时自动结算。完整条件与奖励见[试验、展会、竞赛与自主科研](TrialsExposCompetitionsResearch.md)。

**员工明明雇了，为什么岗位加成没有生效？**
岗位能力只取当前时段正在履职的那名员工：用餐（夜班试车岗除外）、休息、休假、培训、疗养或出击待核对期间都不生效；同一岗位同一班次只能有一位负责人，空缺由基础班组代理，按 0 级无加成。培训固定花 500，时长 2 时段（有在岗教员或职工餐厅）或 4 时段，等级与日薪立即提升但培训结束前不履职。详见[员工、军营与医疗](WorkforceCampMedical.md#workforce-management)。

**重伤后的岗位限制能靠疗养或辅助装备恢复吗？**
不能。单项伤情达到 72% 会永久写入长期伤情与岗位限制（下肢限制试车/驾驶员，上肢限制制造/装填手，头部限制检验/炮手），治疗加速只影响恢复速度，辅助装备也只是档案外观，不改变资格。疗养期间仍领日薪，可随时改治疗安排：55% 前住院护理每时段 115、55% 后专项康复每时段 125，其余 100；在役且未处于出击/待核对状态，或处于疗养中，都可办理退役；退役后仍可返聘为检验、教员或顾问。详见[员工、军营与医疗](WorkforceCampMedical.md#medical-care)。

**乘员受伤后为什么不动也不自救？**
生命值 `≤ 22` 就进入“失去行动能力”，不能自救也不能占岗，只能等队友包扎；生命垂危（`22 < hp ≤ 44`）会强制自救，重伤/轻伤则只在车辆空闲（速度 `< 3.2 km/h` 且无油门）或本人岗位不被驾驶/瞄准开火/手动装填占用时自救，岗位一被需要就会取消。互救需要不在车外、状态为健康/轻伤/伤情稳定且未在急救中的帮手，且医疗包必须在同舱或跨舱 `2.85 m` 内、未损毁且还有次数。详见[乘员、车组与战伤救护](CrewStationsCasualtyCare.md#first-aid-medkits)。

**为什么同一个炮位，换了座位或换个人效率差很多？**
炮手/装填手效率不是只看岗位：座位到炮尾/舱口的距离按 `fit_range` 从 `1.0` 平滑降到 `0.48`，装填还受最近的同炮种弹药架距离、炮塔容积（无炮塔为 `1.0`，有炮塔 `0.54~1.0`）、半躺姿态 `×0.8` 与舱壁/模块干涉告警的 `confined` 折减影响；同一座位每多挂一个副职，全部职责还除以 `1.22`，副职只按 `0.76` 计。战斗中个人效率再随生命值、受伤部位和是否包扎下降，头部伤对车长/炮手、腿部伤对驾驶员、手臂伤对装填手/炮手/驾驶员惩罚更重。详见[乘员、车组与战伤救护](CrewStationsCasualtyCare.md#station-placement)。

## API 2、脚本与设备

**能改游戏原生 UI 或打包 `.gd`、`.tscn` 吗？**
不能。模组只支持数据条目、资源和 API 2 的 `scripts/*.lua`；原生 UI 不可替换，`.gd`、`.tscn` 和其他脚本不在允许范围内。

**Lua 脚本的 `register` 为什么报错？**
`register(ctx)` 必须定义且只能返回空表；设备函数固定叫 `device(ctx)`；自定义组件的函数名与 `component.handler` 一致；`service` 的函数名与 `service.handler` 一致。

**为什么声明 `component` 或 `service` 却没定义脚本会报错？**
声明 `component` 或 `service` 的包必须有 `script`，`component.requires` 中的权限还必须在当前包 `capabilities` 中；`handler` 对应的函数需要定义在脚本里。`event` 不需要 `handler`，也不强制声明 `script`。

**设备不写 `mounts` 会怎样？**
`device.mounts` 省略时默认允许 `hull`、`turret`、`airframe` 三个挂点。显式填写时必须非空且只能取这三者；`vehicles` 含 `tank` 时 `mounts` 必须包含 `hull` 或 `turret`，含 `helicopter` 时必须包含 `airframe`。

**为什么发电后车变慢、油耗和温度反而上升？**
`0.81.1` 中基础发电、附属发电机和牵引降压电源的实际输出会占用发动机轴功率：`power_ratio = clamp(1 − grid.shaft_w / max(1, 可用发动机功率(kW)×1000), 0, 1)`，曲轴输出、峰值扭矩与传动功率都会乘 `power_ratio`，同时发动机负荷改成 `负荷×power_ratio + (1−power_ratio)`，使热负荷与油耗按更高的电负荷计算。APU 不占轴功率，但按 `0.62 L/h + 实际输出×0.00032 L/h` 独立耗油。详见[电力、蓄电池与辅助动力](ElectricalPowerSystem.md)。

**直升机设备能用 `power: "electric"` 吗？**
不能。`vehicles` 包含 `helicopter` 时 `power` 不能为 `electric`，只能取 `none` 或 `engine`。

**为什么 `power: "electric"` 的设备显示有电却离线或时好时坏？**
`0.81.1` 起电动设备按车载直流电网中**该设备实际分到的供电比例**判在线：`ctx.online` 要求设备已启用、健康 >0.05 且电网分配 `ratio >0`；全车有电但优先级更低、被启动门槛挡住、等待供电稳定、电压不符或被“次要负载/配电分区保护”切断时仍会离线，`ratio <1` 的降功率则仍算在线。读取 `ctx.power` 的 `requested_w / received_w / ratio / reason` 可定位原因；模组电动设备默认按待机 8 W、工作 60 W、优先级 3 接入，可加 `power_spec` 调整。详见[电力、蓄电池与辅助动力](ElectricalPowerSystem.md#mod-power-spec)。

**`device.power_spec` 怎么写？为什么报 `data.power_spec 需要电气设备和有限非负参数`？**
`power_spec` 只允许写在 `power: "electric"` 的坦克设备上，且必须是对象；可写 `standby_w`、`work_w`、`peak_w`、`peak_s`、`priority`、`minimum`、`volts`、`activity`，数值字段需为有限数且 0~1,000,000，`peak_s ≤60`、`priority 0~4`、`minimum ≤1`、`volts` 取 0/12/24/48、`activity` 必须是字符串。常见报错原因是设备不是 `electric`、把 `power_spec` 写成数组/字符串、或把 `priority/minimum/peak_s` 写成负数或超范围。完整默认值与示例见[电力、蓄电池与辅助动力](ElectricalPowerSystem.md#mod-power-spec)与[条目类型与字段速查](ReferenceFields.md)。

**`device.key` 怎么填？快捷键冲突怎么办？**
`key` 不超过 24 字符，且必须是游戏能识别的按键名；声明 `key` 还必须在 `capabilities` 中包含 `input`，否则报“缺少 input 权限”。若想覆盖按键而不改模组，在 `profiles.json` 的 `bindings` 中用 `{"<设备条目id>": "键名"}` 覆盖 `device.key`；覆盖键不能与战斗、界面或通用动作冲突。按键冲突或与其他设备重复时不会注册热键，HUD 按钮仍可用并显示“按键冲突 · ”。

**同一个 API 2 包里，`missile` 和 `launcher` 能用同一个 id 吗？**
不能。同一 API 2 模组里，`missile` 与 `launcher` 不能共用同一个 id，请给发射架和弹种分别取不同的条目名。

**`uses_services` 与 `uses_events` 能引用谁？**
只能引用自己包或 `dependencies` 中声明的包所提供的服务/事件，目标必须存在、未删除且版本满足。key 形如 `作者.包:服务或事件id`，值必须是合法版本规则；未声明的 `emit` 会报“未声明 emit”。

**为什么 `ctx` 上挂的数据下一次调用就没了？**
`ctx` 是每次调用重新构造的表。会话内状态用返回表的 `state`，下次从 `ctx.state` 读取；跨会话保存用 `save`/`ctx.saved` 并声明 `persist` 权限。

**`display` 组件和脚本返回的 `text` 谁生效？**
每帧 `tick` 先执行 `display`（写入带占位符的文本），再执行脚本；脚本返回的 `text` 会覆盖 `display` 的结果。因此要保留 `display` 的 `{distance}`/`{angle}` 文本，就不要返回 `text`；要由脚本动态控制显示则返回 `text` 即可。

**为什么 `save` 返回了却没有写入文件？**
`save` 需要 `persist` 权限，并且只有玩家操控过该设备后，退出时才会写入 `mods/storage/<owner>/<hash>.json`；`save` 只接受标量表，嵌套表或超限会在校验阶段停掉设备。

**`fire` 和 `force` 为什么在直升机或非玩家操控时不生效？**
`fire`/`force` 只在 `input` 或 `tick` 事件、设备在线、平台为 `tank` 且当前由玩家操控时可用；直升机上不可用。另外它们分别需要 `fire`/`impulse` 权限与各自冷却。

**`query` 测距有次数限制吗？**
有。`query` 需要 `observe` 权限，返回值 >0 时触发，范围夹取 0.1~1200 m；每物理帧所有设备合计最多 8 次测距。`ctx.distance` 是 `sensor` 射线命中距离，未命中为 `-1`。

**`output`、`outputs`、`emit` 有什么区别？**
`output` 是设备脚本写出的标量表；`ctx.outputs` 是本包或依赖包在线设备的 `{设备id: {type, values}}`，最多 8 个；`emit` 用于广播同包事件，事件 id 必须在 `uses_events` 声明，`payload` 必须满足事件 `fields`。

## 联机、存档与发布

**带 Lua 的模组能联机吗？**
不能。带 Lua 脚本或活动设备组件的包只能离线；无脚本、无活动设备组件的 API 2 数据包和 API 1 数据包可联机。`-- --safe-mods` 会跳过第三方脚本，脚本包会加载失败并记录原因。

**为什么脚本包在安全启动后加载失败？**
这是预期行为：安全启动跳过第三方脚本，脚本包因缺少脚本支持而加载失败，原因写入 errors（“安全启动已跳过脚本，原组合不变”）。正常启动并启用后才会执行。

**游戏里的旧版发动机、旧版散热器、旧版自动装弹机和旧版分层装甲，能用模组重新做出来吗？**
不能。旧版发动机、旧版散热器、旧版分层装甲不晚于 `0.76.2` 已弃用，旧版自动装弹机自 `0.80.0` 起标为旧件；`0.81.1` 仍对旧载具提供兼容保留：旧载具可以继续使用或升级，但不能用数据包新建。`engine`、`suspension` 只写现代发动机/悬挂表；`plate` 是单块附加板预设，`composite` 是复合装甲方案，都不是旧版分层板；API 2 `device` 也不是原生自动装弹机。弃用时间与兼容方式分列在[动力、传动与机动逻辑](MobilityPowertrain.md)、[武器、装填与火控逻辑](WeaponFireControl.md)、[护甲、复合装甲与附加板](ArmorCompositePlate.md)与[兼容性与版本边界](Compatibility.md)。

**0.81.1 里哪些模组类型有额外限制？**
`template` 只能由官方库写入，第三方只能引用；`ammo` 只覆盖机枪弹药，不能给坦克炮加弹种；`part.model` 会通过校验但运行时不用于替换外观；`missile` 在 API 1 下只支持 `base`、`name`、`mass_kg`、`speed_m_s`、`cost`，完整功能要走 API 2。完整说明见[条目类型与字段速查](ReferenceFields.md)的“按系统的实际作用与限制”。

**旧设计里的“备用供电”模块还能用吗？升级会怎样？**
能。`power_module` 在 `0.81.1` 改标为“历史供电模块 · 存量”，旧载具保留原有发电资格与旧用电关系（每件旧供电模块提供 30 秒历史备用供电，旧负载不参加新电网预算竞争），但不能新增、复制或研发；新装的设备按新电网预算结算，可能限载。一键升级会放弃原基础发电资格并移除旧模块，正式保存并读回后永久退役，不能回退；升级前请备份或先确认新发电/蓄电池足够。详见[电力、蓄电池与辅助动力](ElectricalPowerSystem.md#legacy-power)。

**用 `research` 能给模组装备加研发门槛吗？**
不能。原版可研发型号来自游戏内置装备表；模组新增 `research` 只会向科技树加入一个科技组节点（通常显示 `0/0`），不会生成可研发型号，也不会让其他模组条目受研发锁限制。只有需要在科技树界面留下节点记录时才写 `research`。科技树结构、76 个原版节点与研发费用见[生涯、科技树与经济](CareerResearchEconomy.md)和[原版 core id 速查](CoreIds.md#research)。

**`economy.order_factor` 会降低我的采购花费吗？**
不会。`order_factor` 乘的是订单/采购合同里客户支付给企业的金额；`cash_factor` 与 `research_factor` 乘的是战斗、试验、产品发布、里程碑等经 `Growth.amount` 结算的现金/研发点奖励，不影响声望，也不直接进入订单研发点结算。多个包的叠乘与覆盖规则见[生涯、科技树与经济](CareerResearchEconomy.md)。

**“经典悬挂”“经典轮型”还能正常用吗？**
可以。经典悬挂 T0~T2、R0~R2 与经典轮型保留在目录中可直接选用，界面会标“经典款/旧式”；它们和已弃用的旧版基础传动、旧版散热器不同，不属于拆除即退役。模组不能用 `suspension` 新增经典编号或车轮类型，详见[动力、传动与机动逻辑](MobilityPowertrain.md)。

**升级模组后旧存档会坏吗？**
只新增条目通常安全；调整现有数值或新增字段通常仍可读取，但表现可能变化；删除、重命名条目或改变 `type`/`base` 可能导致旧引用缺件。升级时保留旧条目 id，把破坏性改动记录到 CHANGELOG。

**旧存档里出现缺件或受保护草稿怎么办？**
存档记录了模组依赖链。重新启用原来的模组即可恢复；确实不需要时用“移除缺件并另存”。发布后尽量不要改已有条目的 `id`。

**怎么分享带模组的车辆？对方导入提示缺少 MOD 怎么办？**
蓝图只包含车辆设计与引用清单，不包含模组包。接收方需要安装并启用所有引用模组，且版本满足导出时的 `^` 兼容规则；缺失时导入会失败并把原件保留到 MOD 管理器草稿，补齐并启用模组并重启后，可在草稿中恢复到仓库，或重新导入原始 `.aev` 或设计码。格式、体积限制与完整报错见[车辆蓝图与设计码](BlueprintSharing.md)。

**README 和 CHANGELOG 要放进 `mod/` 吗？**
不要。`mod/` 只放运行需要的 `mod.json`、`content/`、`patches/`、`scripts/` 和资源；README、CHANGELOG、`dist/` 留在包外，随发布仓库一起提供。

**怎么打包、怎么发布？**
用 ModKit：先 `python modkit.py check <mod目录>`，再 `python modkit.py pack <mod目录> --out dist/`，生成 `<id>-<version>.aemod`。命令与包体规则见[打包格式与包体规则](PackagingRules.md)，发布结构、模板和检查清单建议见[发布流程与模板](ReleaseWorkflow.md)。

## 工具与文档

**为什么 `modkit.py check` 通过了，游戏里仍报字段错误？**
ModKit 是静态检查工具，内置规则版本可能落后于本机游戏；使用前把其 `GAME_VERSION` 常量改成本机 `0.81.1`，并以游戏内开发者面板的 `errors` 与当前版本文档为准。静态检查也无法发现 Lua 运行期错误。

**怎么查看当前版本的全部 `core:` id？**
游戏 **MOD 管理器 → 开发者** 面板会显示完整 `core:` 列表；常用项见[原版 core id 速查](CoreIds.md)。

**为什么文档和示例里的文件用 PascalCase？**
游戏只校验路径安全与扩展名，不强制文件名风格；本仓库统一使用 PascalCase 作为文本与文件规范，游戏固定文件名（`mod.json`、`profiles.json`、`search-index.json` 等）和固定目录名（`content/`、`patches/`、`scripts/`）保持原样。

**文档站上的 `查看源代码`、`查看历史`、`编辑` 链接会改游戏文件吗？**
不会。这些链接指向 GitHub 文档仓库的 Markdown 页面，方便查看与提交文档修改；与游戏安装目录无关。文档站只是静态展示，不参与模组加载。

## AI Agent 与本地拆包

**怎么让 AI Agent 直接读取这套文档？**
站点构建会生成 `/llms.txt`（分组摘要与链接）、`/llms-full.txt`（全部文档 Markdown 原文）和 `/search-index.json`（按页搜索索引）；文档仓库根目录还有 `AGENTS.md`。结构与限制见[机器可读入口参考](AgentExports.md)，页面总览见 [AI Agent 界面](AgentSupport.md)（文档 + 提示词）。

**怎样在本地拆包查字段或原版脚本行为？**
完整手动步骤见[手动拆包教程](UnpackManual.md)：在本地运行 `python Tools\UnpackGame.py "<游戏安装目录>\ArmorCreation.pck" Research\Extracted`（`0.81.0` 及以后；`0.80.0` 及更早版本改传 `ArmorCreation.exe`）提取数据与脚本令牌缓冲，再运行 `python Tools\DecodeGameScripts.py Research\Extracted Research\Decoded` 生成伪源码；`--all` 可导出贴图、模型、音频等资源。脚本解压需要 `zstandard`（`requirements-tools.txt`），工具只读原文件，不会修改游戏文件。为什么 AI 需要这些产物见 [AI 与拆包查证](AgentUnpack.md)，格式原理见[游戏包与脚本格式](GamePackageFormat.md)。

**拆包得到的 `.gd.txt` 能直接当模组脚本用吗？**
不能。`.gd.txt` 是 token 级伪源码，只用于检索字段名、常量与接口逻辑，不保证可编译或语义完整；模组脚本只支持 API 2 的 Lua，原版脚本与资源也不得打包进模组或重新发布。详见 [AI 与拆包查证](AgentUnpack.md)。

**AI Agent 生成的模组文件能直接发布吗？**
不能跳过验证。先确认字段和规则对应 `0.81.1`，并遵守 [AI Agent 约束与边界](AgentRules.md)；运行 `python modkit.py check <mod目录>`，再重启游戏查看 **MOD 管理器 → 开发者** 的 `errors`，脚本与设备还要进游戏实测；发布前按[发布流程与模板](ReleaseWorkflow.md)自检，并确认没有把 `Research/` 等研究产物混进 `mod/`。流程与任务模板见 [AI Agent 工作流](AgentWorkflow.md)。
