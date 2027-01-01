# 调试与常见错误

## 诊断入口

- **MOD 管理器 → 开发者**：查看 `errors`、`stats`、diagnostics、history、sync 和完整 `core:` id 列表。
- 启动参数 `-- --mod-report`：在 `mods/` 下写出 `diagnostics.json`，包含 `active/errors/safe/scripts/kinds/stats`。
- 启动参数 `-- --safe-mods`：安全启动，跳过第三方脚本；也可在 `profiles.json` 写 `"safe_scripts": true`。
- 改包、换包、切换启用组合、修改配置后都要完全退出并重启游戏。

`profiles.json` 常用键：

| 键 | 说明 |
| --- | --- |
| `enabled` | 启用的模组 id 数组，顺序即加载顺序 |
| `safe_scripts` | `true` 时跳过第三方脚本 |
| `profiles` | 命名组合：`{"组合名": ["id", ...]}` |
| `bindings` | 设备快捷键覆盖：`{"<设备条目id>": "键名"}` |
| `device_layout` | 设备 HUD 面板位置：`{"x": 0~1, "y": 0~1}` |

## 常见报错

| 报错 | 常见原因 | 处理 |
| --- | --- | --- |
| `mod.json 缺少有效的作者.包名` | `id` 不符合 `作者.包名`，或用了 `official.` 前缀 | 改成 `biancao.example` 这类 id |
| `mod.json 需要 API / Schema 1 或 2，版本必须一致` | `api_version` 与 `schema_version` 不同，或填了别的值 | 同时填 `1` 或同时填 `2` |
| `条目格式错误` | JSON 不能解析、BOM、顶层不是对象/数组、缺 `type`/`id` | 用 UTF-8 无 BOM 保存，检查条目结构 |
| `重复或越权新增` | `add` 使用了别人的命名空间，或 id 重复 | 改用本包 `<id>:条目名` |
| `未找到目标` | `patch`/`replace` 的条目未加载或 id 写错 | 检查 id 与加载顺序 |
| `未声明依赖` | 修改了未写入 `dependencies` 的包 | 在 `dependencies` 声明目标包与版本 |
| `资源缺失` | 模型、贴图、声音、预览图或 `layout` 不在包内 | 补文件并使用包内相对路径 |
| `字段无效 xxx` | 字段不在 `fields.json`，或类型/范围错误 | 对照[字段速查](reference-fields.md)修正 |
| `缺少 data.xxx` | 必填字段没写，或 `base` 模板无法补齐 | 补齐字段 |
| `需要权限 xxx` / `拒绝权限 xxx` / `未声明 emit` | Lua 声明或使用的能力不足 | 补 `capabilities`、`uses_events` 或去掉越权返回 |
| `脚本与 lua 权限必须同时声明` | `script` 与 `lua` 只声明了一个 | 两者同时出现或同时移除 |
| `地图缺少 layout` / `地图布局应为 JSON` | `map.layout` 缺失或不是 `.json` | 补齐字段并检查格式 |
| `坐标不在地图内 xxx` / `地图边长范围 50–4096 m` | 布局坐标或 `size_m` 越界 | 修正 `map.layout` |
| `主动防御需要原型 base` | `aps.base` 不在 `APS.PARTS` | 使用正确的原版 `core:` 原型 |

## 文件与包体限制

- 允许扩展名：`json`、`png`、`jpg`、`webp`、`ogg`、`wav`、`mp3`、`glb`、`gltf`；脚本只允许 `scripts/` 下的 `.lua`。
- 路径 ≤168 字符；不能含 `..`、`\`、`:`；每段不能为空、不能以 `.` 开头或结尾、不能有首尾空白；不能是 Windows 保留名（`CON/PRN/AUX/NUL/COM0-9/LPT0-9`）；不能含 `<>:"|?*` 等非法字符。
- 单文件 ≤40 MiB；单个 `.json` ≤4 MiB；整包解压合计 ≤128 MiB；zip 条目 ≤2048；一次最多导入 64 个包，解压合计 ≤192 MiB。
- 所有 JSON 必须是 UTF-8 无 BOM 且可解析；Lua ≤65536 字节，UTF-8、无 NUL、无 BOM，且能被内置 Lua 编译。
- zip 不接受加密、重复路径、链接目录、非法路径或超预算条目；安装前先解压到 `mods/stage-*`，校验通过后才移入 `installed/<id>/`。

## 排查顺序

1. 看开发者面板 `errors` 第一条：后续错误常由前面的加载失败连锁导致。
2. 确认包已启用、目录名等于 `id`、已重启。
3. 检查 `game_version` 是否满足当前版本。
4. 检查依赖是否已安装并启用，`dependencies` 是否写全。
5. API 2 脚本问题用 `-- --safe-mods` 判断是否为脚本导致。
6. 检查是否改动过 `core:` 条目导致其他派生条目异常。

存档会记录 `mod_dependencies` 与 `mod_chain`。停用含模组设备的包后，相关设计会进入“受保护草稿”，重新启用可恢复；也可以“移除缺件并另存”。
