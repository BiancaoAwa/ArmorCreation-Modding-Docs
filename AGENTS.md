# AGENTS.md

面向 AI Agent 与自动化文档维护者的仓库说明。人类作者同样适用。

## 仓库职责

- 本仓库是《装甲工程师》（ArmorCreation，简称 AC）的模组开发文档站，规则基线为游戏 `0.81.1`。
- `docs/*.md` 是正文唯一来源；`site/` 由 `Tools/BuildSite.py` 生成且被 `.gitignore` 忽略，不要手改或提交 `site/`。
- `Tools/BuildScriptCatalog.py` 扫描本地反编译目录，用显式规则表生成 `Tools/ScriptCatalog.json`、`docs/Mechanics.md` 与每条反编译脚本的独立空壳页（`docs/*.md`）；分类规则改动后先运行该脚本。
- `Tools/BuildSite.py` 同时生成 `search-index.json`、`llms.txt` 与 `llms-full.txt`；导航页面来自其中的 `NAV_GROUPS`，脚本空壳页从 `Tools/ScriptCatalog.json` 自动加入构建与搜索索引（不加入侧栏）。搜索索引包含每页的 `keywords` 与 `headings`，页面底部渲染可点击的关键词索引栏。
- 42 个常规与专题页面的关键词表位于 `Tools/SearchKeywords.json`（键为页面名）；新增或重命名常规页面时必须同步更新该表，脚本条目关键词由 `Tools/BuildScriptCatalog.py` 自动生成。
- 公开站点：<https://biancaoawa.github.io/ArmorCreation-Modding-Docs/>。

## 写作与规范

- 面向读者的正文使用中文，先给结论再给规则和示例；不写内部推理过程、资料来源说明或待办。
- 不编造字段、报错文案或校验规则。涉及游戏行为时，以 `0.81.1` 实际接口为准，并与 `docs/ReferenceFields.md`、`docs/Compatibility.md` 保持一致。
- 文档通用化：示例包统一用 `example.*`、`other.*`；`awa.armor` 只作为真实第三方示例，不把任何单一模组写成框架前提。
- 区分游戏强制规则与作者建议：目录组织、版本位选择、发布和检查流程写为建议；游戏校验与运行期行为写为规则。
- 文件名与文本文件使用 PascalCase，不加编号或版本前缀；游戏固定文件名（`mod.json`、`profiles.json`、`search-index.json` 等）和固定目录名（`content/`、`patches/`、`scripts/`）保持原样。
- 页内链接用相对路径的 `.md` 文件（如 `[字段速查](ReferenceFields.md)`）；构建时会校验链接与跨页锚点，不要写失效链接。
- 新增页面时同步更新：`Tools/BuildSite.py` 的 `NAV_GROUPS`、`README.md` 导航表、`docs/Directory.md` 分组表与按任务索引、`CHANGELOG.md`；需要时补充 `docs/Faq.md`。
- 反编译脚本分类规则集中在 `Tools/BuildScriptCatalog.py` 的 `RULES` 中，按系统 → 分类 → 子分类维护；脚本条目页只放自动提取的路径/继承/规模信息，正文待写，不与无关脚本合并。
- 脚本、JSON 与命令行示例必须可直接复制执行或解析；修改示例与字段时同时核对 `examples/` 下两套示例包。
- 文本与文件规范以 `docs/Directory.md` 的“文档约定”为准；产物保持维基百科 Vector 风格与主题色 `#858177`。

## 目录结构

```text
docs/                 Markdown 正文
examples/             可直接交给 ModKit check 的示例包
Tools/BuildScriptCatalog.py  反编译脚本分类、机制树与空壳页生成（需要本地 decompiled_0811）
Tools/BuildSite.py    构建站点、搜索索引、llms.txt 与 llms-full.txt
Tools/SearchKeywords.json    常规与专题页面的关键词索引配置
Tools/UnpackGame.py   只读提取 ArmorCreation.pck（0.81.0+）或 ArmorCreation.exe 内嵌 PCK（≤0.80.0）
Tools/DecodeGameScripts.py  解码 *.gddec.bin 令牌缓冲为伪源码
Tools/SiteAssets/     站点 CSS、JS、图标
AGENTS.md             本文件
```

## 修改与验证

1. 先检查 `git status`，只改与当前任务相关的文件，不覆盖用户未提交的改动。
2. 修改后在仓库根目录运行：

   ```bash
   python Tools/BuildSite.py
   ```

   构建必须成功，输出的页数应与 `NAV_GROUPS` 页面数、`Tools/ScriptCatalog.json` 脚本条目数加首页一致，且无未解析链接报错。
   修改反编译分类时，先用本地 `decompiled_0811` 运行 `python Tools/BuildScriptCatalog.py` 重新生成清单与机制树，再运行 `python Tools/BuildSite.py`。
3. 如改动了 JSON 示例或新增文档页，检查新页的站内链接、文件生成与 `site/llms.txt`、`site/llms-full.txt` 是否包含该页。
4. 不要提交 `site/`、临时测试目录或解包产物；提交信息简明描述改动，推送 `main` 后确认 GitHub Actions Pages 工作流成功。

## AI Agent 与拆包边界

- `Tools/UnpackGame.py` 与 `Tools/DecodeGameScripts.py` 只用于本地版本兼容性研究，默认输出放在仓库外的临时目录，不要提交进本仓库。
- 不得修改用户原始游戏安装目录、`ArmorCreation.exe` 或 `ArmorCreation.pck`；提取的原版脚本、数据、模型、贴图、音频不得打包进发布的模组或文档仓库。
- 解码出的 `.gd.txt` 是 token 级伪源码，只用于检索字段名、常量和接口逻辑，不保证可编译；不要把它当作官方源码或活动模组内容发布。
- 面向 AI Agent 的公开说明见 `docs/AgentSupport.md`（AI Agent 界面：文档 + 提示词）、`docs/AgentRules.md`、`docs/AgentExports.md`、`docs/AgentWorkflow.md`；拆包资料 `docs/GamePackageFormat.md`、`docs/AgentUnpack.md`、`docs/UnpackManual.md` 归入站点“模组流程”；机制页聚合入口为 `docs/Mechanics.md`。机器可读入口由构建产物提供：`/llms.txt`、`/llms-full.txt`、`/search-index.json`。
