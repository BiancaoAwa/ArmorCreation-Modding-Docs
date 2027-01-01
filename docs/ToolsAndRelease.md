# 打包与发布

本页区分两类内容：工具和游戏的校验规则（如 `.aemod` 结构、包体限制）需要满足；目录组织、版本号选择、发布说明、检查与更新步骤只是作者流程建议，可以按项目需要调整。

## 目录组织建议

建议只把运行需要的文件放进 `mod/`；README、CHANGELOG、`dist/` 和临时文件可以留在 `mod/` 外。

```text
other.example/
├─ mod\
│  ├─ mod.json
│  ├─ content\
│  ├─ patches\        # 可选
│  ├─ scripts\        # 仅 API 2 + Lua
│  └─ 资源文件
├─ dist\
│  └─ other.example-0.1.0.aemod
├─ other.example-0.1.0-README.md
└─ other.example-0.1.0-CHANGELOG.md
```

- `mod/` 作为打包源目录；`modkit.py pack` 默认读取它。
- 修改 `mod/` 后建议重新 `check`、`pack`；不建议手动改 `.aemod` 内部文件。
- `dist/` 中可以保留当前版本产物；旧版本是否保留由作者自行决定。

## ModKit

```text
python modkit.py check   <mod_dir>
python modkit.py pack    <mod_dir> [--out dist/]
python modkit.py install <mod_dir|.aemod> [--enable]
python modkit.py new     <author.pack> [--name 名称]
```

| 命令 | 作用 |
| --- | --- |
| `check` | 静态校验字段、资源、版本规则与引用 |
| `pack` | 把 `mod/` 打包为 `.aemod`；用 `--out` 指定输出目录 |
| `install` | 把目录或 `.aemod` 安装到本机模组目录；`--enable` 同时加入启用列表 |
| `new` | 生成一个空模组目录骨架 |

注意：

- ModKit 内置的静态规则版本以 `--help` 输出为准；建议发布前对照目标游戏版本的接口文档与游戏内实际校验。
- 静态校验通过不代表 Lua 运行期一定无错；建议在游戏里启用并重启测试 API 2 脚本。
- 不建议为通过旧版 ModKit 而删掉新版游戏允许的字段；先核对工具规则版本。

## 单包 .aemod

`.aemod` 是 zip 包，zip 根目录直接包含：

```text
mod.json
content\*.json
patches\*.json       # 可选
scripts\Main.lua     # 仅 API 2 + Lua；只允许 manifest.script 指定的这一份
Preview.png 等资源
```

不能把 `mod/` 目录本身作为 zip 顶层再套一层；`mod.json` 必须在 zip 根目录。打包命令：

```text
python modkit.py check other.example\mod
python modkit.py pack  other.example\mod --out other.example\dist
```

产物：`other.example\dist\other.example-0.1.0.aemod`。

## 包体与文件规则

以下限制同时适用于 `.aemod`、`.aemodpack` 内的文件及导入校验：

- 允许扩展名：`json`、`png`、`jpg`、`webp`、`ogg`、`wav`、`mp3`、`glb`、`gltf`；脚本只允许 `manifest.script` 指定的那一份 `scripts/.../*.lua`，包内其他 `.lua` 会报“未授权或过大的 Lua 脚本”。
- 路径 ≤168 字符；不能含 `..`、`\`、`:`、非法文件名字符或 Windows 保留名（`CON/PRN/AUX/NUL/COM0-9/LPT0-9`）；每段不能为空、不能以 `.` 开头或结尾、不能有首尾空白。
- 单文件 ≤40 MiB；单个 `.json` ≤4 MiB；整包解压合计 ≤128 MiB；zip 条目 ≤2048；0 字节文件会被拒绝（“文件损坏”）。
- 一次最多导入 64 个包，解压合计 ≤192 MiB。
- 所有 JSON 必须 UTF-8 无 BOM 且可解析；Lua 必须 UTF-8、无 NUL、无 BOM，≤65536 字节，且能被内置 Lua 编译。
- zip 不接受加密、重复路径、链接目录、非法路径或超预算条目。
- 安装前先解压到 `mods/stage-*` 临时目录，校验通过后才移入 `installed/<id>/`。

## 整合包 .aemodpack

整合包 zip 根目录包含：

```text
bundle.json
other.example.aemod
...
```

`bundle.json`：

```json
{
  "format": 1,
  "packages": [
    { "id": "other.example", "version": "0.1.0" }
  ]
}
```

规则：

- `packages` ≤128 个；子包/条目最多 64 个（含 `bundle.json` 的文件条目 ≤65）。
- 随包提供的子包文件名必须等于清单中的 `id`，版本必须与 `bundle.json` 一致且不能重复；清单中列出但未随包附带、或本机版本不同的包只在预检提示“缺少/版本不同”，不阻止其余包安装。
- 官方内置包和 `redistribute != true` 的包只写进清单，不打包。
- 导出时所有子包 `.aemod` 合计 ≤40 MiB。
- 导出按当前保存的组合（自动补全依赖）生成；组合为空或依赖有错会拒绝。

导出与导入步骤：

1. 游戏 **MOD 管理器 → 组合 → 导出当前整合包**。
2. 导入时选择 `.aemod`、`.aemodpack`、`.zip` 或 `.aemod.1`。
3. 预检：不改安装目录。
4. 确认安装；更新时旧版本会移到 `mods/previous/<id>` 备份，安装事务写入 `mods/pending-install.json`；正在运行的包需先停用并重启后更新。安装过程崩溃时，下次启动会自动恢复（恢复旧版或清除未完成的新装）。
5. 安装后**不会自动勾选启用**。单个 `.aemod` 保持当前勾选；`.aemodpack` 会在 `profiles.json.profiles` 追加“导入组合 <时间>”命名组合，需要到组合页手动切换并重启。

## 版本规则

- `version` 使用 `x.y.z`，每段 1~6 位数字；各模组独立管理，不设系列总版本号。
- 功能新增升中位或高位、修复升末位由作者按自身节奏决定；建议同一版本号对应同一包内容。
- `game_version` 建议只写最低兼容下界，例如 `>=0.71.0`，不写上界；游戏本身按 semver 规则匹配，不强制禁止上界。
- 只改数据、不依赖 API 2 时保持 `api_version=1`、`schema_version=1`；引入脚本、设备、发射架或独立弹种时改为 API 2。
- 修改了其他模组依赖的条目或接口时，建议同步提升被依赖包的版本要求。

### 版本位选择参考

游戏只强制 `x.y.z` 三段数字格式，下面是对作者的建议口径，不是游戏规则：

| 变更类型 | 建议变更位 | 例子 |
| --- | --- | --- |
| 只修文档、拼写、资源小问题，不改变字段与数值语义 | 末位 `z` | `0.2.1 → 0.2.2` |
| 新增条目、资源、配置项，旧 id 与旧存档仍兼容 | 中位 `y` | `0.2.2 → 0.3.0` |
| 删除或重命名 id、改变既有字段语义、必需依赖变化 | 高位 `x` 或至少升中位并写明迁移 | `0.3.0 → 1.0.0` |
| 从纯数据升级为含脚本/API 2 专属条目 | 至少升中位并注明仅离线 | `0.3.0 → 0.4.0` |
| 只解决依赖包版本下界 | 按实际内容变更升位，并同步 `dependencies` | `"other.armor": ">=0.2.1"` |

新版本能否读取旧存档需要实机测试；建议发布前至少用旧存档验证新增条目不会替换旧 id。

## 发布说明模板

以下为可选的写法建议，不是游戏或打包器的强制要求。`<id>-<version>-README.md` 可以只保留玩家需要的信息：

```markdown
# <模组名称>（<id>）

