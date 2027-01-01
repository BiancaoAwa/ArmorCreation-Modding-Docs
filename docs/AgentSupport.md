# AI Agent 界面

本页是《装甲工程师》（ArmorCreation，简称 AC）的 AI Agent 入口，对应游戏 `0.81.1`。这里只放两样东西：**可直接打开的文档**与**可直接复制的提示词**；提示词中的参考文档、修改边界与验收步骤都直接连到常规模组开发页面，不另起一套流程。

## 常规模组开发入口

| 阶段 | 常规页面 | 用途 |
| --- | --- | --- |
| 总目录 | [文档目录](Directory.md) | 按“模组流程 / AI Agent / 机制 / 参考与排错”查找全部文档 |
| 开始制作 | [快速开始](GettingStarted.md)、[完整实战](Walkthrough.md) | 建立最小模组，再完成一套带配置项的装甲包 |
| 清单与条目 | [mod.json 清单](Manifest.md)、[内容条目](Content.md) | 包结构、命名空间、`add/patch/replace/remove` 与继承 |
| 字段与数值 | [条目类型与字段速查](ReferenceFields.md)、[常见做法](Recipes.md) | 查字段类型与限制，套用可复制的数据写法 |
| 扩展脚本 | [API 2 与 Lua](Api2.md)、[API 2 实战配方](Api2Recipes.md) | 设备、组件、事件与完整 Lua 示例 |
| 机制说明 | [机制界面](Mechanics.md) | 按 30 个系统、165 个细分机制进入机制专题页，查看机制结果与模组可见效果 |
| 打包与拆包 | [打包格式与包体规则](PackagingRules.md)、[手动拆包教程](UnpackManual.md) | 校验、打包、发布，以及本地只读查证 |
| 校验与排错 | [调试与常见错误](Debugging.md)、[AI Agent 工作流](AgentWorkflow.md) | 按报错定位，按闭环流程完成修改与验证 |

## 文档

| 文档 | 类型 | 用途 |
| --- | --- | --- |
| [AI Agent 约束与边界](AgentRules.md) | 规则 | 动手前必读：内容边界、权限、本地研究边界、版本与证据规则 |
| [AI Agent 工作流](AgentWorkflow.md) | 流程 | 查规则 → 生成文件 → ModKit 校验 → 游戏内验证的完整闭环 |
| [机器可读入口参考](AgentExports.md) | 参考 | `llms.txt`、`llms-full.txt`、`search-index.json` 与 `AGENTS.md` 的结构与限制 |
| [手动拆包教程](UnpackManual.md) | 教程 | 本地只读提取、脚本解码、检索与清理；已归入“模组流程” |
| [游戏包与脚本格式](GamePackageFormat.md) | 规则 | PCK、GDC/GDSC、令牌缓冲与拆包产物的客观结构 |
| [AI 与拆包查证](AgentUnpack.md) | 说明 | 何时需要本地拆包、证据源映射与上下文控制 |
| [条目类型与字段速查](ReferenceFields.md) | 参考 | 全部条目类型按系统分类，查字段类型、限制与校验报错 |
| [机制界面](Mechanics.md) | 导航 | 按系统 → 分类 → 细分机制聚合的机制入口，只说明机制结果 |

## 提示词模板

使用方式：复制代码块，替换 `<>` 中的内容；提示词里列出的文档路径可直接在站内点击核对。

### 1. 从零制作数据模组

适用：API 1 护甲、材料、附加板、发动机、悬挂等数据包。

```text
目标游戏版本：0.81.1
任务：为《装甲工程师》制作一个数据模组，实现 <目标内容>。
包 id：example.pack；安装目录：<目标模组目录>。

参考文档（按顺序读）：
- docs/AgentRules.md
- docs/GettingStarted.md
- docs/Manifest.md
- docs/Content.md
- docs/ReferenceFields.md
- docs/Mechanics.md 中对应系统的机制页
- docs/Recipes.md

要求：
- 新增条目只使用 example.pack 命名空间；字段与范围以 0.81.1 字段表为准，不写文档没有的字段。
- 需要跨包引用时声明 dependencies；不要修改游戏安装目录或其他模组。
- 先生成最小可校验文件，再运行 python modkit.py check <目标模组目录>。
- 交付时列出改动文件、关键字段依据、校验结果和仍需进游戏确认的项目。
```

### 2. 修改或扩展已有模组

适用：给现有模组加条目、补丁或配置项，不破坏已有 id 与存档。

```text
目标游戏版本：0.81.1
任务：在已有模组 <目标模组目录> 中修改 <目标功能>。
参考文档：docs/AgentRules.md、docs/Manifest.md、docs/Content.md、docs/Recipes.md、docs/ReferenceFields.md，以及 docs/Mechanics.md 中对应的机制页。

约束：
- 先阅读现有 mod.json 和目标条目，列出 baseline；不要覆盖用户未授权文件。
- 只改与任务相关的文件；新增 id 与已有 id 冲突时先停下说明。
- 需要跨包改动时按 Content.md 的 add/patch/replace/remove 权限处理；不要用整文件覆盖绕过补丁规则。
- 修改后运行 python modkit.py check <目标模组目录>；说明每个改动对应的机制与字段依据。
```

### 3. 机制与数值咨询

适用：解释装甲、弹道、武器、动力、散热、电力、乘员或经营机制，给出可执行调参方向。

