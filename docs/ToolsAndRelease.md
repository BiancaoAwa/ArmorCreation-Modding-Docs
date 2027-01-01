# 打包与发布

## 目录约定

只把运行需要的文件放进 `mod/`；README、CHANGELOG、`dist/` 和临时文件留在 `mod/` 外。

```text
awa.example/
├─ mod\
│  ├─ mod.json
│  ├─ content\
│  ├─ patches\        # 可选
│  ├─ scripts\        # 仅 API 2 + Lua
│  └─ 资源文件
├─ dist\
│  └─ awa.example-0.1.0.aemod
├─ awa.example-0.1.0-README.md
└─ awa.example-0.1.0-CHANGELOG.md
```

- `mod/` 是唯一打包源。
- 修改 `mod/` 后重新 `check`、`pack`；不要手动改 `.aemod` 内部文件。
- `dist/` 中保留当前版本产物；旧版本是否保留由发布策略决定。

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

- ModKit 内置的静态规则版本以 `--help` 输出为准；发布前对照目标游戏版本的接口文档与游戏内实际校验。
- 静态校验通过不代表 Lua 运行期一定无错；API 2 脚本必须在游戏里启用并重启测试。
- 不要为通过旧版 ModKit 而删掉新版游戏允许的字段；先核对工具规则版本。

## 单包 .aemod

`.aemod` 是 zip 包，zip 根目录直接包含：

```text
mod.json
content\*.json
patches\*.json       # 可选
scripts\*.lua        # 仅 API 2 + Lua
Preview.png 等资源
```

不能把 `mod/` 目录本身作为 zip 顶层再套一层；`mod.json` 必须在 zip 根目录。打包命令：

```text
python modkit.py check awa.example\mod
python modkit.py pack  awa.example\mod --out awa.example\dist
```

产物：`awa.example\dist\awa.example-0.1.0.aemod`。

包体限制同样适用于 `.aemod`：

