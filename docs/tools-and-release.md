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

## ModKit

```text
python modkit.py check   <mod_dir>
python modkit.py pack    <mod_dir> [--out dist/]
python modkit.py install <mod_dir|.aemod> [--enable]
python modkit.py new     <author.pack> [--name 名称]
```

- `check`：静态校验字段、资源、版本规则与引用。
- `pack`：把 `mod/` 打包为 `.aemod`；用 `--out` 指定输出目录。
- `install`：把目录或 `.aemod` 安装到本机模组目录；`--enable` 同时加入启用列表。
- `new`：生成一个空模组目录骨架。

ModKit 内置的静态规则版本以 `--help` 输出为准；发布前对照目标游戏版本的接口文档与游戏内校验结果。静态校验通过不等于 Lua 运行期一定无错。

## 单包 .aemod

`.aemod` 是 zip 包，zip 根目录直接包含：

```text
mod.json
content\*.json
patches\*.json       # 可选
scripts\*.lua        # 仅 API 2 + Lua
preview.png 等资源
```

打包命令：

```text
python modkit.py check awa.example\mod
python modkit.py pack awa.example\mod --out awa.example\dist
```

产物：`awa.example\dist\awa.example-0.1.0.aemod`。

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

- `packages` ≤128 个；子包最多 64 个。
- 子包文件名必须等于其 `id`，版本必须与清单一致，不能重复。
- 官方内置包和 `redistribute != true` 的包只写进清单，不打包。
- 导出时所有子包 `.aemod` 合计 ≤40 MiB。
- 导出按当前保存的组合（补全依赖）生成；组合为空或依赖有错会拒绝。

导入 `.aemod`、`.aemodpack`、`.zip` 时先预检，确认后安装；安装后不会自动勾选启用。`.aemodpack` 会在 `profiles.json.profiles` 新增“导入组合 <时间>”命名组合，需要到组合页手动切换并重启。

## 发布流程

1. 确认 `mod.json` 的 `id`、`version`、`api_version`、`schema_version`、`game_version`。
2. 确认所有新增条目 id 属于本包命名空间，跨包引用已写入 `dependencies`。
3. 运行 `check`，确认字段、资源、依赖与版本规则全部通过。
4. 运行 `pack`，生成 `dist\<id>-<version>.aemod`。
5. 在干净存档或测试组合中导入、启用、重启，检查 MOD 管理器开发者面板的 `errors`、`stats`。
6. 更新 README 与 CHANGELOG。
7. 发布到模组仓库，例如 `ArmorCreation-Mods/mods/<id>/`，附 `.aemod`、README、CHANGELOG；需要时同时保留 `mod/` 源码。

## 版本与兼容

- 版本号使用 `x.y.z`，各模组独立管理。
- `game_version` 只写最低兼容下界，例如 `>=0.71.0`，不写上界。
- 仅改数据、不依赖 API 2 时保持 `api_version`、`schema_version` 为 `1`。
- 新增脚本、设备、发射架或独立弹种时改为 API 2，并同步检查联机限制。

## 发布前检查清单

- [ ] `mod.json` 是 UTF-8 无 BOM，id 合法且与安装目录名一致
- [ ] JSON 全部可解析，无重复 id，无越权 `add`
- [ ] 复合装甲引用的材料存在且依赖已声明
- [ ] 模型、贴图、声音、预览图路径都在包内且文件存在
- [ ] `check` 与 `pack` 通过
- [ ] 实际导入并重启后无 `errors`
- [ ] README 与 CHANGELOG 已同步版本
