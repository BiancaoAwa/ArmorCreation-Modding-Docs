# 打包与发布总览

本主题拆成两个页面，分别收录客观规则与作者流程建议：

| 页面 | 类型 | 内容 |
| --- | --- | --- |
| [打包格式与包体规则](PackagingRules.md) | 规则 | ModKit 接口、`.aemod` / `.aemodpack` 结构、包体与文件限制、导入行为、版本字段格式 |
| [发布流程与模板](ReleaseWorkflow.md) | 流程建议 | 目录组织、版本位选择、整合包导出导入、README/CHANGELOG 模板、发布后更新、发布仓库结构与发布前自检 |

## 快速入口

- 第一次打包：先读[打包格式与包体规则](PackagingRules.md)的 ModKit 与 `.aemod` 结构，再按[发布流程与模板](ReleaseWorkflow.md)的目录组织与自检清单操作。
- 升级版本：格式要求见[打包格式与包体规则](PackagingRules.md)，升位建议与更新步骤见[发布流程与模板](ReleaseWorkflow.md)。
- 安装、升级恢复与 `profiles.json` 行为：[加载、安装与生命周期](LoadOrderAndLifecycle.md)。
- 清单字段：[mod.json 清单](Manifest.md)。

## 拆包与本地核验

核实本机游戏版本、原版字段、默认值或资源路径时，使用“模组流程”里的拆包文档：

- 先看格式与产物可信度：[游戏包与脚本格式](GamePackageFormat.md)。
- 亲手提取、解码与检索：[手动拆包教程](UnpackManual.md)。
- 让 AI Agent 把拆包结果当作证据使用：[AI 与拆包查证](AgentUnpack.md)。

## 快速命令

```text
python modkit.py check <mod目录>
python modkit.py pack  <mod目录> --out dist/
```

命令参数与各命令作用见[打包格式与包体规则](PackagingRules.md)。
