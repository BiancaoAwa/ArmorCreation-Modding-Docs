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
| `scripts` | 已成功注册脚本的包 id 列表 |
| `kinds` | 已加载的条目类型名列表 |
| `stats` | 各包脚本运行统计（只有带 Lua 的包会出现；字段 `calls`、`usec`、`peak_bytes`、`faults`、`limits`、`logs`） |

`profiles.json` 的字段与生效时机见[加载、安装与生命周期](LoadOrderAndLifecycle.md)。

## 常见报错

| 报错 | 常见原因 | 处理 |
| --- | --- | --- |
| `mod.json 缺少有效的作者.包名` | `id` 不符合 `作者.包名`，或用了 `official.` 前缀 | 改成 `example.pack` 这类 id |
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
| `缺少材料` | `composite.layers[].material` 拼错、漏写 `core:` 或写成无前缀核心 id，或目标材料未加载/被启用顺序排除/被移除 | 核对材料 id 与加载顺序，必须写 `core:` 或完整模组材料 id |
| `装甲板超出车间尺寸` | `plate` 的宽、高或厚超过上限 | 宽 ≤7.1 m、高 ≤3.9 m、厚 ≤150 mm；超厚多层结构改用 `composite` |
| `未授权或过大的 Lua 脚本` | `scripts/` 下存在 `manifest.script` 之外的 `.lua`，或脚本超过 64 KiB | 每个包只保留 `manifest.script` 指定的那一份脚本，并压到 ≤65536 字节 |
| `缺少前置模组 xxx` / `前置版本不符 xxx` | 前置未安装/未启用，或版本不满足规则 | 安装并启用前置，核对版本规则 |
| `前置声明错误 xxx` | API 2 依赖 id/版本规则非法，或依赖了本包自身 | 改为合法依赖 id 与版本规则，移除自依赖 |

### API 2 / Lua 常见报错

| 报错 | 常见原因 | 处理 |
| --- | --- | --- |
| `register 只能返回空表` | `register(ctx)` 返回了非空表 | 只 `return {}` |
| `继承模式不支持 data.xxx` | 继承弹种写了不允许的字段 | 继承弹种只保留 `base/name/mass_kg/speed_m_s/cost` |
| `需要权限 xxx` | 使用组件或返回键所需权限未在 `capabilities` 声明 | 补齐权限清单 |
| `拒绝权限 xxx` | 运行时可用权限是脚本提供方包与宿主设备包 `capabilities` 的交集；返回键或组件所需权限不在交集内 | 在提供方包与宿主设备包同步补齐 `capabilities` 与组件 `requires` |
| `未声明 emit` | 广播的事件没有在 `uses_events` 声明 | 在 `uses_events` 写入事件 id 与版本 |
| `功能脚本仅支持离线模式，请停用并重启后联机` | 包内含 Lua 脚本时尝试联机 | 联机前停用脚本包并重启 |
| `活动设备组件仅支持离线模式，请停用并重启后联机` | 设备含活动组件时尝试联机 | 联机前停用相关包并重启 |
| `安全启动已跳过脚本，原组合不变` | 启动时带了 `-- --safe-mods`、`safe_scripts: true`，或上次启动未完整结束残留 `mods/starting.json` 触发保护模式 | 正常启动并重启，或检查脚本错误后再测 |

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

扩展名、路径、文件大小、编码与导入包体限制见[打包格式与包体规则](PackagingRules.md)。`-- --mod-report` 输出的 `diagnostics.json` 是可覆盖的诊断文件，不是模组包内容。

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

### 导入蓝图时提示缺少 MOD 或所需资产

导入 `.aev`、设计码或蓝图图片时，游戏会检查设计格式、模组依赖与资产清单：
- 提示 `缺少 MOD · ...`：接收方未安装、未启用兼容版本的引用模组；安装并启用并重启后，可在 MOD 管理器草稿中恢复到仓库，或重新导入原始文件；
- 提示 `当前游戏缺少所需资产 · ...`：引用的涂装、行走、悬挂、部件、乘员语音等不存在，核对游戏与模组版本；
- 提示设计格式或字段过新：导出蓝图用了更新版本的游戏，先用能读取它的版本导出或更新游戏。

完整格式、体积限制与报错表见[车辆蓝图与设计码](BlueprintSharing.md)。

## 测试建议

以下测试项只是建议，可按模组类型增减：

| 场景 | 操作 |
| --- | --- |
| 全新安装 | 干净模组目录导入/复制，启用并重启 |
| 覆盖升级 | 旧版本在位时导入新版本，重启检查旧存档 |
| 启停循环 | 停用、重启、重新启用、再重启 |
| 依赖缺失 | 停用依赖包，确认报错可读且不崩 |
| 安全启动 | 带脚本包用 `-- --safe-mods`，确认脚本被跳过 |
| 配置修改 | 改 `mods/configs/<id>.json`，重启验证 |
| 联机 | 数据包可加入；脚本/活动设备包应被拒绝 |
