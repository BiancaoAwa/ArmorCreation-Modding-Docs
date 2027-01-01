# AI Agent 拆包与接口查证

本页解释 AI Agent 为什么需要拆包、拆包输出如何变成可检索的证据，以及使用文档仓库自带只读工具的方法与边界。版本基线为游戏 `0.80.0`。

## 为什么 AI Agent 需要拆包

AI 模型本身不掌握《装甲工程师》某个具体版本的源码；它知道的是通用编程知识与训练语料中的模糊印象。如果直接让模型写模组，常见问题是：

- **字段靠猜**：把别的游戏或旧版本的字段名、类型、默认值套过来，或者随手编一个看起来合理的字段。
- **规则记混**：把 `plate` 的 150 mm 上限套到 `composite`，或者忘记 `base` 只能引用 `core:` 等约束。
- **报错对不上**：知道加载失败，却不知道是哪条校验分支触发、缺的是哪个依赖或哪个字段。
- **资源路径想当然**：没确认 `res://assets/...` 下的原版文件名、扩展名或是否存在。

拆包把这些“猜测题”变成“检索题”。从本机游戏的 `ArmorCreation.exe` 只读提取数据与脚本后，Agent 可以在本地查：

| Agent 的问题 | 去哪里查 | 能得到的证据 |
| --- | --- | --- |
| 某个条目类型支持哪些字段、字段是什么类型 | `mods/fields.json` | 字段定义真值，可与[条目类型与字段速查](ReferenceFields.md)交叉核对 |
| 某条报错文案由哪段校验触发 | `Research/Decoded/mods/*.gd.txt`、`Research/Decoded/vehicle/*.gd.txt` | 校验条件、错误文案、相邻规则 |
| 某个字段的默认值、回退或实际读取位置 | `Research/Decoded/` 对应伪源码 | `get`/默认参数/分支逻辑 |
| 官方内置条目或模板怎么写 | `mods/official/`、`mods/templates/` 等原版 JSON | 完整可对照的数据样例 |
| 原版资源路径与存在性 | `_meta/pck-index.json`、`Research/ExtractedAll/assets/` | 路径、扩展名、资源索引 |
| 加载顺序、继承与配置替换行为 | `mods/*.gd.txt` 中 `package`、`catalog`、`db`、`runtime` 等脚本 | 运行顺序与边界条件 |

所以“AI 与拆包挂钩”的实质是：**拆包为 Agent 提供当前版本可检索的本地事实源，Agent 用它查证后再生成模组；拆包不参与模组运行，也不是让 AI 改游戏程序。**

## AI Agent 查证闭环

推荐让 Agent 按以下顺序工作，每一步都留下可复核的路径或版本：

1. **先读文档**：从[文档目录](Directory.md)、[条目类型与字段速查](ReferenceFields.md)确定规则与候选字段。
2. **准备本地证据**：首次研究时运行只读拆包与脚本解码，把输出放到仓库外的 `Research/` 目录。
3. **针对性检索**：只搜索与当前任务相关的文件，不把全部提取内容塞进上下文。
4. **形成结论**：把查到的字段、默认值、报错或路径写进实现或回复，并注明来自哪个版本、哪个文件。
5. **回游戏验证**：用 ModKit 检查并重启游戏查看开发者面板报错；如果拆包与文档不一致，先确认版本再修订文档。

典型命令示例（Windows PowerShell，假设已在文档仓库根目录并完成拆包）：

```powershell
# 查字段是否存在、是什么类型
Select-String -Path Research\Extracted\mods\fields.json -Pattern '"durability"'

# 查某条报错或校验文案出现在哪个脚本
Select-String -Path Research\Decoded\mods\*.gd.txt,Research\Decoded\vehicle\*.gd.txt -Pattern "未声明"

# 查某个默认值或字段读取位置
Select-String -Path Research\Decoded\vehicle\armor_materials.gd.txt -Pattern "durability|density"

# 查原版资源路径
Select-String -Path Research\Extracted\_meta\pck-index.json -Pattern "assets/audio"
```

Agent 引用检索结果时，建议写清“游戏版本 + 提取目录内相对路径 + 字段/文案”，不要把整段原版脚本复制到给用户的回答或模组包里。

## 工具与依赖

仓库提供两个只读脚本，默认只需要 Python 标准库；解压 `.gdc` 需要 `zstandard`：

- `Tools/UnpackGame.py`：解析 `ArmorCreation.exe` 内嵌的 Godot PCK，导出参考数据、脚本令牌缓冲与完整资源目录索引。
- `Tools/DecodeGameScripts.py`：把 `*.gddec.bin` 令牌缓冲解码为可读的伪源码 `*.gd.txt`。
- `requirements-tools.txt`：拆包工具依赖声明。

安装依赖并提取：

