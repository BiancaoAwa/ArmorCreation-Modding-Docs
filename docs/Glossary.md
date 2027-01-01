# 术语表

| 术语 | 英文/缩写 | 含义 |
| --- | --- | --- |
| AC | ArmorCreation | 《装甲工程师》游戏 |
| 模组包 | mod package | 一个 `id` 对应的完整模组，目录名等于该 `id` |
| 清单 | manifest | 模组根目录的 `mod.json` |
| API 1 | API 1 data pack | 只能改数据条目的模组接口，`api_version=1`、`schema_version=1` |
| API 2 | API 2 data / Lua pack | 支持设备、发射架、独立弹种、组件、服务、事件和 Lua 的接口，`api_version=2`、`schema_version=2` |
| schema | schema version | 数据结构版本；必须与 `api_version` 相同 |
| 命名空间 | namespace | 条目 `id` 冒号前的部分，例如 `awa.armor:rha` 中的 `awa.armor` |
| 条目 | entry | `content/` 或 `patches/` 中带 `type`、`id`、`op`、`data` 的对象 |
| 原版条目 | core entry | `id` 以 `core:` 开头的游戏内置条目 |
| 操作 | op | 对条目的操作：`add`、`patch`、`replace`、`remove` |
| 护甲材料 | armor | 单种装甲材料条目，字段含 `base`、`density_kg_m3`、`protection`、`durability` |
| 复合装甲 | composite | 多层结构条目，由 `shell_mm` 与 `layers[].material` / `thickness_mm` 组成 |
| 附加板 | plate | 车间披挂板件条目，宽 ≤7.1 m、高 ≤3.9 m、厚 ≤150 mm |
| 发射架 | launcher | API 2 的导弹发射装置条目，有 `ports`、`style`、`hosts` 等字段 |
| 设备 | device | API 2 的可安装装置条目，由内置组件或 Lua 脚本驱动 |
| 继承模板 | base | 新条目继承的原版 `core:` 条目，用于补齐未写字段 |
| 官方模板 | template | 官方库 `official.base_lib` 提供的可复用模板，通过条目 `template` 字段引用 |
| 资源重定向 | assets_redirects | `mod.json` 中把原版 `res://assets/...` 资源替换为包内文件 |
| 补丁 | patch | 在原对象上合并字段的 `op`，不丢弃未写字段 |
| 硬依赖 | dependencies | 必须安装并满足版本的依赖，同时授予跨包修改权限 |
| 可选依赖 | optional_dependencies | 已安装时才检查版本，不强制存在，也不授予修改权限 |
| 加载顺序 | load order | 由 `enabled`、依赖、`load_before`、`load_after` 决定的包加载次序 |
| 组合 | profile | `profiles.json` 中的命名启用列表，切换后需重启 |
| 整合包 | bundle / `.aemodpack` | 包含 `bundle.json` 和若干 `.aemod` 子包的 zip |
| 单包 | `.aemod` | 单个模组的 zip 包，根目录直接放 `mod.json` 与内容 |
| 能力 | capability | API 2 在 `capabilities` 中声明的权限，例如 `lua`、`hud`、`observe` |
| 处理器 | handler | 条目声明的 Lua 函数名；设备固定为 `device`，脚本入口为 `register` |
| 上下文 | ctx | Lua 函数收到的环境表，包含事件、设备状态、参数与权限附带字段 |
| 标量表 | scalar table | 只含有限数、布尔、短字符串的扁平表；用于 `state`、`save`、`output` |
| 持久化 | persist | 脚本通过 `save`/`saved` 跨会话保存的数据 |
| 虚拟机 | VM | 游戏内置 Lua 运行时为脚本/组件创建的执行实例 |
| 周期 | tick | 设备按 `period_s` 触发的周期事件 |
| 诊断报告 | diagnostics | `-- --mod-report` 写出的 `diagnostics.json`，包含 `active`、`errors`、`safe`、`scripts`、`kinds`、`stats` |
| 安全启动 | safe mode | `-- --safe-mods` 或 `safe_scripts: true`，跳过第三方脚本 |
| 本地内容 | LOCAL | 可引用 `sync: false` 配置的内容类别；见[视觉、音频与本地内容](VisualsAudioLocale.md) |
| 同步配置 | sync | `settings[].sync` 为 `true` 时参与联机同步与内容哈希 |
| 同步内容哈希 | content hash | 联机时覆盖非本地内容、资源、脚本、`mod.json` 与同步配置的指纹 |
| 受保护草稿 | protected draft | 停用含模组设备的包后，存档中保留的缺件设计 |
| RHA | Rolled Homogeneous Armor | 均质轧制装甲钢，原版 `core:rolled`，防护基准 1.00/1.00/1.00 |
| HHA | High Hardness Armor | 高硬度装甲钢，原版 `core:hard` |
| KE | Kinetic Energy | 动能弹；`protection` 第一轴 |
| HEAT | High-Explosive Anti-Tank | 破甲弹；`protection` 第二轴 |
| HE / HESH | High-Explosive / HESH | 高爆/碎甲弹；`protection` 第三轴 |
| APS | Active Protection System | 主动防御系统，对应 `aps` 条目 |
| NERA | Non-Explosive Reactive Armor | 非爆炸反应装甲；AC 中用 `composite` 多层结构表达，没有独立类型 |
| ERA | Explosive Reactive Armor | 爆炸反应装甲；游戏没有独立 ERA 类型，只能使用已有类型与资源表达 |

字段名、类型名与报错文本保留英文原名，便于直接对照游戏。