- 版本：`<version>`
- 作者：<作者>
- 许可：<许可>
- 适用游戏：`<game_version>`
- 安装：MOD 管理器 → 导入 `<id>-<version>.aemod` → 启用 → 重启

## 内容

- 用一句话说明新增或修改的内容

## 配置项

- 列出需要玩家调整的配置键、范围与默认值；没有配置项则删掉本节
```

`<id>-<version>-CHANGELOG.md` 建议使用统一格式：

```markdown
# 更新日志

## <version>

- **新增** 新增的条目或资源
- **调整** 数值、字段或依赖变化
- **修复** 已修复的问题
- **迁移** 删除或重命名 id 时的替代项
```

README 建议面向玩家，不写内部过程、设计依据、资料来源或内部路径；CHANGELOG 可以只写玩家能感知的变化与迁移说明。

## 发布后更新建议流程

以下步骤只是参考，可按自己的发布节奏取舍：

1. 更新 `mod.json` 的 `version`，同步修改 `mod/` 外的 README 与 CHANGELOG。
2. 重新运行 `check`、`pack`，确认 `dist/` 产物文件名与版本号一致。
3. 在旧版本已安装的环境中导入新包，验证覆盖升级、旧存档与启停循环。
4. 推送发布仓库的 `.aemod`、README、CHANGELOG 与 `mod/` 源码。
5. 更新发布仓库根 README 的版本列表与下载文件名；可以保留仍可用的旧链接与旧产物。
6. 在干净环境按 README 安装一次，确认不依赖本机残留配置或缓存。

## 发布仓库结构建议

模组发布仓库可以按模组 id 分目录，如下只是结构示例：

```text
ArmorCreation-Mods/
├─ README.md
└─ mods\
   ├─ other.armor\
   │  ├─ other.armor-0.2.1.aemod
   │  ├─ other.armor-0.2.1-README.md
   │  ├─ other.armor-0.2.1-CHANGELOG.md
   │  ├─ LICENSE
   │  └─ mod\                 # 源码
   └─ other.example\
      └─ ...
```

README / CHANGELOG 写法建议：

- README 面向玩家时可以写版本、作者、许可、适用游戏、安装包文件名、内容概览、参数读法；内部过程、设计依据、资料来源或内部路径可留在维护笔记中。
- CHANGELOG 可以按版本列出改动，条目采用 `- **类型** 内容` 格式只是便于阅读的建议。
- 版本号、下载链接、依赖版本和模组列表可以同步更新；删除旧版产物时确认 README 不再指向旧文件。

## 发布前自检建议

以下为建议自检项，不是游戏强制流程；可按模组类型增删：

1. `mod.json`：`id`、`version`、`api_version`、`schema_version`、`game_version` 正确，id 与目录名一致。
2. 内容：所有新增条目 id 属于本包命名空间；跨包引用已写入 `dependencies`。
3. 字段：对照[字段速查](ReferenceFields.md)检查类型、范围、默认值。
4. 资源：模型、贴图、声音、预览图、`layout` 路径与文件都存在且安全。
5. 校验：`modkit.py check` 通过。
6. 打包：`modkit.py pack` 生成 `.aemod`，确认 zip 根目录直接是 `mod.json`。
7. 实装：干净环境导入、启用、重启；检查开发者面板 `errors`（带 Lua 的包再核对 `stats`）。
8. 回归：升级覆盖旧版、停用再启用、切换组合、读取旧存档。
9. API 2：额外测试安全启动与离线限制；不应在联机模式声明可用。
10. 文档：README 与 CHANGELOG 已同步版本，发布仓库链接有效。
