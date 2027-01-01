# 加载、安装与生命周期

从启动、导入到升级、存档保护的流程。

## 一、启动加载

- 读取 `mods/profiles.json` 的 `enabled` 列表，顺序为初始加载顺序。
- 官方内置包 `official.base_lib`、`official.config_ui`、`official.compat_pack` 是游戏自带的，不占 `installed`。
- 读取 `installed/<id>/mod.json`，校验清单字段、`game_version`、API/schema 成对关系。
- 解析 `dependencies`、`optional_dependencies`、`load_before`、`load_after`、`incompatible`，计算最终顺序；成环报“循环依赖或排序冲突”。
- 递归扫描每个包的 `content/**/*.json` 与 `patches/**/*.json`，按路径排序；每个文件支持单对象或数组。
- 逐条执行 `add/patch/replace/remove`，并做字段、资源、引用与命名空间校验。
- 对 API 2 包检查 `capabilities`/`script` 成对关系，编译 Lua，调用 `register(ctx)`。
- 校验通过的包进入游戏；失败错误在 **MOD 管理器 → 开发者** 的 `errors` 中查看。

`-- --mod-report` 会在 `mods/diagnostics.json` 写出 `active/errors/safe/scripts/kinds/stats`；`-- --safe-mods` 或 `"safe_scripts": true` 跳过第三方脚本。

### 加载顺序示例

假设 `profiles.json` 的 `enabled` 为：

```json
["official.base_lib", "official.config_ui", "example.patch", "other.armor"]
```

其中 `example.patch` 的 `dependencies` 声明了 `"other.armor": ">=0.2.1"`，`other.armor` 的 `load_after` 声明了 `"official.base_lib"`。最终顺序会保证依赖与约束同时满足，例如：

1. `official.base_lib`
2. `official.config_ui`
3. `other.armor`
4. `example.patch`

因此 `example.patch` 可以修改 `other.armor` 的条目；如果把 `example.patch` 的依赖改到 `optional_dependencies`，它会失去修改权限并报“未声明依赖”。如果 A 依赖 B（要求 B 先加载），同时 A 又写 `load_before: ["B"]`（要求 A 先加载），就形成环并报“循环依赖或排序冲突”。

## 二、配置与启用状态

- 启用状态只记录在 `profiles.json`；包导入后不会自动启用。
- 修改 `profiles.json`、切换命名组合、修改 `settings` 配置值、修改快捷键，都需要重启后生效。
- 配置当前值在 `mods/configs/<id>.json`，与 `mod.json` 中的 `settings` 声明分离。
- `settings` 需要 `official.config_ui` 启用；非 LOCAL 内容不能引用 `sync: false` 的本地配置。

## 三、安装、升级与恢复

### 导入/安装流程

1. 选择 `.aemod`、`.aemodpack`、`.zip` 或 `.aemod.1`。
2. 预检：不修改安装目录，先校验包体限制、路径、JSON、依赖与版本。
3. 确认安装：先解压到 `mods/stage-*` 临时目录，校验通过后移入 `installed/<id>/`。
4. 旧版本会备份；安装事务写入 `pending-install.json`。
5. 如果安装过程崩溃，下次启动会自动恢复未完成事务。
6. 安装完成后不会自动勾选启用；需要到 MOD 管理器启用并重启。

### 升级注意

- 同一 `id` 的新版本覆盖安装，旧版本备份用于回滚。
- 旧存档记录 `mod_dependencies` 与 `mod_chain`；升级时不要改已有条目的 `id`。
- 若新版本引用新依赖或更高版本的依赖，同步更新 `dependencies` 的版本下界。
- 升级后检查 **开发者 → errors/stats**，并在旧存档载具上确认模组条目仍可读取。

### 升级变更的影响

| 变更 | 对旧存档 / 旧引用的影响 | 建议 |
| --- | --- | --- |
| 新增条目 | 通常安全，旧内容不受影响 | 新内容使用新 id |
| 调整现有条目的数值字段 | 旧存档通常仍可读取，但属性表现会变化 | 记录到 CHANGELOG，必要时在更新说明中提醒 |
| 新增字段 | 通常安全；引用方需目标版本满足 | 同步提升 `dependencies` 下界 |
| 删除或重命名条目 id | 旧存档与其他模组的引用可能缺件 | 发布后避免；必须废弃时先保留旧 id 一个版本 |
| 改变条目 `type` 或 `base` | 旧引用可能失效或行为突变 | 视为破坏性变更，优先新增条目替代 |
| 把 API 1 包改为 API 2 | 只是纯数据且未加脚本/活动组件时仍可联机 | 同时把 `api_version` 与 `schema_version` 改为 `2`，检查权限字段 |

