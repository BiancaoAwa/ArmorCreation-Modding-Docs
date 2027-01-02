# 手动拆包教程

本页是面向人工操作的《装甲工程师》（ArmorCreation，简称 AC）本地只读拆包教程，基线版本为 `0.84.0`。拆包只用于学习接口、核对字段与排查兼容性；必须遵守的边界见[AI Agent 约束与边界](AgentRules.md)，格式原理见[游戏包与脚本格式](GamePackageFormat.md)。如果只是让 AI Agent 查证字段，见 [AI 与拆包查证](AgentUnpack.md)。

## 准备

- Windows 环境，已安装可用的 Python 3（命令为 `python`）。
- 本机装有《装甲工程师》（Steam 或独立安装均可），知道游戏安装目录：`0.81.0` 及以后使用 `ArmorCreation.pck`（与 `ArmorCreation.exe`、`armor_core.windows.x86_64.dll` 同目录），`0.80.0` 及更早版本使用内嵌 PCK 的 `ArmorCreation.exe`。例如 Steamlibrary/steamapps/common 下的安装目录，或桌面上的游戏目录。
- 一个仓库和模组目录之外的临时研究目录，例如 `D:\Research\AC-0.84.0\`。不要把它放在 `mod/`、文档仓库或 Git 工作区内。
- 脚本解压需要 `zstandard` Python 包；普通 JSON/TXT/CFG 提取不需要它。

工具位于文档仓库：

| 文件 | 作用 |
| --- | --- |
| `Tools/UnpackGame.py` | 只读解析独立 `ArmorCreation.pck` 或内嵌 PCK 的 `ArmorCreation.exe`，导出数据与脚本令牌缓冲 |
| `Tools/DecodeGameScripts.py` | 把 `*.gddec.bin` 解码为 `*.gd.txt` 伪源码 |
| `requirements-tools.txt` | 拆包工具依赖声明（`zstandard`） |

## 步骤 1：安装依赖

在文档仓库根目录运行：

```powershell
python -m pip install -r requirements-tools.txt
```

不需要解码 `.gdc` 时可以跳过这一步，但默认提取会解压 `.gdc`，缺少 `zstandard` 会直接提示安装。

## 步骤 2：提取参考数据与脚本令牌缓冲

把 `<游戏安装目录>` 替换为实际路径。`0.81.0` 及以后传 `ArmorCreation.pck`：

```powershell
python Tools\UnpackGame.py "<游戏安装目录>\ArmorCreation.pck" Research\Extracted
```

`0.80.0` 及更早版本传内嵌 PCK 的 `ArmorCreation.exe`：

```powershell
python Tools\UnpackGame.py "<游戏安装目录>\ArmorCreation.exe" Research\Extracted
```

预期输出类似：

```text
PCK 4 (Godot 4.8.0): ... entries; data=..., scripts=..., assets=0, skipped=..., failed=...
index: Research\Extracted\_meta\pck-index.json
report: Research\Extracted\_meta\extract-report.json
```

检查 `_meta\extract-report.json`：

- `failed` 应为空；若非空，按每个条目的 `reason` 排查（加密、缺少 `GDSC`、zstd 长度不符等）。
- `pck_format`、`engine_version` 记录此次提取对应的 PCK 与 Godot 版本，用于核对是否为 `0.84.0` 的输出（`pck_format: 4`、`engine_version: 4.8.0`）。
- 默认只导出 `.json`、`.txt`、`.cfg` 与脚本缓冲，贴图/模型/音频会被跳过并计入 `skipped`。

## 步骤 3：解码脚本伪源码

```powershell
python Tools\DecodeGameScripts.py Research\Extracted Research\Decoded
```

- 输入目录下所有 `*.gddec.bin` 会映射到同相对路径的 `*.gd.txt`。
- 输出末尾显示 `decoded N script(s), failed M`；失败文件会打印原因。
- `.gd.txt` 是 token 级伪源码，用于搜索字段名、常量、默认值与报错文案，不要尝试编译或放进模组。

## 步骤 4：核对产物

提取完成后，`Research\Extracted` 下应包含原版目录结构与 `_meta`：

```text
Research\Extracted\
├─ mods\
│  ├─ fields.json
│  ├─ catalog.gddec.bin
│  ├─ contract.gddec.bin
│  ├─ db.gddec.bin
│  ├─ package.gddec.bin
│  ├─ runtime.gddec.bin
│  └─ official\...
├─ vehicle\
├─ audio\
├─ assets\
└─ _meta\
   ├─ pck-index.json
   └─ extract-report.json
```

快速确认关键文件：

```powershell
Get-ChildItem Research\Extracted\mods
Get-Content Research\Extracted\mods\fields.json -TotalCount 20
Get-Content Research\Extracted\_meta\extract-report.json
Get-ChildItem Research\Decoded\mods -Filter *.gd.txt
```

`fields.json` 可直接搜索条目类型与字段名；`mods\official` 等原版目录给出官方数据写法；`_meta\pck-index.json` 列出全部 `res://` 路径与条目大小、flags。

## 步骤 5：检索字段、报错与资源

按任务只查相关片段（PowerShell）：

