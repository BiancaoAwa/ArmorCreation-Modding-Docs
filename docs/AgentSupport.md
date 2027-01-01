# AI Agent 支持与拆包

本页面向希望用 AI Agent 辅助《装甲工程师》（ArmorCreation，简称 AC）模组开发、排查接口或维护文档的作者，说明机器可读入口、推荐工作流，以及只读拆包与脚本解码工具。版本基线为游戏 `0.80.0`。

## 机器可读入口

文档站每次构建都会生成以下文件，AI Agent 可直接读取，不需要先解析 HTML：

| 文件 | 地址 | 内容 |
| --- | --- | --- |
| 摘要入口 | `/llms.txt` | 站点标题、版本、文档分组与逐页链接 |
| 全量正文 | `/llms-full.txt` | 全部文档的 Markdown 原文，适合一次性放入上下文或做本地检索 |
| 搜索索引 | `/search-index.json` | 每页的 `title`、`group`、`url` 与纯文本 `text`，适合离线关键词检索 |
| Agent 维护说明 | [AGENTS.md](https://github.com/BiancaoAwa/ArmorCreation-Modding-Docs/blob/main/AGENTS.md) | 文档仓库的写作规范、构建方式与拆包边界 |

例如在本地读取索引并按关键词筛选：

```python
import json
pages = json.load(open("search-index.json", encoding="utf-8"))
hits = [p for p in pages if "durability" in p["text"]]
print([(p["title"], p["url"]) for p in hits])
```

> `llms.txt`、`llms-full.txt` 与 `search-index.json` 由 `Tools/BuildSite.py` 生成在 `site/` 根目录，对应线上地址为 `https://biancaoawa.github.io/ArmorCreation-Modding-Docs/llms.txt` 等。

## AI Agent 推荐工作流

AI Agent 适合做“查规则 → 生成文件 → 静态校验 → 根据报错迭代”的闭环，但规则真值只有游戏当前版本的接口与文档，不能由模型自行编造字段。

1. **先定版本与目标**：确认目标游戏版本（本仓库为 `0.80.0`）、要做的条目类型（数据、资源、地图或 API 2 / Lua），先读[文档目录](Directory.md)和[条目类型与字段速查](ReferenceFields.md)。
2. **再查本地真值**：需要核对字段、默认值、枚举或报错条件时，按下方“本地只读拆包”提取本机游戏的数据与脚本缓冲，不要凭空猜字段。
3. **生成最小变更**：只创建目标模组目录与 `mod.json`、`content/`，使用自己的命名空间；复制示例时同步改包 id 与条目 id。
4. **静态校验**：运行 `python modkit.py check <mod目录>`，再检查 JSON 是否可解析、资源路径是否存在、引用的 `core:` / 模组条目 id 是否真实存在。
5. **进游戏验证**：完全退出并重启游戏，查看 **MOD 管理器 → 开发者** 的 `errors`；脚本与 API 2 条目还要在游戏内实际触发一次，并注意带脚本的包不能联机。
6. **打包前复核**：按[打包与发布](ToolsAndRelease.md)与[兼容性与版本边界](Compatibility.md)确认版本号、依赖、联机限制和包体文件范围，不要把研究用拆包产物混进模组。

Agent 需要特别遵守的硬约束：

- 只修改授权的工作目录；不覆盖用户已有文件，不把临时研究目录提交到仓库或打进模组。
- 新增条目 id 只能使用当前包的命名空间；跨包引用或修改必须符合[内容条目](Content.md)的权限与 `dependencies` 规则。
- 模组只支持数据、资源和 `scripts/*.lua`；不要向模组放 `.gd`、`.tscn` 或原版编译脚本。
- 遇到无法确认的字段、报错或版本差异，先查看当前版本的游戏数据/接口与文档；不要生成看似合理但未经核实的字段或数值。

### 给 AI Agent 的任务说明模板

```text
目标游戏版本：0.80.0
任务：<例如：为装甲包 example.pack 新增一种复合装甲材料与 100 mm 附加板>
目标模组目录：<路径>
参考文档：docs/Directory.md、docs/ReferenceFields.md、docs/ArmorCompositePlate.md
约束：
- 只改目标模组目录内文件，不修改游戏安装目录。
- 新增条目只使用当前包命名空间，跨包引用按文档声明依赖。
- 字段与校验以 0.80.0 为准；不确定时先查本地拆包数据或在回复中列出待确认项。
- 完成后运行 ModKit check，并列出改动文件与校验结果。
```

## 本地只读拆包

模组开发通常只需要原版字段表、官方内置条目和少量脚本行为作为参考。仓库提供两个仅使用 Python 标准库（脚本解压额外需要 `zstandard`）的工具，用于在本机研究已安装的游戏副本；工具只读输入文件，不会修改 `ArmorCreation.exe`。

### 工具与依赖

- `Tools/UnpackGame.py`：解析 `ArmorCreation.exe` 末尾内嵌的 Godot PCK，导出参考数据并解压 `.gdc` 脚本令牌缓冲。
- `Tools/DecodeGameScripts.py`：把解压出的 `*.gddec.bin` 解码为可读的伪源码 `*.gd.txt`，便于搜索字段名和常量。
- `requirements-tools.txt`：拆包工具所需依赖（`zstandard`）。

安装依赖并拆包：

```powershell
python -m pip install -r requirements-tools.txt
python Tools\UnpackGame.py "<游戏安装目录>\ArmorCreation.exe" Research\Extracted
python Tools\DecodeGameScripts.py Research\Extracted Research\Decoded
```

默认模式（研究参考）会导出：

- 原版数据文件：`*.json`、`*.txt`、`*.cfg`，保留 PCK 内相对路径（例如 `mods/fields.json`、`mods/official/`）。
- 脚本令牌缓冲：每个 `.gdc` 解压为同路径的 `.gddec.bin`。
- 元数据：`Research\Extracted\_meta\pck-index.json`（完整资源目录索引）与 `extract-report.json`（条目数、成功/失败统计）。

需要贴图、模型、音频等二进制资源时加 `--all`：

```powershell
python Tools\UnpackGame.py "<游戏安装目录>\ArmorCreation.exe" Research\ExtractedAll --all
```

`--all` 会把除 `.gdc`（仍输出为 `.gddec.bin`）以外的所有文件原样导出。研究完成后直接删除 `Research` 目录即可；不要把 `Research` 放进模组包或提交到文档仓库。

### 拆包原理

`ArmorCreation.exe` 是 Godot 导出程序，资源 PCK 内嵌在可执行文件尾部，结构可概括为：

1. 文件最后 4 字节为 `GDPC` 标记，前面 8 字节为 PCK 大小；据此定位 PCK 起点。
2. PCK 头部包含格式版本、Godot 版本、`filebase` 与目录偏移；目录逐项保存 `res://` 路径、偏移、长度、MD5 与 flags。
3. `res://mods/fields.json` 等普通文件按目录项直接读取；路径中的 `res://` 在导出目录里就是相对路径。
4. 编译后的 `.gdc` 含 `GDSC` 标记，后接版本、原始长度与 zstd 数据流；解压后得到 `*.gddec.bin` 令牌缓冲。
5. `Tools/DecodeGameScripts.py` 按 Godot `GDScriptTokenizerBuffer` 结构还原标识符、常量、行列号与 token，输出伪源码 `*.gd.txt`。

不同游戏版本的 Godot 版本（`0.80.0` 为 Godot `4.8.0`、PCK 格式 4）和 token 编码可能变化；如果新版报错，应先看 `_meta/extract-report.json` 的失败列表，不要假定旧输出仍然适用。

### 研究时优先看什么

| 拆包产物 | 用途 |
| --- | --- |
| `mods/fields.json` | 各条目类型的字段定义与类型；对应[条目类型与字段速查](ReferenceFields.md) |
| `mods/*.gddec.bin` → `mods/*.gd.txt` | 模组加载、契约校验、打包、存档与运行期行为，例如 `catalog`、`package`、`db`、`contract`、`runtime` |
| `mods/official/` | 官方内置数据包写法，比凭空构造 JSON 更可靠 |
| `vehicle/`、`audio/`、`ui/` 等脚本伪源码 | 查默认值、枚举、随机/资源路径与内容类型实际作用；对应[内容条目](Content.md) |
| `assets/`、`audio/`、`maps/` 等资源（`--all`） | 查 `res://assets/...` 原版路径、模型与音频命名；对应[资源与模型规范](AssetsAndResources.md) |

快速检索示例：

```powershell
# 在伪源码里找某个字段或错误文案
Select-String -Path Research\Decoded\mods\*.gd.txt -Pattern "durability"

# 在提取的官方数据里找条目类型样例
Select-String -Path Research\Extracted\mods\official\*.json -Pattern '"type"'
```

### 使用边界

- **只做本地研究**：拆包用于学习接口、核对字段和排查兼容性，仅在你有权使用的游戏副本上进行；遵守游戏许可协议与当地法律。
- **不修改原程序**：不要改 `ArmorCreation.exe` 或用拆包产物替换原版文件；模组通过官方模组目录和 `mod.json` 加载。
- **不搬运原版内容**：提取的原版脚本、数据、贴图、模型和音频不得打包进模组或重新发布；模组资源需自行制作或使用有明确许可的素材。
- **不把伪源码当正式代码**：`*.gd.txt` 是 token 级输出，不保证可编译或语义完整，只用于检索；模组脚本只允许写 API 2 的 Lua。
- **不做绕过**：不要用拆包或脚本分析绕过联机限制、反作弊、授权或未开放的原生 UI/脚本能力；需要新能力时按[API 2 与 Lua](Api2.md)的公开契约实现。

## 拆包与接口文档的关系

- **文档优先级**：排错或写模组时先看本仓库对应规范页与[调试与常见错误](Debugging.md)；文档没有覆盖的细节再用本地拆包查证。
- **版本差异**：拆包结果来自你本机的游戏版本；如果本机版本不是 `0.80.0`，字段、默认值与报错可能不同，先核对[兼容性与版本边界](Compatibility.md)。
- **发现文档错误**：如果拆包证实文档与当前版本不符，记录具体字段、文件路径和版本号，再按仓库 `AGENTS.md` 的流程修订文档；不要把内部研究过程写进面向读者的正文。