### 离线包体规则

- 允许扩展名：`json`、`png`、`jpg`、`webp`、`ogg`、`wav`、`mp3`、`glb`、`gltf`；脚本仅 `scripts/*.lua`。
- 路径 ≤168 字符；禁止 `..`、`\`、`:`、Windows 保留名、非法字符；不允许重复路径、链接目录、加密 zip。
- 单文件 ≤40 MiB；JSON ≤4 MiB；整包解压 ≤128 MiB；zip 条目 ≤2048；一次最多导入 64 个包，合计解压 ≤192 MiB。
- 所有 JSON 必须 UTF-8 无 BOM；Lua 必须 UTF-8、无 BOM、无 NUL，≤65536 字节。

## 四、组合与整合包

`profiles.json` 的 `profiles` 保存命名组合，每个组合只记录启用的模组 id 列表。

- 切换组合或“一键纯净”后需要重启生效。
- 导出当前整合包时，按当前保存的组合并补全依赖生成；组合为空或依赖有错会拒绝。
- 导出包格式：

```json
{
  "format": 1,
  "packages": [
    { "id": "example.pack", "version": "0.1.0" }
  ]
}
```

- 子包文件名必须等于 `id`，版本必须与 `bundle.json` 一致；官方内置包与 `redistribute != true` 的包只写进清单，不打包。
- `.aemodpack` 导入后会追加“导入组合 YYYY-MM-DD HH:MM:SS”命名组合，不自动切换当前勾选。
- 导入 `.aemod` 不改变当前启用的组合状态。

## 五、存档与缺件保护

- 存档记录 `mod_dependencies` 与 `mod_chain`，用于恢复模组依赖链。
- 停用含模组设备的包后，相关载具设计进入“受保护草稿”。
- 重新启用对应包可恢复设计；也可以选择“移除缺件并另存”。
- 游戏自动生成的 `mods/drafts/` 是缺件草稿目录，不是模组包的一部分，不要把 `drafts/` 打进 `.aemod`。
- 删除、重命名或替换条目 `id` 会导致旧存档引用失效，发布后避免破坏性改动。

## 六、Lua 与设备的生命周期

1. 加载时编译脚本并调用一次 `register(ctx)`；必须返回空表。
2. 设备就绪时依次触发 `create` → `install` → `restore` → `battle_start`。
3. 运行期间按设备 `period_s` 调度 `tick`；在线状态变化触发 `enable`/`disable`。
4. 玩家按下按键/HUD 按钮触发 `input`：先切换 `enabled`，再计算在线状态并触发 `input`。
5. 健康值变化触发 `damage`、`repair`；健康值 ≤0.05 触发 `failure`。
6. 销毁时触发 `battle_end`、`remove`。
7. `persist` 权限的脚本可返回 `save` 标量表；需要玩家操控过该设备后，退出时才写入 `mods/storage/<owner>/<hash>.json`。
8. 安全启动会跳过第三方脚本，脚本包加载失败并记录原因；含脚本或活动设备组件的包只能离线。

## 七、联机切换

1. 进入房间时，客户端与房间交换模组清单 `[id, version, 同步内容哈希, 同步配置]`（≤256 项）。
2. 校验 `id` 已安装、版本一致、无脚本包、同步配置合法。
3. 通过后用房间清单切换本机已启用组合，写入 `profiles.json`，并提示“已切换已安装组合，重启后重新核对内容指纹”。
4. 同步内容哈希覆盖非本地内容、资源、脚本、`mod.json` 与同步配置；本地配置（`sync: false`）不参与同步。
5. 重启后重新核对内容指纹；带脚本的包不满足联机条件。

## 八、启动问题定位

| 阶段 | 症状 | 先检查 |
| --- | --- | --- |
| 清单校验 | 包在列表里但不可启用 | `id`、`api_version`/`schema_version`、`game_version` |
| 依赖解析 | 报“循环依赖或排序冲突”或依赖缺失 | `dependencies`、`load_before`、`load_after` |
| 内容加载 | 包已启用但条目不存在 | `errors` 第一条、`content/patches` 路径、命名空间 |
| 资源校验 | 报“资源缺失” | `preview`、模型、贴图、声音、`layout` 文件 |
| 脚本加载 | API 2 设备无反应 | `lua` 权限、`script`、`register` 返回、`handler` 函数 |
| 运行时 | 设备中途停止 | 返回键权限、值类型/长度、标量表限制、每帧预算 |
| 存档 | 受保护草稿或缺件 | 依赖链、条目 id 是否改动、重新启用对应包 |
