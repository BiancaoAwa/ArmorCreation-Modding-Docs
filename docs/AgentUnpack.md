# AI 与拆包查证

本页解释《装甲工程师》（ArmorCreation，简称 AC）中 AI Agent 与本地拆包的关系，以及 Agent 如何把拆包产物当作证据使用。版本基线为游戏 `0.81.1`。格式细节见[游戏包与脚本格式](GamePackageFormat.md)，人工操作步骤见[手动拆包教程](UnpackManual.md)，必须遵守的边界见[AI Agent 约束与边界](AgentRules.md)。

## 为什么 AI Agent 需要拆包

AI 模型本身不掌握《装甲工程师》某个具体版本的源码；它拥有的是通用编程知识与训练语料中的模糊印象。直接让模型写模组，常见问题是：

- **字段靠猜**：把别的游戏或旧版本的字段名、类型、默认值套过来，或者编一个看起来合理的字段。
- **规则记混**：把 `plate` 的 150 mm 上限套到 `composite`，或者忘记 `base` 只能引用 `core:` 等约束。
- **报错对不上**：知道加载失败，却不知道是哪条校验分支触发、缺的是哪个依赖或字段。
- **资源路径想当然**：没确认 `res://assets/...` 下的原版文件名、扩展名或是否存在。

拆包把这些“猜测题”变成“检索题”：把本机游戏的数据与脚本逻辑提取成可搜索的本地文本与 JSON，Agent 先查证据再动手。

## 证据源对照

| Agent 的问题 | 查什么 | 能得到什么证据 | 证据强度 |
| --- | --- | --- | --- |
| 某个条目类型支持哪些字段、字段是什么类型 | `mods/fields.json` | 字段定义与类型，可与[条目类型与字段速查](ReferenceFields.md)交叉核对 | 直接数据 |
| 某条报错文案由哪段校验触发 | `Research/Decoded/**/*.gd.txt` | 校验分支、错误文案与相邻条件 | 间接证据，需看上下文 |
| 某个字段的默认值、回退或读取位置 | `Research/Decoded/` 对应伪源码 | `get`、默认参数、条件分支 | 间接证据，可能分散多处 |
| 官方内置条目或模板怎么写 | `mods/official/`、`mods/templates/` 等原版 JSON | 完整可对照的数据样例 | 直接数据 |
| 原版资源路径与存在性 | `_meta/pck-index.json`、`Research/ExtractedAll/assets/` | 路径、扩展名与文件内容 | 路径事实，不代表运行期行为 |
| 加载顺序、继承与配置替换 | `mods/*.gd.txt` 中 `package`、`catalog`、`db`、`runtime` 等 | 执行顺序与边界条件 | 间接证据，需交叉核对 |

所以“AI 与拆包挂钩”的实质是：**拆包为 Agent 提供当前版本可检索的本地事实源，Agent 用它查证后再生成模组；拆包不参与模组运行，也不是让 AI 改游戏程序。**

## Agent 查证方法

1. **先查文档**：从[文档目录](Directory.md)、[条目类型与字段速查](ReferenceFields.md)确定规则与候选字段。
2. **准备本地证据**：每个游戏版本按[手动拆包教程](UnpackManual.md)提取一次，输出放在仓库和模组目录之外。
3. **只搜相关政策片段**：按问题选择证据源，用关键词缩小到具体文件与行附近，不把全部伪源码塞进上下文。
4. **记录结论与依据**：写清“游戏版本 + 提取目录内相对路径 + 字段/文案/默认值”，不要把整段原版脚本复制进回答或模组。
5. **回游戏验证**：用 ModKit 检查并重启游戏查看开发者面板报错；拆包与文档不一致时先核对版本，再按仓库规范修订文档。

典型检索命令（Windows PowerShell，假设已按教程完成拆包）：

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

## 上下文控制与误用

- **不要整库喂给模型**：伪源码总量远大于单个任务所需，先检索再读命中行附近内容，既省上下文也减少无关噪声。
- **不要把伪源码当规范**：token 级输出可能缺少注释、类型推导与上下文，看到一处 `get` 不一定代表唯一校验点；与官方 JSON、多个脚本和游戏内报错交叉确认。
- **不要混用版本**：拆包结果来自本机版本；本机不是 `0.81.1` 时先核对[兼容性与版本边界](Compatibility.md)，不要把别的版本结论当成本版本规则。
- **不要把检索当验证**：本地查到字段或脚本逻辑只能支持“可能如此”，最终以 ModKit 检查与游戏内实际加载结果为准。
- **不要搬运原版内容**：从提取目录复制原版脚本、数据或资源进模组、文档或公开发布内容都违反研究边界；需要新能力按 [API 2 与 Lua](Api2.md) 的公开契约实现。

## 进一步阅读

- 拆包产物到底怎么生成、各格式字段是什么：[游戏包与脚本格式](GamePackageFormat.md)
- 亲手执行一次拆包与脚本解码：[手动拆包教程](UnpackManual.md)
- 让 Agent 完整执行模组任务：[AI Agent 工作流](AgentWorkflow.md)
