# 调试与常见错误

启动、安装、组合与存档生命周期见[加载、安装与生命周期](LoadOrderAndLifecycle.md)。

## 诊断入口

| 入口 | 作用 |
| --- | --- |
| **MOD 管理器 → 开发者** | 查看 `errors`、`stats`、diagnostics、history、sync 与完整 `core:` id 列表 |
| 启动参数 `-- --mod-report` | 在 `mods/` 下写出 `diagnostics.json` |
| 启动参数 `-- --safe-mods` | 安全启动，跳过第三方脚本 |
| `profiles.json` 的 `"safe_scripts": true` | 与安全启动相同，跳过第三方脚本 |

`diagnostics.json` 主要字段：

| 字段 | 含义 |
| --- | --- |
| `active` | 当前激活/启用的模组 |
| `errors` | 加载、字段、资源、依赖、脚本等错误 |
| `safe` | 是否为安全启动，或上次启动未完整结束触发的保护模式 |
| `scripts` | 脚本加载/运行统计 |
| `kinds` | 条目类型统计 |
| `stats` | 模组统计 |

## profiles.json

```json
{
  "enabled": ["official.base_lib", "official.config_ui", "biancao.example"],
  "safe_scripts": false,
  "profiles": {
    "默认": ["official.base_lib", "official.config_ui", "biancao.example"]
  },
  "bindings": {},
  "device_layout": {}
}
```

| 键 | 说明 |
| --- | --- |
| `enabled` | 启用的模组 id 数组，顺序即加载顺序 |
| `safe_scripts` | `true` 时跳过第三方脚本 |
| `profiles` | 命名组合：`{"组合名": ["id", ...]}`；可在 MOD 管理器 → 组合保存、切换、重命名、删除 |
| `bindings` | 设备快捷键覆盖：`{"<设备条目id>": "键名"}`；覆盖 `device.key`，须是游戏可识别的按键名，且不能与战斗/界面/通用动作冲突 |
| `device_layout` | 设备 HUD 面板位置：`{"x": 0~1, "y": 0~1}`；留空用默认右侧位置 |

- 改包、换包、切换启用组合、修改配置、修改快捷键后都要重启。
- MOD 管理器顶部的“组合”“草稿”“一键纯净”用于管理组合；切换/保存组合或执行一键纯净后需重启生效。
- 导入整合包不会自动改当前勾选，而是新建“导入组合 YYYY-MM-DD HH:MM:SS”命名组合。

## 常见报错

| 报错 | 常见原因 | 处理 |
| --- | --- | --- |
| `mod.json 缺少有效的作者.包名` | `id` 不符合 `作者.包名`，或用了 `official.` 前缀 | 改成 `biancao.example` 这类 id |
| `mod.json 需要 API / Schema 1 或 2，版本必须一致` | `api_version` 与 `schema_version` 不同，或填了别的值 | 同时填 `1` 或同时填 `2` |
| `条目格式错误` | JSON 不能解析、带 BOM、顶层不是对象/数组、缺 `type`/`id` | 用 UTF-8 无 BOM 保存，检查条目结构 |
| `重复或越权新增` | `add` 使用了别人的命名空间，或 id 重复 | 改用本包 `<id>:条目名` |
| `未找到目标` | `patch`/`replace` 的条目未加载或 id 写错 | 检查 id 与加载顺序 |
| `未声明依赖` | 修改或引用了未写入 `dependencies` 的包 | 在 `dependencies` 声明目标包与版本 |
| `资源缺失` | 模型、贴图、声音、预览图或 `layout` 不在包内 | 补文件并使用包内相对路径 |
| `字段无效 xxx` | 字段不在字段表，或类型/范围错误 | 对照[字段速查](ReferenceFields.md)修正 |
| `缺少 data.xxx` | 必填字段没写，或 `base` 模板无法补齐 | 补齐字段 |
| `需要权限 xxx` / `拒绝权限 xxx` | Lua 返回了未声明权限的键，或使用未授权的内置组件 | 补 `capabilities`，或移除越权返回/组件 |
| `未声明 emit` | `emit` 的事件没有在 `uses_events` 声明 | 补 `uses_events` 或去掉广播 |
| `脚本与 lua 权限必须同时声明` | `script` 与 `lua` 只声明了一个 | 两者同时出现或同时移除 |
| `地图缺少 layout` / `地图布局应为 JSON` | `map.layout` 缺失或不是 `.json` | 补齐字段并检查格式 |
| `地图资源超出预算 xxx` | 地图资源超过大小/数量限制 | 精简资源或拆分 |
| `坐标不在地图内 xxx` / `地图边长范围 50–4096 m` | 布局坐标或 `size_m` 越界 | 修正 `map.layout` |
| `主动防御需要原型 base` | `aps.base` 不在原版 APS 原型列表中 | 使用正确的原版 `core:` 原型 |
| `配置项需要 official.config_ui` | 写了 `settings`，但未启用 `official.config_ui` | 启用 `official.config_ui` 或移除 `settings` |
| `循环依赖或排序冲突` | `dependencies`、`load_before`、`load_after` 形成环，或包互相要求排在对方之前 | 检查依赖图，去掉反向约束或拆包 |
| `同步内容不可引用本地配置` | 非 LOCAL 条目引用了 `sync: false` 的配置项 | 把该配置改为 `sync: true`，或改用本地内容类型 |
| `缺少材料` | `composite.layers[].material` 拼错，或目标材料未安装/未启用/被删除 | 核对材料 id 与加载顺序，优先写完整 `core:` id |
| `装甲板超出车间尺寸` | `plate` 的宽、高或厚超过上限 | 宽 ≤7.1 m、高 ≤3.9 m、厚 ≤150 mm；超厚多层结构改用 `composite` |

