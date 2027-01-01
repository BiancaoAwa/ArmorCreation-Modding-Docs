# AI Agent 工作流

本页是让 AI Agent 参与《装甲工程师》（ArmorCreation，简称 AC）模组开发的**流程教程**，规则基线为游戏 `0.81.0`。动手前必须先遵守 [AI Agent 约束与边界](AgentRules.md)；字段查证方法见 [AI 与拆包查证](AgentUnpack.md)，人工拆包步骤见[手动拆包教程](UnpackManual.md)。

## 闭环流程

AI Agent 适合执行“查规则 → 生成文件 → 静态校验 → 按报错迭代”的闭环：

1. **确认版本与目标**
   - 确认目标游戏版本为 `0.81.0`（或实际本机版本，并查阅[兼容性与版本边界](Compatibility.md)）。
   - 明确条目类型：纯数据（API 1）、资源与地图，或 API 2 / Lua 设备与组件。
   - 先读[文档目录](Directory.md)、[快速开始](GettingStarted.md)与[条目类型与字段速查](ReferenceFields.md)。

2. **核对字段与依赖**
   - 字段定义查[条目类型与字段速查](ReferenceFields.md)；数值口径与示例查[护甲、复合装甲与附加板](ArmorCompositePlate.md)与[常见做法](Recipes.md)。
   - 原版 id 查[原版 core id 速查](CoreIds.md)，或按[AI 与拆包查证](AgentUnpack.md)在本地 `mods/fields.json`、官方内置包中确认。
   - 跨包引用、补丁或服务引用先核对[内容条目](Content.md)的命名空间与 `dependencies` 权限；边界要求见 [AI Agent 约束与边界](AgentRules.md)。

3. **生成最小变更**
   - 只创建目标模组目录内的 `mod.json`、`content/`、`patches/`、`scripts/`（Lua）与必要的包内资源。
   - 复制示例时同步替换包 id、条目 id、文件名和资源路径，避免把示例包 id 留在产物里。
   - 不覆盖用户已有文件；需要改动已有条目时先说明影响范围并遵循补丁权限。

4. **静态校验**
   - 运行 `python modkit.py check <mod目录>`。
   - 检查所有 JSON 可解析、资源文件存在、图片/音频/模型符合[资源与模型规范](AssetsAndResources.md)。
   - 检查版本规则、`api_version`/`schema_version`、配置项类型与跨包引用；规则细节见[打包格式与包体规则](PackagingRules.md)。

5. **进游戏验证**
   - 完全退出并重启游戏；查看 **MOD 管理器 → 开发者** 的 `errors`。
   - 脚本、设备、事件与配置项要实际触发一次，不要只看加载成功。
   - 带 Lua 或活动设备组件的包不能联机；离线验证通过后再确认联机边界。

6. **整理结果**
   - 向用户列出改动文件、关键字段来源、执行的检查与结果。
   - 如果发现文档缺漏或与当前版本不符，记录具体字段、来源路径和版本，再按仓库 `AGENTS.md` 修订文档，不把猜测写成规则。

## 什么时候让 Agent 去拆包

遇到以下情况不要靠模型猜，按 [AI 与拆包查证](AgentUnpack.md) 查本地游戏（首次按[手动拆包教程](UnpackManual.md) 准备产物）：

- 文档没有列出某个字段是否存在、类型或默认值。
- 需要确认某条报错文案由哪段校验触发。
- 要查原版内置条目的完整写法或默认回退。
- 要确认 `res://assets/...` 原版资源路径、命名或模型/音频是否存在。
- 需要理解加载顺序、继承、配置替换或运行期行为的细节。

简单字段与规则优先查文档；拆包是补充证据，不是替代文档。

## 任务说明模板

给 AI Agent 下发任务时，把版本、目标目录、参考页面与验收方式写清：

```text
目标游戏版本：0.81.0
任务：<例如：为装甲包 example.pack 新增一种复合装甲材料与 100 mm 附加板>
目标模组目录：<路径>
参考文档：docs/AgentRules.md、docs/Directory.md、docs/ReferenceFields.md、docs/ArmorCompositePlate.md
允许修改：<目标目录/文件范围>
不要修改：游戏安装目录、其他模组、仓库临时研究目录
约束：
- 遵守 docs/AgentRules.md 的边界；新增条目只使用当前包命名空间，跨包引用按文档声明依赖。
- 字段与校验以 0.81.0 为准；不确定时先按 docs/AgentUnpack.md 查本地游戏，或列出待确认项。
- 不把拆包产物、原版脚本或原版资源放进模组。
验收：
- python modkit.py check <mod目录> 通过。
- 列出改动文件、关键字段来源与校验结果。
```

## 常见失败模式

| 现象 | 常见原因 | 处理 |
| --- | --- | --- |
| Agent 生成了文档里没有的字段 | 模型按其他游戏或旧版本记忆补全 | 停止猜字段，查 `ReferenceFields.md` 与本地 `mods/fields.json` |
| `modkit.py check` 通过但游戏报错 | ModKit 静态规则滞后或缺少运行期检查 | 以当前版本游戏开发者面板 `errors` 为准并回查源码/文档 |
| 复制示例后加载失败 | 包 id、条目 id、目录名或依赖没一起改 | 检查 `mod.json` 的 `id` 与安装目录名、条目命名空间、依赖声明 |
| 资源缺失 | 路径写绝对路径、含 `..` 或文件没复制进包 | 按[资源与模型规范](AssetsAndResources.md)检查包内相对路径与扩展名 |
| 带脚本的包无法联机 | 脚本或活动设备组件只允许离线 | 保留为离线包，或移除脚本/活动组件后另做联机版本 |
| 发布前自检或模板不知怎么写 | 把建议当成了游戏规则，或缺少步骤清单 | 强制规则看[打包格式与包体规则](PackagingRules.md)，模板与检查清单看[发布流程与模板](ReleaseWorkflow.md) |
