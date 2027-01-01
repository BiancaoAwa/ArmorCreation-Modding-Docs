# AI Agent 机器可读入口

本页说明《装甲工程师》（ArmorCreation，简称 AC）文档站为 AI Agent 准备的机器可读文件：它们在哪、包含什么、怎么读取。版本基线为游戏 `0.80.0`。

## 可用入口

文档站每次构建由 `Tools/BuildSite.py` 在 `site/` 根目录生成以下文件，线上地址对应 `https://biancaoawa.github.io/ArmorCreation-Modding-Docs/`：

| 文件 | 线上路径 | 内容 | 适合场景 |
| --- | --- | --- | --- |
| 摘要入口 | `/llms.txt` | 站点标题、版本、分组、逐页标题/描述与链接、机器可读文件列表 | 先让 Agent 快速了解文档结构并选择页面 |
| 全量正文 | `/llms-full.txt` | 按导航顺序拼接的全部文档 Markdown 原文，带来源注释 | 离线阅读、全文检索、构建知识库或嵌入向量库 |
| 搜索索引 | `/search-index.json` | 每页的 `title`、`group`、`url`、`text` 字段 | 本地关键词检索，先定位页面再读正文 |
| Agent 维护说明 | 仓库根目录 `AGENTS.md` | 文档仓库写作规范、构建验证方式与拆包边界 | 让 Agent 修改本仓库文档时遵守约定 |

对应链接：

- <https://biancaoawa.github.io/ArmorCreation-Modding-Docs/llms.txt>
- <https://biancaoawa.github.io/ArmorCreation-Modding-Docs/llms-full.txt>
- <https://biancaoawa.github.io/ArmorCreation-Modding-Docs/search-index.json>
- <https://github.com/BiancaoAwa/ArmorCreation-Modding-Docs/blob/main/AGENTS.md>

## 搜索索引结构

`search-index.json` 是数组，每项对应一个文档页：

```json
{
  "title": "条目类型与字段速查",
  "group": "清单与内容规范",
  "url": "docs/ReferenceFields.html",
  "text": "本页列出全部条目类型与字段规则……"
}
```

本地检索示例：

```python
import json

pages = json.load(open("search-index.json", encoding="utf-8"))
query = "durability"
hits = [page for page in pages if query in page["text"]]
for page in hits:
    print(page["title"], page["url"])
```

## 推荐读取策略

不要一开始就把 `/llms-full.txt` 全部塞进上下文；绝大多数任务只需要少数几页：

1. **先读入口**：请求 `/llms.txt`，根据分组和描述选 2~4 个相关页面。
2. **再定位页面**：用 `/search-index.json` 按字段名、条目类型或报错关键词筛选，得到 `url`。
3. **读原文或页面**：优先读取对应 Markdown 原文或渲染页；需要拆分时再读 `llms-full.txt` 中对应段。
4. **核对本地真值**：文档没有覆盖的字段、默认值、报错或资源路径，按 [AI Agent 拆包与接口查证](AgentUnpack.md) 查本地游戏。
5. **按流程执行**：真正修改模组时，按 [AI Agent 工作流](AgentWorkflow.md) 的闭环与边界执行。

## 使用限制

- 这些文件是文档的只读投影，不包含游戏运行期状态，也不能替代 `modkit.py check` 与游戏内验证。
- 文档规则基线固定为 `0.80.0`；本机游戏版本不同时，先看[兼容性与版本边界](Compatibility.md)。
- `/search-index.json` 的 `text` 是去标签后的纯文本，可能丢失表格列对齐与代码块结构；精确规则与示例请回到对应页面。
- `site/` 是构建产物且不提交到 Git，不要手动编辑；修改 `docs/`、导航或构建脚本后重新运行 `python Tools/BuildSite.py` 生成。