### API 2 / Lua 常见报错

| 报错 | 常见原因 | 处理 |
| --- | --- | --- |
| `register 只能返回空表` | `register(ctx)` 返回了非空表 | 只 `return {}` |
| `继承模式不支持 data.xxx` | 继承弹种写了不允许的字段 | 继承弹种只保留 `base/name/mass_kg/speed_m_s/cost` |
| `需要权限 xxx` | 使用组件或返回键所需权限未在 `capabilities` 声明 | 补齐权限清单 |
| `拒绝权限 xxx` | `requires` 或返回键使用了本包未声明权限 | 同步 `capabilities` 与组件定义 |
| `未声明 emit` | 广播的事件没有在 `uses_events` 声明 | 在 `uses_events` 写入事件 id 与版本 |
| `功能脚本仅支持离线模式，请停用并重启后联机` | 包内含 Lua 脚本时尝试联机 | 联机前停用脚本包并重启 |
| `活动设备组件仅支持离线模式，请停用并重启后联机` | 设备含活动组件时尝试联机 | 联机前停用相关包并重启 |
| `安全启动已跳过脚本，原组合不变` | 启动时带了 `-- --safe-mods` 或 `safe_scripts: true` | 正常启动并重启，或检查脚本错误后再测 |

### 按顺序排查

1. **清单**：`id`、目录名、`api_version`/`schema_version`、`game_version` 是否合法。
2. **依赖与冲突**：`dependencies`、`optional_dependencies`、`incompatible`、`load_before`/`load_after` 是否满足且无环。
3. **错误列表**：打开开发者面板看 `errors` 第一条；一个错误可能让整个包不进入目录。
4. **条目**：检查 `type`、条目 `id` 命名空间、`op` 目标与字段类型。
5. **资源**：预览图、模型、贴图、声音与 `layout` 是否在包内且扩展名合法。
6. **脚本**：权限成对、全局函数、返回值键与标量表限制；用安全启动对比。
7. **存档与联机**：旧条目 id 是否改动、包是否含脚本/活动设备组件。

## 收集诊断文件

需要向他人求助时，先带 `-- --mod-report` 启动一次游戏生成 `diagnostics.json`，再把这些文件复制出来：

```powershell
$mods = Join-Path $env:APPDATA 'Godot\app_userdata\装甲造物\mods'
$out = Join-Path ([Environment]::GetFolderPath('Desktop')) 'ArmorCreationDiagnostics'
New-Item -ItemType Directory -Force -Path $out | Out-Null
Copy-Item -LiteralPath (Join-Path $mods 'diagnostics.json') -Destination $out -ErrorAction SilentlyContinue
Copy-Item -LiteralPath (Join-Path $mods 'profiles.json') -Destination $out -ErrorAction SilentlyContinue
Copy-Item -LiteralPath (Join-Path $mods 'configs') -Destination $out -Recurse -ErrorAction SilentlyContinue
```

