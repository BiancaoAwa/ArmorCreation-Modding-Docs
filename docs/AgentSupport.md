# AI Agent 支持总览

本页是《装甲工程师》（ArmorCreation，简称 AC）AI Agent 相关内容的导航入口。版本基线为游戏 `0.81.1`。相关页面按**客观规则/参考**与**原理说明/教程流程**分开，避免把必须满足的规则和作者操作步骤混在一起。

## 页面分工

| 页面 | 类型 | 内容 | 什么时候读 |
| --- | --- | --- | --- |
| [AI Agent 约束与边界](AgentRules.md) | 规则 | 模组内容边界、权限约束、本地研究边界、版本与证据规则 | 让 Agent 动手前必须读 |
| [机器可读入口参考](AgentExports.md) | 参考 | `/llms.txt`、`/llms-full.txt`、`/search-index.json` 与 `AGENTS.md` 的结构、生成方式与限制 | 接文档上下文或做检索时 |
| [游戏包与脚本格式](GamePackageFormat.md) | 规则 | PCK 独立/内嵌布局、GDC/GDSC 与令牌缓冲结构、拆包产物布局与证据类型 | 想理解拆包到底拆了什么、结果可信度如何时 |
| [AI 与拆包查证](AgentUnpack.md) | 说明 | AI 为什么需要拆包、问题与证据源映射、Agent 查证方法与上下文控制 | 想知道“AI 怎么和拆包挂钩”时 |
| [手动拆包教程](UnpackManual.md) | 教程 | 准备、安装依赖、提取、脚本解码、手动检索、全资源导出与清理 | 人要亲手拆包或核对产物时 |
| [AI Agent 工作流](AgentWorkflow.md) | 教程 | 从读文档、生成模组到 ModKit 与游戏内验证的步骤、任务模板和失败模式 | 准备让 Agent 写或改模组时 |

维护文档仓库本身时，先读仓库根目录的 [AGENTS.md](https://github.com/BiancaoAwa/ArmorCreation-Modding-Docs/blob/main/AGENTS.md)。

## AI 为什么需要拆包

一句话：**模型记忆会猜错字段和规则，拆包提供当前版本的本地事实来源，让 Agent 先检索再生成，而不是凭空补全。**

- 通用模型没有 `0.81.1` 的完整字段表，容易把别的游戏或旧版本的字段、默认值、枚举、报错套过来。
- 文档覆盖规则与常用示例，但不一定写明每条校验分支、默认值或原版资源路径；这些可以从 `mods/fields.json`、官方内置包和脚本伪源码中查证。
- 拆包不参与模组运行，也不让 AI 修改游戏程序；查到的结论仍要回到 ModKit 与游戏内验证。

完整的因果链、证据源对照表和检索方法见 [AI 与拆包查证](AgentUnpack.md)；动手步骤见[手动拆包教程](UnpackManual.md)。

## 推荐阅读路径

- **让 Agent 写模组**：[AI Agent 约束与边界](AgentRules.md) → [AI Agent 工作流](AgentWorkflow.md)；需要查本地真值时转到[AI 与拆包查证](AgentUnpack.md)。
- **人工手动拆包**：[手动拆包教程](UnpackManual.md) → [游戏包与脚本格式](GamePackageFormat.md)。
- **把文档接入 Agent**：[机器可读入口参考](AgentExports.md) → [AI Agent 工作流](AgentWorkflow.md)。
- **先了解基础规则**：[文档目录](Directory.md) → [条目类型与字段速查](ReferenceFields.md)。
