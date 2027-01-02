# AGENTS.md

面向 AI Agent 与自动化文档维护者的仓库说明。人类作者同样适用。

## 仓库职责

- 本仓库是《装甲工程师》（ArmorCreation，简称 AC）的模组开发文档站，规则基线为游戏 `0.84.0`。
- `docs/*.md` 是正文唯一来源；`site/` 由 `Tools/BuildSite.py` 生成且被 `.gitignore` 忽略，不要手改或提交 `site/`。
- 公开文档只写机制结果、数值口径、接口效果与模组可见行为；不得发布反编译源码、内部函数、逐脚本条目、脚本路径/继承/规模清单或自动生成的脚本页面。完整反编译产物与本地分析清单只保留在本机，不提交到本仓库。
- `Tools/BuildSite.py` 同时生成 `search-index.json`、`llms.txt` 与 `llms-full.txt`；导航页面来自其中的 `NAV_GROUPS`。搜索索引包含每页的 `keywords` 与 `headings`，页面底部渲染可点击的关键词索引栏。
- 42 个常规与专题页面的关键词表位于 `Tools/SearchKeywords.json`（键为页面名）；165 个细分机制独立页面的入口、所属层级、摘要与关键词位于 `Tools/MechanismPages.json`。新增或重命名常规页面时必须同步更新 `SearchKeywords.json`，新增或重命名机制条目时必须同步更新 `MechanismPages.json`，构建会检查每页是否存在配置。
- 公开站点：<https://biancaoawa.github.io/ArmorCreation-Modding-Docs/>。

## 写作与规范

- 面向读者的正文使用中文，先给结论再给规则和示例；不写内部推理过程、资料来源说明或待办。
- 不编造字段、报错文案或校验规则。涉及游戏行为时，以 `0.84.0` 实际接口为准，并与 `docs/ReferenceFields.md`、`docs/Compatibility.md` 保持一致。
- 文档通用化：示例包统一用 `example.*`、`other.*`；`awa.armor` 只作为真实第三方示例，不把任何单一模组写成框架前提。
- 区分游戏强制规则与作者建议：目录组织、版本位选择、发布和检查流程写为建议；游戏校验与运行期行为写为规则。
- 文件名与文本文件使用 PascalCase，不加编号或版本前缀；游戏固定文件名（`mod.json`、`profiles.json`、`search-index.json` 等）和固定目录名（`content/`、`patches/`、`scripts/`）保持原样。
- 页内链接用相对路径的 `.md` 文件（如 `[字段速查](ReferenceFields.md)`）；构建时会校验链接与跨页锚点，不要写失效链接。
- 新增页面时同步更新：`Tools/BuildSite.py` 的 `NAV_GROUPS`、`README.md` 导航表、`docs/Directory.md` 分组表与按任务索引、`CHANGELOG.md`；需要时补充 `docs/Faq.md`。
- 机制层级为“系统 → 分类 → 细分机制”，细分机制名称与分类结构记录在 `Tools/MechanismTaxonomy.json`；该文件只允许放公开的机制名称，不得写入脚本名、路径、继承关系或函数统计。每个细分机制对应 `docs/Mech*.md` 独立页面，由 `Tools/MechanismPages.json` 注册入口与关键词；机制界面保留树状导航与简短引导句，完整规则与数值写在独立条目页。
- 机制页与细分机制说明不写函数名、内部调用链、脚本文件路径或逐脚本条目；本地需要核对源码时使用本机反编译产物，公开页面只保留面向模组作者的机制结果。
- 脚本、JSON 与命令行示例必须可直接复制执行或解析；修改示例与字段时同时核对 `examples/` 下两套示例包。
- 文本与文件规范以 `docs/Directory.md` 的“文档约定”为准；产物保持维基百科 Vector 风格与主题色 `#858177`。

## 目录结构

```text
docs/                 Markdown 正文
examples/             可直接交给 ModKit check 的示例包
Tools/BuildSite.py    构建站点、搜索索引、llms.txt 与 llms-full.txt
Tools/SearchKeywords.json    常规与专题页面的关键词索引配置
Tools/MechanismTaxonomy.json  公开的机制系统/分类/细分机制名称表（不含脚本信息）
Tools/MechanismPages.json     细分机制独立页面的入口、层级、摘要与关键词注册表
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

   构建必须成功，输出的页数应与 `NAV_GROUPS` 页面数加首页一致，且无未解析链接报错。
   游戏版本更新时先用本机完整反编译产物做版本 diff；不要重新生成或提交逐脚本页面，公开文档只更新机制结果与受影响页面。
3. 如改动了 JSON 示例或新增文档页，检查新页的站内链接、文件生成与 `site/llms.txt`、`site/llms-full.txt` 是否包含该页。
4. 不要提交 `site/`、临时测试目录或解包产物；提交信息简明描述改动，推送 `main` 后确认 GitHub Actions Pages 工作流成功。

## AI Agent 与拆包边界

- `Tools/UnpackGame.py` 与 `Tools/DecodeGameScripts.py` 只用于本地版本兼容性研究，默认输出放在仓库外的临时目录，不要提交进本仓库。
- 不得修改用户原始游戏安装目录、`ArmorCreation.exe` 或 `ArmorCreation.pck`；提取的原版脚本、数据、模型、贴图、音频不得打包进发布的模组或文档仓库。
- 解码出的 `.gd.txt` 是 token 级伪源码，只用于检索字段名、常量和接口逻辑，不保证可编译；不要把它当作官方源码或活动模组内容发布。
- 面向 AI Agent 的公开说明见 `docs/AgentSupport.md`（AI Agent 界面：文档 + 提示词）、`docs/AgentRules.md`、`docs/AgentExports.md`、`docs/AgentWorkflow.md`；拆包资料 `docs/GamePackageFormat.md`、`docs/AgentUnpack.md`、`docs/UnpackManual.md` 归入站点“模组流程”；机制页聚合入口为 `docs/Mechanics.md`。机器可读入口由构建产物提供：`/llms.txt`、`/llms-full.txt`、`/search-index.json`。
