# 机器可读入口参考

本页是《装甲工程师》（ArmorCreation，简称 AC）文档站机器可读输出的**客观结构与使用限制**参考。版本基线为游戏 `0.81.0`。如何把这些入口接入 Agent 上下文属于操作流程，见 [AI Agent 工作流](AgentWorkflow.md)。

## 可用入口

文档站每次构建由 `Tools/BuildSite.py` 在 `site/` 根目录生成以下文件，线上基址为 `https://biancaoawa.github.io/ArmorCreation-Modding-Docs/`：

| 文件 | 线上路径 | 内容 |
| --- | --- | --- |
| 摘要入口 | `/llms.txt` | 站点标题、版本、文档分组、逐页标题/描述/链接，以及机器可读文件列表 |
| 全量正文 | `/llms-full.txt` | 按导航顺序拼接的全部文档 Markdown 原文，每页前带 `docs/<Name>.md | 分组 | 标题` 来源注释 |
| 搜索索引 | `/search-index.json` | 每页的 `title`、`group`、`url` 与纯文本 `text` 字段 |
| Agent 维护说明 | 仓库根目录 `AGENTS.md` | 文档仓库写作规范、构建验证方式与拆包边界 |

对应链接：

- <https://biancaoawa.github.io/ArmorCreation-Modding-Docs/llms.txt>
- <https://biancaoawa.github.io/ArmorCreation-Modding-Docs/llms-full.txt>
- <https://biancaoawa.github.io/ArmorCreation-Modding-Docs/search-index.json>
- <https://github.com/BiancaoAwa/ArmorCreation-Modding-Docs/blob/main/AGENTS.md>

## 搜索索引结构

`search-index.json` 是 JSON 数组，每个元素对应一个文档页，字段固定为：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `title` | string | 页面标题，对应导航标题 |
| `group` | string | 页面所属导航分组名 |
| `url` | string | 相对站点根目录的页面路径，例如 `docs/ReferenceFields.html` |
| `text` | string | 由页面 HTML 去标签并压缩空白后的纯文本 |

单条示例：

```json
{
  "title": "条目类型与字段速查",
  "group": "清单与内容规范",
  "url": "docs/ReferenceFields.html",
  "text": "本页列出全部条目类型与字段规则……"
}
```

## 生成方式与更新时机

- 三个文件都由 `Tools/BuildSite.py` 在每次构建时从 `docs/` 与 `README.md` 重新生成，内容与当次构建的导航顺序一致。
- `llms.txt` 与 `llms-full.txt` 中的站点链接使用固定线上基址 `SITE_URL`；本地预览生成的 `site/` 中链接仍指向线上地址。
- `site/` 是构建产物并被 `.gitignore` 忽略；修改 `docs/`、导航或构建脚本后运行 `python Tools/BuildSite.py` 重新生成，不要手动编辑 `site/`。
- 新增文档页时，页面必须加入 `Tools/BuildSite.py` 的 `NAV_GROUPS` 才会进入 HTML、搜索索引与两个 `llms` 文件。

## 限制

- 这些文件是文档的只读投影，不包含游戏运行期状态，不能替代 `modkit.py check` 与游戏内验证。
- 规则基线固定为 `0.81.0`；本机游戏版本不同时，先看[兼容性与版本边界](Compatibility.md)。
- `search-index.json` 的 `text` 是去标签后的纯文本，会丢失表格列对齐、代码块结构与部分标点；精确规则与示例以对应页面为准。
- `llms-full.txt` 保留 Markdown 原文中的相对链接写法（如 `[字段速查](ReferenceFields.md)`），脱离文档目录单独使用时需要按页面所在路径解析。
- 这些文件仅覆盖本仓库文档，不包含拆包得到的原版数据或脚本；本地研究产物按[手动拆包教程](UnpackManual.md)单独保存。