- 允许扩展名：`json`、`png`、`jpg`、`webp`、`ogg`、`wav`、`mp3`、`glb`、`gltf`；脚本仅 `scripts/` 下 `.lua`。
- 路径 ≤168 字符；不能含 `..`、`\`、`:`、非法文件名字符或 Windows 保留名。
- 单文件 ≤40 MiB；单个 `.json` ≤4 MiB；整包解压合计 ≤128 MiB；zip 条目 ≤2048。
- 所有 JSON 必须 UTF-8 无 BOM 且可解析；Lua ≤65536 字节、UTF-8、无 NUL、无 BOM。

## 整合包 .aemodpack

整合包 zip 根目录包含：

```text
bundle.json
awa.example.aemod
...
```

`bundle.json`：

```json
{
  "format": 1,
  "packages": [
    { "id": "awa.example", "version": "0.1.0" }
  ]
}
```

规则：

- `packages` ≤128 个；子包/条目最多 64 个。
- 子包文件名必须等于其 `id`，版本必须与清单一致，不能重复。
- 官方内置包和 `redistribute != true` 的包只写进清单，不打包。
- 导出时所有子包 `.aemod` 合计 ≤40 MiB。
- 导出按当前保存的组合（自动补全依赖）生成；组合为空或依赖有错会拒绝。

导出与导入流程：

1. 游戏 **MOD 管理器 → 组合 → 导出当前整合包**。
2. 导入时选择 `.aemod`、`.aemodpack`、`.zip` 或 `.aemod.1`。
3. 预检：不改安装目录。
4. 确认安装；旧版本会备份，安装过程崩溃时，下次启动会自动恢复。
5. 安装后**不会自动勾选启用**。单个 `.aemod` 保持当前勾选；`.aemodpack` 会在 `profiles.json.profiles` 追加“导入组合 <时间>”命名组合，需要到组合页手动切换并重启。

## 版本规则

- `version` 使用 `x.y.z`，每段 1~6 位数字；各模组独立管理，不设系列总版本号。
- 功能新增升中位或高位、修复升末位由作者按自身节奏决定；同一版本号不要对应不同包内容。
- `game_version` 只写最低兼容下界，例如 `>=0.71.0`，不写上界。
- 只改数据、不依赖 API 2 时保持 `api_version=1`、`schema_version=1`；引入脚本、设备、发射架或独立弹种时改为 API 2。
- 修改了其他模组依赖的条目或接口时，同步提升被依赖包的版本要求。

### 版本位选择参考

游戏只强制 `x.y.z` 三段数字格式，下面是对作者的建议口径，不是游戏规则：

| 变更类型 | 建议变更位 | 例子 |
| --- | --- | --- |
| 只修文档、拼写、资源小问题，不改变字段与数值语义 | 末位 `z` | `0.2.1 → 0.2.2` |
| 新增条目、资源、配置项，旧 id 与旧存档仍兼容 | 中位 `y` | `0.2.2 → 0.3.0` |
| 删除或重命名 id、改变既有字段语义、必需依赖变化 | 高位 `x` 或至少升中位并写明迁移 | `0.3.0 → 1.0.0` |
| 从纯数据升级为含脚本/API 2 专属条目 | 至少升中位并注明仅离线 | `0.3.0 → 0.4.0` |
| 只解决依赖包版本下界 | 按实际内容变更升位，并同步 `dependencies` | `"awa.armor": ">=0.2.1"` |

新版本能否读取旧存档需要实机测试；发布前至少用旧存档验证新增条目不会替换旧 id。

## 发布说明模板

`<id>-<version>-README.md` 建议只保留玩家需要的信息：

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

README 面向玩家，不写内部过程、设计依据、资料来源或内部路径；CHANGELOG 只写玩家能感知的变化与迁移说明。

## 发布后更新流程

1. 更新 `mod.json` 的 `version`，同步修改 `mod/` 外的 README 与 CHANGELOG。
2. 重新运行 `check`、`pack`，确认 `dist/` 产物文件名与版本号一致。
3. 在旧版本已安装的环境中导入新包，验证覆盖升级、旧存档与启停循环。
4. 推送发布仓库的 `.aemod`、README、CHANGELOG 与 `mod/` 源码。
5. 更新发布仓库根 README 的版本列表与下载文件名；旧链接仍有效时不要删除旧产物。
6. 在干净环境按 README 安装一次，确认不依赖本机残留配置或缓存。

## 发布仓库结构

模组发布仓库建议按模组 id 分目录：

```text
ArmorCreation-Mods/
├─ README.md
└─ mods\
   ├─ awa.armor\
   │  ├─ awa.armor-0.2.1.aemod
   │  ├─ awa.armor-0.2.1-README.md
   │  ├─ awa.armor-0.2.1-CHANGELOG.md
   │  ├─ LICENSE
   │  └─ mod\                 # 源码
   └─ awa.example\
      └─ ...
```

README / CHANGELOG 约定：

- README 面向玩家：写版本、作者、许可、适用游戏、安装包文件名、内容概览、参数读法；不写内部过程、设计依据、资料来源或内部路径。
- CHANGELOG 按版本列出改动，条目使用 `- **类型** 内容` 格式。
- 版本号、下载链接、依赖版本和模组列表同步更新；删除旧版产物时确认 README 不再指向旧文件。

## 发布前检查清单

1. `mod.json`：`id`、`version`、`api_version`、`schema_version`、`game_version` 正确，id 与目录名一致。
2. 内容：所有新增条目 id 属于本包命名空间；跨包引用已写入 `dependencies`。
3. 字段：对照[字段速查](ReferenceFields.md)检查类型、范围、默认值。
4. 资源：模型、贴图、声音、预览图、`layout` 路径与文件都存在且安全。
5. 校验：`modkit.py check` 通过。
6. 打包：`modkit.py pack` 生成 `.aemod`，确认 zip 根目录直接是 `mod.json`。
7. 实装：干净环境导入、启用、重启；检查开发者面板 `errors`、`stats`。
8. 回归：升级覆盖旧版、停用再启用、切换组合、读取旧存档。
9. API 2：额外测试安全启动与离线限制；不应在联机模式声明可用。
10. 文档：README 与 CHANGELOG 已同步版本，发布仓库链接有效。
