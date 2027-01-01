# 游戏包与脚本格式

本页记录《装甲工程师》（ArmorCreation，简称 AC）导出包、编译脚本与拆包产物的**客观结构**，用于理解拆包工具读取了什么、产物可信到什么程度。版本基线为游戏 `0.81.1`（Godot `4.8.0`、PCK 格式 4）。具体操作步骤见[手动拆包教程](UnpackManual.md)，AI 如何用这些结构查证见[AI 与拆包查证](AgentUnpack.md)。

## 游戏包布局与 PCK 头

`0.81.0` 起，游戏把资源放在独立文件 `ArmorCreation.pck` 中：`ArmorCreation.exe`、`ArmorCreation.pck`、`armor_core.windows.x86_64.dll` 保持在同一目录，PCK 位于文件起点，前 4 字节为 `GDPC`，`filebase` 与 `diroff` 都相对 PCK 起点计算。

`0.80.0` 及更早版本把 PCK 直接内嵌在 `ArmorCreation.exe` 尾部：

- 文件最后 4 字节为标记 `GDPC`。
- 最后 12 字节中的前 8 字节为小端无符号整数 `pck_size`。
- PCK 起点 = `文件大小 - 12 - pck_size`；起点后是 PCK 头部。
- `filebase` 与 `diroff` 相对 PCK 起点（即上述计算结果）计算。

两种布局的 PCK 头部相同，为 0x28 字节，按小端解析 8 个字段：

| 顺序 | 类型 | 含义 |
| --- | --- | --- |
| 1 | `u32` | 魔数，固定 `0x43504447`（字节为 `GDPC`） |
| 2 | `u32` | PCK 格式版本（`0.81.1` 为 4） |
| 3 | `u32` | Godot 主版本（`0.81.1` 为 4） |
| 4 | `u32` | Godot 次版本（`0.81.1` 为 8） |
| 5 | `u32` | Godot 修订版本（`0.81.1` 为 0） |
| 6 | `u32` | flags |
| 7 | `u64` | `filebase`，文件数据区相对 PCK 起点的偏移 |
| 8 | `u64` | `diroff`，目录区相对 PCK 起点的偏移 |

目录区位于 `PCK 起点 + diroff`：

- 开头 4 字节为条目数量 `count`。
- 每个条目依次为：路径长度 `u32`、路径字节（UTF-8，尾部可带 `\x00` 填充）、数据偏移 `u64`、数据长度 `u64`、MD5 16 字节、flags `u32`。
- 文件数据位于 `PCK 起点 + filebase + 条目偏移`，长度取条目长度。
- 条目路径以 `res://` 语义记录，但在导出目录里表现为相对路径（例如 `res://mods/fields.json` 对应 `mods/fields.json`）。
- flags 最低位为 1 表示加密条目；当前工具会拒绝而不是解密。

## 编译脚本 `.gdc` 与令牌缓冲

PCK 中的 `.gdc` 不是可读源码，而是压缩后的 GDScript 令牌缓冲容器：

- 数据块中包含 ASCII 标记 `GDSC`。
- `GDSC` 后 4 字节为容器版本，再后 4 字节为解压后的原始字节数（均为小端 `u32`）。
- 从标记后第 12 字节起是 zstd 数据流，解压后长度应等于声明的原始长度，得到 `*.gddec.bin` 令牌缓冲。

`*.gddec.bin` 的结构对应 Godot `GDScriptTokenizerBuffer`：

- 开头依次为标识符数量、常量数量、行号记录数量、token 数量四个 `u32`。
- 标识符表：每项先 `u32` 字符长度，随后读取 `长度 * 4` 字节，每个字节与 `0xB6` 异或后按 UTF-32-LE 解码。
- 常量表：按 Godot Variant 编码逐项解码（支持 `nil`、布尔、整数、浮点、字符串、StringName、数组、字典、Packed 数组等）。
- 行号与列号表：各含若干 `(索引, 值)` 对，均为 `u32`。
- token 流：每个 token 记录类型/参数与行号；解码器据此结合标识符表、常量表、行号列号表还原出 `*.gd.txt` 伪源码。

伪源码的限制：

- token 之间用空格分隔、按行列信息重建缩进，不保证是合法或可编译的 GDScript。
- 不包含原始注释，部分类型推导与上下文需要靠代码结构推断。
- 逻辑可能分散在预加载脚本、原生扩展或资源中，单一伪源码片段不能自动代表全部行为。
- Godot 版本变化可能改变 token 名称集合或编码，解码结果必须标注对应游戏版本。

## 拆包输出布局

`Tools/UnpackGame.py` 默认（参考模式）与 `--all` 的输出约定：

| 路径 | 产生条件 | 内容 |
| --- | --- | --- |
| `<输出目录>/mods/fields.json`、`mods/official/...` 等 | 默认 | `.json`、`.txt`、`.cfg` 原版数据文件，保留 PCK 相对路径 |
| `<输出目录>/**/*.gddec.bin` | 默认与 `--all` | 每个 `.gdc` 解压后的令牌缓冲，路径由 `.gdc` 替换为 `.gddec.bin` |
| `<输出目录>/**` 其他文件 | 仅 `--all` | 贴图、模型、音频、地图等原始二进制资源，保持原相对路径 |
| `<输出目录>/_meta/pck-index.json` | 默认与 `--all` | PCK 格式、Godot 版本与全部条目（`path`、`offset`、`size`、`md5`、`flags`） |
| `<输出目录>/_meta/extract-report.json` | 默认与 `--all` | 提取模式、PCK 信息、条目/数据/脚本/资源数量、跳过数量与失败列表 |

`Tools/DecodeGameScripts.py` 的目录模式把输入目录下的 `*.gddec.bin` 映射为同相对路径的 `*.gd.txt`，文件开头带两行说明注释；单个文件失败会记入失败数，不会中止其他文件。

## 版本与失败判读

- PCK 格式版本、Godot 版本与 token 编码都随游戏升级变化；本页数值只对应 `0.81.1`。
- 拆包工具按输入自动识别独立 `.pck` 与内嵌 PCK：`0.81.0` 应指向 `ArmorCreation.pck`，`0.80.0` 及更早版本指向 `ArmorCreation.exe`。
- 找不到 `GDPC` 标记或魔数不符：输入不是该游戏的 PCK，或 PCK 布局已变化。
- `extract-report.json` 中 `failed` 非空：看具体路径与原因（加密、缺少 `GDSC`、zstd 解压长度不符等）；不要忽略失败后继续假设输出完整。
- 脚本解码报错：可能是 token 编码变化或该文件不是标准 `GDScriptTokenizerBuffer`；先核对游戏版本与对应版本的工具。
- 资源目录索引里的路径存在只说明该文件在 PCK 中，不说明游戏运行期会加载它或字段是否合法。

## 相关页面

- 亲手操作：[手动拆包教程](UnpackManual.md)
- Agent 如何使用这些证据：[AI 与拆包查证](AgentUnpack.md)
- 研究与发布边界：[AI Agent 约束与边界](AgentRules.md)