```text
问题：<描述现象或想调整的数值，例如：坦克爬坡掉速、散热器不转、APFSDS 跳弹>
目标游戏版本：0.81.1
先读：docs/Mechanics.md 找到所属系统、分类与子分类；再读对应机制页和 docs/ReferenceFields.md。
如果文档不足以确认，按 docs/AgentUnpack.md 的查证路径检查本地游戏包；不要凭模型记忆补全字段或常数。
输出：
1. 结论与涉及的机制链路；
2. 对应字段/条目和可行写法；
3. 不能通过数据包或 API 2 修改的部分；
4. 需要回到游戏内验证的现象。
```

### 4. 字段、报错与兼容性排查

适用：`字段无效`、`缺少 data.xxx`、`资源缺失`、旧版本迁移或联机失败。

```text
现象：<粘贴完整报错或失败步骤>
目标游戏版本：0.81.1
先读：docs/ReferenceFields.md、docs/Debugging.md、docs/Compatibility.md、docs/AgentRules.md。
检查顺序：
- 字段是否存在、类型/范围/枚举是否符合 0.81.1；
- base/template/资源路径与命名空间是否符合 Content.md；
- 是否需要 API 2、是否用了已弃用的旧设计内容；
- 联机限制或 ModKit 与游戏内校验差异。
不要只给猜测；无法确认时给出本地查证命令和要核对的真实文件。
```

### 5. API 2 设备与 Lua

适用：独立导弹与发射架、设备、组件、服务、事件与 Lua 脚本。

```text
目标游戏版本：0.81.1
任务：为 <目标模组目录> 新增 API 2 <设备/组件/事件/导弹>，功能为 <目标功能>。
先读：docs/Api2.md、docs/Api2Recipes.md、docs/AgentRules.md、docs/ReferenceFields.md，以及 docs/Mechanics.md 中对应系统页。
要求：
- 声明正确的 api_version/schema_version 与所需 capabilities；
- 条目只能来自本包命名空间；字段满足 0.81.1 校验与预算上限；
- 写清脚本入口、参数默认值、enabled/online 语义与联机限制；
- 运行 python modkit.py check <目标模组目录>，并列出进游戏实际触发验证的步骤。
```

### 6. 本地拆包与版本核验

适用：文档未覆盖的默认值、原版资源路径、报错分支或版本差异核对。

```text
目标游戏版本：0.81.1
问题：<需要查证的字段、报错、默认值或行为>
先确认：本机游戏安装目录 <路径>；已有拆包产物 <目录>（没有则先按 docs/UnpackManual.md 生成）。
先读：docs/GamePackageFormat.md、docs/AgentUnpack.md、docs/AgentRules.md。
要求：
- 只在仓库和模组目录之外的临时目录生成产物，完整反编译与分析清单只留本地，不提交、不公开；
- 用本地 fields.json、官方内置包或反编译脚本给出证据路径与行号，但公开文档只写机制结果，不写函数级细节或脚本清单；
- 区分直接证据与推断，不修改游戏安装目录，不把原版产物放进模组；
- 最后给出回到 ModKit 与游戏内验证的步骤。
```

### 7. 打包、发布与升级检查

适用：发布前自检、版本位选择、更新说明与兼容性确认。

```text
目标游戏版本：0.81.1
任务：为 <目标模组目录> 做发布前检查并准备 <版本号> 发布说明。
先读：docs/AgentRules.md、docs/PackagingRules.md、docs/ReleaseWorkflow.md、docs/Compatibility.md、docs/ReferenceFields.md。
执行：
- 运行 python modkit.py check <目标模组目录> 与 python modkit.py pack <目标模组目录> --out <输出目录>；
- 核对 mod.json、资源路径、版本位、依赖与旧版本迁移；
- 检查包内没有拆包产物、原版脚本或未授权文件；
- 输出发布说明草稿、校验结果和需要在游戏内复测的项目。
```

### 8. 文档维护与版本更新

适用：游戏更新后维护本仓库文档。

```text
目标游戏版本：<新版本号>
任务：更新《装甲工程师》模组开发文档基线。
要求：
- 直接复用本地保留的完整反编译产物做新旧版本 diff，不需要每次重新拆包；把发生变化的脚本逐一读完并对照实际改动，不得只凭批量 diff 或未读脚本就宣称数据未调整。
- 公开文档只写机制结果与接口效果，不写函数名、内部调用链、脚本路径或逐脚本条目；完整反编译和分析清单仅保留本地。
- 只修改受影响页面的内容与版本号/基线；禁止对全站做“旧版本号 → 新版本号”的批量盲替换。
- 同步更新 docs/Directory.md、docs/Mechanics.md（机制专题或系统归属未变时无需改动）、README 导航与 CHANGELOG，并保持页面链接有效。
- 运行 python Tools/BuildSite.py，确认构建成功、无未解析链接和失效锚点。
```

## 与常规开发页面的连接方式

- 提示词模板中的“参考文档”全部指向常规模组开发页面，生成结果直接写入常规模组的 `mod.json`、`content/`、`patches/`、`scripts/` 与包内资源。
- 机制问题先通过[机制界面](Mechanics.md)定位到系统、分类与细分机制，再进入对应机制专题页；公开页面不提供脚本条目或函数级说明，字段细节回到[条目类型与字段速查](ReferenceFields.md)。
- 拆包与本地核验已归入“模组流程”，用于补充证据，不替代 ModKit 与游戏内验证。
- 需要接文档上下文时参考[机器可读入口参考](AgentExports.md)；需要约束边界时先读[AI Agent 约束与边界](AgentRules.md)。
