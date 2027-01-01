# 常见问题

**模组启用了但进游戏没有效果？**
先确认已完全退出并重启；再看 **MOD 管理器 → 开发者** 的 `errors`。常见原因是 `id` 与目录名不一致、`game_version` 不满足、依赖未启用、条目 id 越权或资源缺失。

**只加材料和复合装甲，需要 API 2 吗？**
不需要。纯数据用 API 1（`api_version` 与 `schema_version` 都填 `1`）即可；只有需要设备、发射架、独立弹种、组件、服务、事件或 Lua 时才用 API 2。

**为什么复合装甲能超过 150 mm，附加板不行？**
150 mm 是 `plate`（附加装甲板）的车间尺寸上限；`composite` 的 `layers` 只要求每层 `thickness_mm >0`，模组条目校验没有总厚上限。

**怎么新增一种装甲材料，而不是改掉原版？**
用 `op: "add"`，id 写成 `你的包id:材料名`，`base` 选一个原版护甲模板（如 `core:rolled`、`core:ceramic`），再在 `data` 里覆盖 `name`、`density_kg_m3`、`protection`、`durability`、`color`。不要 `patch` `core:` 条目，除非你确实想影响所有派生材料。

**为什么 `base` 写了模组材料报错？**
`base` 只接受 `core:` 原版 id。模组材料只能作为复合装甲的 `layers[].material` 等引用，不能作为 `base`。

**为什么引用别的模组报“未声明依赖”？**
跨包引用或修改必须在 `dependencies` 写入目标包及版本，例如 `"awa.armor": ">=0.2.1"`；`optional_dependencies` 只表示可选，不提供修改权限。

**`game_version` 怎么填？**
只写最低兼容下界，例如 `">=0.71.0"`。支持 `>= > <= < = ^` 和空格 AND，但不要写上界，避免未来版本被无关拦截。

**能改游戏原生 UI 或打包 `.gd`、`.tscn` 吗？**
不能。模组只支持数据条目、资源和 API 2 的 `scripts/*.lua`；原生 UI 不可替换，`.gd`、`.tscn` 和其他脚本不在允许范围内。

**带 Lua 的模组能联机吗？**
不能。带 Lua 脚本或活动设备组件的包只能离线；无脚本、无活动设备组件的 API 2 数据包和 API 1 数据包可联机。安全启动会跳过第三方脚本。

**改完 `mod.json` 或配置为什么不生效？**
改包、换包、切换启用组合、修改配置后都需要重启游戏。配置当前值在 `mods/configs/<id>.json`。

**README 和 CHANGELOG 要放进 `mod/` 吗？**
不要。`mod/` 只放运行需要的 `mod.json`、`content/`、`patches/`、`scripts/` 和资源；README、CHANGELOG、`dist/` 留在包外，随发布仓库一起提供。

**怎么打包？**
用 ModKit：先 `python modkit.py check <mod目录>`，再 `python modkit.py pack <mod目录> --out dist/`，生成 `<id>-<version>.aemod`。多个包可用 `.aemodpack` 整合包，格式见[打包与发布](tools-and-release.md)。