```powershell
# 1. 查字段定义
Select-String -Path Research\Extracted\mods\fields.json -Pattern '"durability"'

# 2. 查报错文案或校验分支
Select-String -Path Research\Decoded\mods\*.gd.txt,Research\Decoded\vehicle\*.gd.txt -Pattern "未声明"

# 3. 看某条命中的上下文
Select-String -Path Research\Decoded\mods\package.gd.txt -Pattern "未声明" -Context 4,8

# 4. 查原版资源路径是否存在
Select-String -Path Research\Extracted\_meta\pck-index.json -Pattern "assets/audio"
```

查找逻辑时优先看：

- `mods\fields.json`：字段定义；
- `mods\*.gd.txt`：模组清单、加载、契约校验、存档与运行期逻辑；
- `mods\official\`：官方内置数据包样例；
- `vehicle\`、`audio\`、`ui\` 等目录的伪源码：特定内容类型的默认值与实际读取位置。

## 步骤 6：导出全部资源（可选）

需要查看原版贴图、模型、音频或地图文件时加 `--all`：

```powershell
python Tools\UnpackGame.py "<游戏安装目录>\ArmorCreation.pck" Research\ExtractedAll --all
```

`0.80.0` 及更早版本把路径换成 `<游戏安装目录>\ArmorCreation.exe`。

注意：

- `--all` 会导出除 `.gdc`（仍输出为 `.gddec.bin`）外的全部条目，可能占用数 GB 磁盘空间且文件数量很多。
- 提取目录中的 `assets/...` 对应游戏内 `res://assets/...` 路径；只用于核对资源路径与命名，不要把原版资源复制进模组或重新发布。
- 如只需要路径清单，不必使用 `--all`；`Research\Extracted\_meta\pck-index.json` 已包含全部路径索引。

## 步骤 7：不依赖封装脚本时的手工核对

如果只想确认文件是不是有效的 Godot PCK、或者怀疑工具版本不对，可以先手工检查头部。

`0.81.0` 及以后直接读取独立 `ArmorCreation.pck` 的头部：

```powershell
python -c "import pathlib,struct; p=pathlib.Path(r'<游戏安装目录>\ArmorCreation.pck'); d=p.read_bytes(); print('magic', d[:4], 'header', struct.unpack_from('<IIIIIIQQ', d, 0))"
```

预期看到 `magic b'GDPC'`，头部为 `(1129333831, 4, 4, 8, 0, ..., 112, ...)`：魔数、PCK 格式 4、Godot 4.8.0、flags、`filebase` 与 `diroff`。

`0.80.0` 及更早版本检查 `ArmorCreation.exe` 尾部：

```powershell
python -c "import pathlib,struct; p=pathlib.Path(r'<游戏安装目录>\ArmorCreation.exe'); d=p.read_bytes(); print('trailer', d[-4:]); size=struct.unpack_from('<Q', d, len(d)-12)[0]; off=len(d)-12-size; print('pck_offset', off, 'pck_size', size); print('magic', d[off:off+4])"
```

预期看到 `trailer b'GDPC'`、`pck_offset` 为非负整数、`pck_size` 为 PCK 大小、`magic b'GDPC'`。

进一步手工解析目录时，按[游戏包与脚本格式](GamePackageFormat.md)的字段布局读取 PCK 头与目录项即可定位普通文件；`.gdc` 还需要找到 `GDSC`、按 zstd 解压并解码令牌缓冲。普通 JSON/资源文件无需解密；flags 标记加密时不要尝试绕过，先确认游戏版本与工具是否支持。

## 步骤 8：清理与记录

- 研究完成后直接删除 `Research` 目录；不要把提取文件、伪源码或 `_meta` 放进 `mod/`、Git 仓库或发布包。
- 在维护笔记或排查记录中写清：游戏版本、PCK 格式、Godot 版本（取自 `extract-report.json`）、提取命令与失败数。
- 如果发现文档与当前版本不符，按仓库根目录 `AGENTS.md` 的流程修订文档，只写客观规则与结论，不写内部研究过程。

## 常见问题

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| `no GDPC PCK header or trailer found` | 路径不是 `ArmorCreation.pck`（`0.81.0` 及以后）或内嵌 PCK 的 `ArmorCreation.exe`（`0.80.0` 及更早），或文件不是 PCK 导出包 | 确认路径指向当前版本的 PCK 文件；不要对存档、DLL 或普通数据文件运行 |
| `invalid embedded PCK size` / `bad PCK magic` | 文件损坏或 PCK 布局版本变化 | 重新确认游戏文件完整性；核对工具是否对应本机版本 |
| `缺少依赖 zstandard` | 未安装脚本解压依赖 | 运行 `python -m pip install -r requirements-tools.txt` |
| `extract-report.json` 中 `failed` 非空 | 存在加密条目、非标准 `GDSC` 或解压长度不符 | 查看失败路径与 `reason`；必要时核对游戏版本与格式页 |
| 解码脚本输出大量 `<...>` | 令牌名称或编码与解码器不匹配，或文件并非标准令牌缓冲 | 确认游戏版本与工具版本；不要据此猜测脚本逻辑 |
| 只想查字段却导出了大量文件 | 使用了 `--all` | 默认模式只导出参考数据与脚本缓冲，已足够查字段与报错 |
