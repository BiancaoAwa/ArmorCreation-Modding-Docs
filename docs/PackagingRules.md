# 打包格式与包体规则

本页收录 ModKit 工具接口与《装甲工程师》（ArmorCreation，简称 AC）打包、导入的**客观规则**，版本基线 `0.80.0`。目录组织、版本位选择、发布说明模板与发布步骤等作者建议见[发布流程与模板](ReleaseWorkflow.md)。

## ModKit 工具接口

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

规则与限制：

- ModKit 是静态校验工具，内置规则版本以 `--help` 输出为准；静态校验通过不代表 Lua 运行期一定无错，实际加载以游戏内校验为准。
- `check` 与 `pack` 针对包含 `mod.json` 的模组源目录（通常为 `mod/`）；`pack` 生成的 zip 顶层不能多套一层 `mod/`。
- 发布与自检的操作步骤属于建议，见[发布流程与模板](ReleaseWorkflow.md)。

## 单包 `.aemod`

`.aemod` 是 zip 包，zip 根目录直接包含：

```text
mod.json
content\*.json
patches\*.json       # 可选
scripts\Main.lua     # 仅 API 2 + Lua；只允许 manifest.script 指定的这一份
Preview.png 等资源
```

- `mod.json` 必须在 zip 根目录，不能把 `mod/` 目录本身作为 zip 顶层再套一层。
- 脚本只允许 `mod.json` 中 `manifest.script` 指定的那一份 `scripts/.../*.lua`；包内其他 `.lua` 会报“未授权或过大的 Lua 脚本”。
- 打包命令示例：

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

## 整合包 `.aemodpack`

整合包 zip 根目录包含：

```text
bundle.json
other.example.aemod
...
```

`bundle.json` 结构：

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

导入行为（游戏客观行为）：

- 导入入口接受 `.aemod`、`.aemodpack`、`.zip` 或 `.aemod.1`；预检阶段不改安装目录。
- 确认安装后，旧版本会移到 `mods/previous/<id>` 备份；安装事务写入 `mods/pending-install.json`；正在运行的包需先停用并重启后更新。
- 安装过程崩溃时，下次启动会自动恢复（恢复旧版或清除未完成的新装）。
- 安装后**不会自动勾选启用**。单个 `.aemod` 保持当前勾选；`.aemodpack` 会在 `profiles.json.profiles` 追加“导入组合 <时间>”命名组合，需要到组合页手动切换并重启。

导出与导入的操作步骤属于流程建议，见[发布流程与模板](ReleaseWorkflow.md)。

## 版本字段规则

- `version` 使用 `x.y.z`，每段 1~6 位数字；各模组独立管理，不设系列总版本号。这是游戏强制的格式要求。
- `game_version` 按 semver 规则匹配，可写 `>= > <= < = ^` 与空格 AND；游戏不强制禁止上界（作者是否写上界属于建议）。
- 只改数据、不依赖 API 2 时保持 `api_version=1`、`schema_version=1`；引入脚本、设备、发射架或独立弹种时改为 API 2。
- 修改了其他模组依赖的条目或接口时，被依赖包的版本要求需要能满足新内容；具体升位策略属于作者建议，见[发布流程与模板](ReleaseWorkflow.md)。

## 相关页面

- 推荐流程、模板与自检清单：[发布流程与模板](ReleaseWorkflow.md)
- 包的加载、组合、恢复与存档保护：[加载、安装与生命周期](LoadOrderAndLifecycle.md)
- 清单字段定义：[mod.json 清单](Manifest.md)