```powershell
python -m pip install -r requirements-tools.txt
python Tools\UnpackGame.py "<游戏安装目录>\ArmorCreation.exe" Research\Extracted
python Tools\DecodeGameScripts.py Research\Extracted Research\Decoded
```

默认模式（研究参考）会导出：

- 原版数据文件：`*.json`、`*.txt`、`*.cfg`，保留 PCK 内相对路径（例如 `mods/fields.json`、`mods/official/`）。
- 脚本令牌缓冲：每个 `.gdc` 解压为同路径的 `.gddec.bin`。
- 元数据：`Research\Extracted\_meta\pck-index.json`（完整资源目录索引）与 `extract-report.json`（条目数、成功与失败统计）。

需要贴图、模型、音频等二进制资源时加 `--all`：

```powershell
python Tools\UnpackGame.py "<游戏安装目录>\ArmorCreation.exe" Research\ExtractedAll --all
```

`--all` 会把除 `.gdc`（仍输出为 `.gddec.bin`）以外的所有文件原样导出。研究完成后删除 `Research` 目录即可，不要把研究产物放进模组或提交到文档仓库。

## 拆包原理

`ArmorCreation.exe` 是 Godot 导出程序，资源 PCK 内嵌在可执行文件尾部，结构可概括为：

1. 文件最后 4 字节为 `GDPC` 标记，前面 8 字节为 PCK 大小；据此定位 PCK 起点。
2. PCK 头部包含格式版本、Godot 版本、`filebase` 与目录偏移；目录逐项保存 `res://` 路径、偏移、长度、MD5 与 flags。
3. `res://mods/fields.json` 等普通文件按目录项直接读取；路径中的 `res://` 在导出目录里就是相对路径。
4. 编译后的 `.gdc` 含 `GDSC` 标记，后接版本、原始长度与 zstd 数据流；解压后得到 `*.gddec.bin` 令牌缓冲。
5. `Tools/DecodeGameScripts.py` 按 Godot `GDScriptTokenizerBuffer` 结构还原标识符、常量、行列号与 token，输出伪源码 `*.gd.txt`。

不同游戏版本的 Godot 版本（`0.80.0` 为 Godot `4.8.0`、PCK 格式 4）和 token 编码可能变化；如果新版报错，先看 `_meta\extract-report.json` 的失败列表，不要假定旧输出仍然适用。

## 伪源码怎么读、不能怎么用

`*.gd.txt` 是 token 级输出，空格与缩进按 token 位置重建，不保证可编译或语义完整；它适合**检索**而不是直接执行：

- **适合**：搜字段名、错误文案、常量、枚举、函数名、默认值、资源路径，配合 `fields.json` 与官方 JSON 交叉确认。
- **不适合**：把整份伪源码当规范、直接改后缀当脚本、把原版代码片段搬运进模组或公开发布。
- **注意**：同一段逻辑可能被预加载脚本或原生扩展分散实现；伪源码没有注释与部分类型推导，看到一处 `get` 不等于是唯一校验点，必要时交叉核对多个脚本与游戏内报错。
- **上下文控制**：先用 `Select-String` 或 `rg` 缩小到具体文件和行附近，再读上下文；不要把全部伪源码一次性放进模型上下文。

## 使用边界

- **只做本地研究**：拆包用于学习接口、核对字段和排查兼容性，仅在你有权使用的游戏副本上进行；遵守游戏许可协议与当地法律。
- **不修改原程序**：不要改 `ArmorCreation.exe` 或用拆包产物替换原版文件；模组通过官方模组目录和 `mod.json` 加载。
- **不搬运原版内容**：提取的原版脚本、数据、贴图、模型和音频不得打包进模组或重新发布；模组资源需自行制作或使用有明确许可的素材。
- **不把伪源码当正式代码**：模组脚本只允许写 API 2 的 Lua；不要尝试把 `.gd.txt` 还原成可运行脚本塞进模组。
- **不做绕过**：不要用拆包或脚本分析绕过联机限制、反作弊、授权或未开放的原生 UI/脚本能力；需要新能力时按[API 2 与 Lua](Api2.md)的公开契约实现。
- **版本要对齐**：拆包结果来自本机游戏版本；如果本机不是 `0.80.0`，先核对[兼容性与版本边界](Compatibility.md)，不要把别的版本结论直接写回文档。

## 与接口文档的关系

- **文档优先**：写模组或排错时先看本仓库规范页与[调试与常见错误](Debugging.md)，拆包用于补足文档没有覆盖的细节。
- **发现文档错误**：如果拆包证实文档与当前版本不符，记录具体字段、文件路径和版本号，再按仓库 `AGENTS.md` 的流程修订文档。
- **修改模组仍走工作流**：拆包结论要回到 [AI Agent 工作流](AgentWorkflow.md) 的 ModKit 与游戏内验证闭环，不能仅凭本地检索就声称已通过验证。