- 分享前检查 `profiles.json`、`configs/` 与日志里是否含不想公开的内容。
- 不要为了排错手动修改 `diagnostics.json`；它会在下次启动时重写。

## 文件与包体限制

- 允许扩展名：`json`、`png`、`jpg`、`webp`、`ogg`、`wav`、`mp3`、`glb`、`gltf`；脚本只允许 `scripts/` 下的 `.lua`。
- 路径 ≤168 字符；不能含 `..`、`\`、`:`；每段不能为空、不能以 `.` 开头或结尾、不能有首尾空白；不能是 Windows 保留名（`CON/PRN/AUX/NUL/COM0-9/LPT0-9`）；不能含 `<>:"|?*` 等非法字符。
- 单文件 ≤40 MiB；单个 `.json` ≤4 MiB；整包解压合计 ≤128 MiB；zip 条目 ≤2048。
- 一次最多导入 64 个包，解压合计 ≤192 MiB。
- 所有 JSON 必须是 UTF-8 无 BOM 且可解析；Lua ≤65536 字节，UTF-8、无 NUL、无 BOM，且能被内置 Lua 编译。
- zip 不接受加密、重复路径、链接目录、非法路径或超预算条目；安装前先解压到临时目录，校验通过后才移入 `installed/<id>/`。
- `-- --mod-report` 输出的 `diagnostics.json` 是可覆盖的诊断文件，不是模组包内容。

## 按症状排查

### 模组列表里找不到包

- 目录是否在 `mods/installed/<id>/`，且目录名等于 `mod.json` 的 `id`；
- `mod.json` 是否在包根目录，不是多套了一层文件夹；
- 是否用了非法路径/扩展名导致安装被拒绝；
- 通过 MOD 管理器导入时是否完成了确认安装。

### 能看到包但无法启用/启用后消失

- `game_version` 是否满足当前版本；
- `dependencies` 是否全部安装、版本满足；
- `incompatible` 是否与其他已启用包冲突；
- 与 `load_before`/`load_after` 是否成环；
- `settings` 是否需要 `official.config_ui`。

### 能加载但游戏里找不到条目

- 检查 `errors` 第一条：该包可能因单条错误整体未进入目录；
- 条目 `id` 是否写成了其他命名空间，`add` 是否越权；
- `type` 是否拼错；
- 是否只改了 `patches/` 而目标 `add` 尚未加载；
- 是否改完没有重启。

### API 2 脚本没有反应

- `api_version`/`schema_version` 是否都为 `2`，`capabilities` 是否包含 `lua`，`script` 路径是否存在；
- 设备是否已启用、已安装到载具、重启游戏；
- 检查 `errors` 是否有脚本编译错误、`register` 返回值非空、handler 函数未定义；
- 用 `-- --safe-mods` 对比：安全启动跳过脚本是预期行为；
- 检查返回值是否使用了未声明权限的键，或类型/长度超限；
- 脚本包只能离线，联机模式不可用。

### 联机时提示 MOD 差异

- 房间要求 `id` 已安装、版本一致、无脚本包、同步配置合法；
- 同步内容哈希覆盖非本地内容、资源、脚本、`mod.json` 和同步配置；
- `sync: false` 的本地配置不参与同步；
- 按房间清单切换组合后重启，再重新核对内容指纹。

### 停用模组后存档设计报缺件

存档会记录 `mod_dependencies` 与 `mod_chain`。停用含模组设备的包后，相关设计进入“受保护草稿”：
- 重新启用对应模组可恢复；
- 或使用“移除缺件并另存”放弃缺失内容。

## 最小测试矩阵

| 场景 | 操作 |
| --- | --- |
| 全新安装 | 干净模组目录导入/复制，启用并重启 |
| 覆盖升级 | 旧版本在位时导入新版本，重启检查旧存档 |
| 启停循环 | 停用、重启、重新启用、再重启 |
| 依赖缺失 | 停用依赖包，确认报错可读且不崩 |
| 安全启动 | 带脚本包用 `-- --safe-mods`，确认脚本被跳过 |
| 配置修改 | 改 `mods/configs/<id>.json`，重启验证 |
| 联机 | 数据包可加入；脚本/活动设备包应被拒绝 |
