#!/usr/bin/env python3
"""Build the static documentation site for GitHub Pages."""

from __future__ import annotations

import hashlib
import html
import json
import posixpath
import re
import shutil
import subprocess
from pathlib import Path

import markdown
from pygments.formatters import HtmlFormatter


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
SITE_TITLE = "装甲工程师模组开发文档"
SITE_DESC = "面向《装甲工程师》（ArmorCreation）模组作者与 AI Agent 的中文文档，对应游戏 0.81.1。"
SITE_URL = "https://biancaoawa.github.io/ArmorCreation-Modding-Docs"
REPO_URL = "https://github.com/BiancaoAwa/ArmorCreation-Modding-Docs"

def page(name: str, title: str, desc: str) -> dict:
    return {"kind": "page", "name": name, "title": title, "desc": desc}


def branch(title: str, children: list[dict]) -> dict:
    return {"kind": "branch", "title": title, "children": children}


NAV_GROUPS = [
    (
        "模组流程",
        [
            branch(
                "入门与导览",
                [
                    page("Directory", "文档目录", "全站分组索引、推荐学习路径、按任务找文档与文档约定。"),
                    page("GettingStarted", "快速开始", "API 1 / API 2 区别、安装目录与最小护甲模组。"),
                    page("Walkthrough", "完整实战", "从零制作带配置项的装甲包：材料、复合层、附加板、发布与升级。"),
                ],
            ),
            branch(
                "模组基础与规范",
                [
                    page("Manifest", "mod.json 清单", "必填与可选字段、版本规则、依赖、加载顺序、配置项。"),
                    page("Content", "内容条目", "content / patches 扫描、add/patch/replace/remove、命名空间、继承与运行规则。"),
                    page("ReferenceFields", "条目类型与字段速查", "全部 type 按系统分类、字段类型、通用规则、关键校验与错误定位。"),
                    page("Recipes", "常见做法", "新增材料、引用外部材料、150 mm 上限复合结构、附加板、跨模组补丁与配置。"),
                ],
            ),
            branch(
                "脚本与扩展",
                [
                    page("Api2", "API 2 与 Lua", "能力声明、条目契约、内置组件、Lua 运行时、返回键与预算。"),
                    page("Api2Recipes", "API 2 实战配方", "独立导弹与发射架、旋转测距仪、事件广播三套完整示例。"),
                ],
            ),
            branch(
                "打包、发布与生命周期",
                [
                    page("ToolsAndRelease", "打包与发布总览", "ModKit 与打包发布主题入口，区分客观规则页与流程建议页。"),
                    page("PackagingRules", "打包格式与包体规则", "ModKit 接口、.aemod / .aemodpack 结构、包体限制、导入规则与版本字段规则。"),
                    page("ReleaseWorkflow", "发布流程与模板", "目录组织、版本位选择、发布说明模板、更新流程、仓库结构与发布前自检建议。"),
                    page("LoadOrderAndLifecycle", "加载、安装与生命周期", "启动加载、profiles.json、升级恢复、组合、存档保护与联机切换。"),
                    page("BlueprintSharing", "车辆蓝图与设计码", ".aev、设计码、PNG 蓝图的格式、体积限制与模组依赖导入规则。"),
                ],
            ),
            branch(
                "拆包与本地核验",
                [
                    page("GamePackageFormat", "游戏包与脚本格式", "PCK、GDC/GDSC、令牌缓冲与拆包产物的客观结构。"),
                    page("UnpackManual", "手动拆包教程", "准备、安装依赖、提取、脚本解码、检索、全资源导出与清理的完整步骤。"),
                    page("AgentUnpack", "AI 与拆包查证", "为什么 AI 需要本地拆包、证据源映射、查证方法与上下文控制。"),
                ],
            ),
            branch(
                "调试与检查",
                [
                    page("Debugging", "调试与常见错误", "诊断入口、profiles.json 引用、报错对照与症状排查。"),
                ],
            ),
        ],
    ),
    (
        "AI Agent",
        [
            branch(
                "入口与提示词",
                [
                    page("AgentSupport", "AI Agent 界面", "文档入口与可复制提示词，直接连接常规模组开发页面。"),
                ],
            ),
            branch(
                "规则与工作流",
                [
                    page("AgentRules", "AI Agent 约束与边界", "模组内容边界、权限约束、本地研究边界、版本与证据规则。"),
                    page("AgentWorkflow", "AI Agent 工作流", "从读文档、生成模组到 ModKit 与游戏内验证的流程、任务模板和失败模式。"),
                ],
            ),
            branch(
                "机器可读导出",
                [
                    page("AgentExports", "机器可读入口参考", "llms.txt、llms-full.txt、search-index.json 与 AGENTS.md 的结构和限制。"),
                ],
            ),
        ],
    ),
    (
        "机制",
        [
            page("Mechanics", "机制界面", "按 30 个系统、165 个子分类聚合全部机制专题与 651 条反编译脚本条目。"),
            branch(
                "装甲与防护",
                [
                    page("ArmorCompositePlate", "护甲、复合装甲与附加板", "armor、composite、plate 的字段、数值口径与示例。"),
                    page("ArmorBallistics", "装甲与弹道结算逻辑", "穿深预算、等效厚度、转正与跳弹、复合层路径、耐久磨损与反应装甲规则。"),
                ],
            ),
            branch(
                "武器、火控与供弹",
                [
                    page("WeaponFireControl", "武器、装填与火控逻辑", "炮族与口径倍径上限、弹种表与弹药缩放、装填与自动装填、测距/稳定器、射击判定与后坐散布。"),
                ],
            ),
            branch(
                "动力、传动与电力",
                [
                    page("MobilityPowertrain", "动力、传动与机动逻辑", "发动机配置与多机权重、散热与油耗、变速箱与主减速比、牵引转向、悬挂与履带接地。"),
                    page("ElectricalPowerSystem", "电力、蓄电池与辅助动力", "车载直流电网、蓄电池组与电压转换、基础发电/附属发电机/APU/牵引降压、负载优先级与降级。"),
                ],
            ),
            branch(
                "散热与热管理",
                [
                    page("CoolingThermalManagement", "散热、液冷回路与热管理", "发动机产热与冷却方式、换热芯体/风扇/水泵/管路/百叶、液冷回路、风量与热平衡。"),
                ],
            ),
            branch(
                "乘员与车内系统",
                [
                    page("CrewStationsCasualtyCare", "乘员、车组与战伤救护", "乘员岗位与副职、姿态工效、设计期站位与武器站效率、伤情/失血/防护、医疗包与自救互救。"),
                ],
            ),
            branch(
                "生涯与企业经营",
                [
                    page("CareerResearchEconomy", "生涯、科技树与经济", "每日时段、企业等级、经营规则预设、科技节点与型号研发费用、research/economy 边界。"),
                    page("ProductionContractsMarket", "生产、合同与市场经营", "样车与登记、工厂产线与材料采购、订单合同验收与交付结算、公开市场与兵工供货。"),
                    page("TrialsExposCompetitionsResearch", "试验、展会、竞赛与自主科研", "试车任务与记录、展会与设计评选、企业竞赛、自主科研项目与经营里程碑。"),
                ],
            ),
            branch(
                "营区与人员生活",
                [
                    page("WorkforceCampMedical", "员工、军营与医疗", "员工岗位与编制、聘任/班次/培训与日薪、营区时段与房间、伤情疗养与退役返聘。"),
                ],
            ),
            branch(
                "世界地图与场景",
                [
                    page("MapAuthoring", "地图与布局", "map 条目、布局 JSON、资源要求、坐标规则与排错。"),
                ],
            ),
            branch(
                "音频与语音",
                [
                    page("VisualsAudioLocale", "视觉、音频与本地内容", "theme、audio、music、voice、crew_look、crew_head、livery 与 LOCAL。"),
                ],
            ),
            branch(
                "资源与开发工具",
                [
                    page("AssetsAndResources", "资源与模型规范", "路径安全、图片、音频、glTF/GLB 限制、assets_redirects 与同步。"),
                ],
            ),
        ],
    ),
    (
        "参考与排错",
        [
            branch(
                "版本与数据",
                [
                    page("CoreIds", "原版 core id 速查", "护甲、机枪、发动机、悬挂、导弹、发射架、APS、装饰件、涂装与科技的原版 id、名称与可用范围。"),
                    page("GameChangelog", "游戏更新日志", "各版本游戏内容与 API 变化、弃用节点和模组迁移影响。"),
                ],
            ),
            branch(
                "兼容与排错",
                [
                    page("Compatibility", "兼容性与版本边界", "0.81.1 支持范围、联机矩阵、存档依赖与旧版本适配。"),
                    page("Faq", "常见问题", "按安装、条目、资源、API 2、联机发布与文档工具分类的问答。"),
                ],
            ),
            branch(
                "术语",
                [
                    page("Glossary", "术语表", "AC、API、条目、继承、LOCAL、capability、ctx、RHA/HHA 等术语。"),
                ],
            ),
        ],
    ),
]

PAGES = []
PAGE_META = {}


def _collect_pages(group_title: str, nodes: list[dict], path: list[str]) -> None:
    for node in nodes:
        if node["kind"] == "page":
            name = node["name"]
            PAGES.append(name)
            PAGE_META[name] = {
                "group": group_title,
                "path": list(path),
                "title": node["title"],
                "desc": node["desc"],
            }
        else:
            _collect_pages(group_title, node["children"], path + [node["title"]])


for _group_title, _nodes in NAV_GROUPS:
    _collect_pages(_group_title, _nodes, [])

BASE_PAGE_COUNT = len(PAGES)
SCRIPT_ENTRIES = []
SCRIPT_PAGE_NAMES = set()
_script_manifest = ROOT / "Tools" / "ScriptCatalog.json"
if _script_manifest.exists():
    _manifest_data = json.loads(_script_manifest.read_text(encoding="utf-8"))
    SCRIPT_ENTRIES = _manifest_data.get("entries", [])
    for _entry in SCRIPT_ENTRIES:
        _name = _entry["page"]
        if _name in PAGE_META:
            raise RuntimeError(f"Script page collides with a regular page: {_name}")
        SCRIPT_PAGE_NAMES.add(_name)
        PAGES.append(_name)
        PAGE_META[_name] = {
            "group": "机制",
            "path": [_entry["system"], _entry["category"], _entry["subcategory"]],
            "title": _entry["title"],
            "desc": f"{_entry['source']}（{_entry['system']} / {_entry['category']} / {_entry['subcategory']}）",
        }

_search_keywords_path = ROOT / "Tools" / "SearchKeywords.json"
CURATED_KEYWORDS = (
    json.loads(_search_keywords_path.read_text(encoding="utf-8"))
    if _search_keywords_path.exists()
    else {}
)


def _dedupe_keywords(words: list[str]) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for word in words:
        word = str(word).strip()
        key = word.lower()
        if word and key not in seen:
            seen.add(key)
            result.append(word)
    return result


PAGE_KEYWORDS: dict[str, list[str]] = {}
for _name in PAGES[:BASE_PAGE_COUNT]:
    if _name not in CURATED_KEYWORDS:
        raise RuntimeError(f"Missing curated keywords for page: {_name}")
    PAGE_KEYWORDS[_name] = _dedupe_keywords(list(CURATED_KEYWORDS[_name]))

for _entry in SCRIPT_ENTRIES:
    _fallback = [
        _entry["source"],
        _entry["title"],
        _entry["system"],
        _entry["category"],
        _entry["subcategory"],
    ]
    PAGE_KEYWORDS[_entry["page"]] = _dedupe_keywords(_entry.get("keywords") or _fallback)

if SCRIPT_ENTRIES and "Mechanics" in PAGE_KEYWORDS:
    _mech_words = list(PAGE_KEYWORDS["Mechanics"])
    for _system in _manifest_data.get("systems", []):
        _mech_words.append(_system["system"])
        for _category in _system.get("categories", []):
            _mech_words.append(_category["category"])
    PAGE_KEYWORDS["Mechanics"] = _dedupe_keywords(_mech_words)

GROUP_IDS = {group: f"group-{index}" for index, (group, _) in enumerate(NAV_GROUPS)}
NAV_GROUP_MAP = {group: nodes for group, nodes in NAV_GROUPS}


def _find_branch_children(nodes: list[dict], path: list[str]) -> list[dict] | None:
    if not path:
        return nodes
    for node in nodes:
        if node["kind"] == "branch" and node["title"] == path[0]:
            return _find_branch_children(node["children"], path[1:])
    return None


EXTRA_FILES = ["LICENSE"]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def relative_url(target: str, current_out: str) -> str:
    start = posixpath.dirname(current_out) or "."
    rel = posixpath.relpath(target, start)
    return rel


def make_markdown() -> markdown.Markdown:
    return markdown.Markdown(
        extensions=["tables", "fenced_code", "codehilite", "toc", "sane_lists", "attr_list"],
        extension_configs={
            "codehilite": {"css_class": "highlight", "guess_lang": False},
            "toc": {"permalink": False},
        },
    )


def convert_markdown(text: str, source_rel: str, out_rel: str, validate: bool = True) -> tuple[str, markdown.Markdown]:
    md = make_markdown()
    body = md.convert(text)

    def rewrite(match: re.Match[str]) -> str:
        href = html.unescape(match.group(1))
        if href.startswith(("http://", "https://", "mailto:", "#", "data:")):
            return match.group(0)
        path, sep, suffix = href.partition("#")
        query = ""
        if "?" in path:
            path, query = path.split("?", 1)
            query = "?" + query
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source_rel), path))
        if resolved == "README.md":
            target = "index.html"
        elif resolved.startswith("docs/") and resolved.endswith(".md"):
            target = resolved[:-3] + ".html"
        elif resolved in EXTRA_FILES:
            target = resolved
        else:
            if validate:
                raise RuntimeError(f"Unresolved link in {source_rel}: {href}")
            return match.group(0)
        return f'href="{html.escape(relative_url(target, out_rel) + query + sep + suffix)}"'

    body = re.sub(r'href="([^"]+)"', rewrite, body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return body, md


def toc_html(tokens: list[dict]) -> str:
    if len(tokens) == 1 and tokens[0].get("level") == 1:
        tokens = tokens[0].get("children", [])

    def render(items: list[dict]) -> str:
        if not items:
            return ""
        parts = ["<ul>"]
        for item in items:
            children = render(item.get("children", [])) if item.get("level", 2) == 2 else ""
            parts.append(
                f'<li><a href="#{html.escape(item["id"])}">{html.escape(item["name"])}</a>{children}</li>'
            )
        parts.append("</ul>")
        return "".join(parts)

    items = [t for t in tokens if t.get("level") in (2, 3)]
    return render(items) if items else ""


def _node_contains(node: dict, active: str) -> bool:
    if node["kind"] == "page":
        return node["name"] == active
    return any(_node_contains(child, active) for child in node["children"])


def _nav_nodes_html(nodes: list[dict], root: str, active: str, depth: int) -> str:
    parts: list[str] = []
    force_open = active in ("", "Directory", "Mechanics")
    for node in nodes:
        if node["kind"] == "page":
            name = node["name"]
            cls = "active" if name == active else ""
            current = ' aria-current="page"' if name == active else ""
            parts.append(
                f'<li><a class="{cls}" href="{root}docs/{name}.html"{current}>{html.escape(node["title"])}</a></li>'
            )
        else:
            children = _nav_nodes_html(node["children"], root, active, depth + 1)
            is_open = force_open or _node_contains(node, active)
            open_attr = " open" if is_open else ""
            parts.append(
                f'<li class="nav-branch depth-{depth}">'
                f'<details class="nav-tree"{open_attr}>'
                f'<summary>{html.escape(node["title"])}</summary>'
                f'<ul class="nav-list">{children}</ul></details></li>'
            )
    return "".join(parts)


def nav_html(active: str, root: str) -> str:
    parts = ['<nav class="site-nav" aria-label="文档导航"><div class="nav-heading">文档导航</div>']
    for group, nodes in NAV_GROUPS:
        parts.append('<div class="nav-group">')
        parts.append(f'<div class="nav-group-title">{html.escape(group)}</div>')
        parts.append(f'<ul class="nav-list">{_nav_nodes_html(nodes, root, active, 1)}</ul>')
        parts.append("</div>")
    parts.append("</nav>")
    return "".join(parts)


HEAD_SCRIPT = """
<script>
(function () {
  try {
    var saved = localStorage.getItem('ac-theme');
    if (saved === 'dark' || saved === 'light') document.documentElement.dataset.theme = saved;
  } catch (e) {}
})();
</script>
"""


def shell(
    *,
    title: str,
    description: str,
    body: str,
    out_rel: str,
    active: str | None,
    toc: str = "",
    page_title: str | None = None,
    page_group: str | None = None,
    prev_next: tuple[tuple[str, str], tuple[str, str]] | None = None,
    updated: str | None = None,
    keywords: list[str] | None = None,
) -> str:
    root = "../" if "/" in out_rel else ""
    keyword_list = list(keywords) if keywords is not None else list(PAGE_KEYWORDS.get(active or "", []))
    keywords_meta = (
        f'\n  <meta name="keywords" content="{html.escape(", ".join(keyword_list), quote=True)}">'
        if keyword_list else ""
    )
    asset_hash = hashlib.sha256()
    for asset_name in ("site.css", "site.js", "favicon.svg"):
        asset_hash.update((ROOT / "Tools" / "SiteAssets" / asset_name).read_bytes())
    asset_v = asset_hash.hexdigest()[:10]
    document_title = f"{title} · {SITE_TITLE}" if title != SITE_TITLE else SITE_TITLE
    nav = nav_html(active or "", root)

    is_home = active is None
    wiki_tabs = ""
    article_html = body
    if page_title:
        body = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", body, count=1, flags=re.S)
        stem = Path(out_rel).stem
        source_path = f"docs/{stem}.md"
        wiki_tabs = (
            '<nav class="wiki-tabs" aria-label="页面操作">'
            '<div class="wiki-tab-group wiki-tab-left">'
            '<span class="wiki-tab is-active" aria-current="page">页面</span>'
            '</div>'
            '<div class="wiki-tab-group wiki-tab-right">'
            f'<a class="wiki-tab" href="{REPO_URL}/blob/main/{source_path}" target="_blank" rel="noopener">查看源代码</a>'
            f'<a class="wiki-tab" href="{REPO_URL}/commits/main/{source_path}" target="_blank" rel="noopener">查看历史</a>'
            f'<a class="wiki-tab" href="{REPO_URL}/edit/main/{source_path}" target="_blank" rel="noopener">编辑</a>'
            '</div></nav>'
        )
        toc_box = (
            f'<details class="wiki-toc" open><summary>目录</summary><div class="toc-body">{toc}</div></details>'
            if toc else ""
        )
        group_link = GROUP_IDS.get(page_group or "", "docs-index")
        page_meta = PAGE_META.get(active or "", {})
        page_path = page_meta.get("path", [])
        crumb_parts = [f'<a href="{root}index.html#{group_link}">{html.escape(page_group or "")}</a>']
        crumb_parts.extend(f'<span>{html.escape(part)}</span>' for part in page_path)
        categories = (
            '<div class="wiki-categories"><span>分类：</span>'
            + " / ".join(crumb_parts)
            + "</div>"
            if page_group else ""
        )
        related = ""
        if active and page_group:
            parent_nodes = _find_branch_children(NAV_GROUP_MAP.get(page_group, []), page_path) or []
            others = [
                (node["name"], node["title"])
                for node in parent_nodes
                if node["kind"] == "page" and node["name"] != active
            ]
            if others:
                related_links = " · ".join(
                    f'<a href="{name}.html">{html.escape(title)}</a>' for name, title in others
                )
                related = f'<div class="wiki-related"><span>相关条目：</span>{related_links}</div>'
        keywords_box = ""
        if keyword_list:
            chips = "".join(
                f'<button type="button" class="keyword-chip" data-keyword="{html.escape(word, quote=True)}">'
                f'{html.escape(word)}</button>'
                for word in keyword_list
            )
            keywords_box = (
                '<div class="wiki-keywords" aria-label="关键词索引">'
                '<span class="wiki-keywords-label">关键词索引</span>'
                f'<div class="keyword-chips">{chips}</div>'
                '<span class="wiki-keywords-hint">点击关键词即可搜索</span></div>'
            )
        footer_info = (
            f'<div class="wiki-footer-info">最后修订：<time datetime="{html.escape(updated)}">{html.escape(updated)}</time></div>'
            if updated else ""
        )
        article_html = (
            '<article class="prose">'
            f'<header class="wiki-title"><h1>{html.escape(page_title)}</h1>'
            '<div class="wiki-site-sub">游戏 0.81.1</div></header>'
            f'{toc_box}{body}{related}{keywords_box}{categories}{footer_info}</article>'
        )
    elif is_home:
        wiki_tabs = (
            '<nav class="wiki-tabs" aria-label="页面操作">'
            '<div class="wiki-tab-group wiki-tab-left">'
            '<span class="wiki-tab is-active" aria-current="page">首页</span>'
            '</div>'
            '<div class="wiki-tab-group wiki-tab-right">'
            f'<a class="wiki-tab" href="{root}docs/GettingStarted.html">快速开始</a>'
            '</div></nav>'
        )
        article_html = f'<div class="wiki-home">{body}</div>'

    pager = ""
    if prev_next:
        prev_item, next_item = prev_next
        pager_parts = ['<nav class="pager" aria-label="上一篇与下一篇">']
        if prev_item:
            pager_parts.append(
                f'<a class="pager-item prev" href="{prev_item[0]}.html">'
                f'<span>上一篇</span><strong>{html.escape(prev_item[1])}</strong></a>'
            )
        else:
            pager_parts.append('<span class="pager-item empty"></span>')
        if next_item:
            pager_parts.append(
                f'<a class="pager-item next" href="{next_item[0]}.html">'
                f'<span>下一篇</span><strong>{html.escape(next_item[1])}</strong></a>'
            )
        else:
            pager_parts.append('<span class="pager-item empty"></span>')
        pager_parts.append("</nav>")
        pager = "".join(pager_parts)

    icons = {
        "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
        "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>',
        "sun": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.42 1.42M17.65 17.65l1.42 1.42M2 12h2M20 12h2M4.93 19.07l1.42-1.42M17.65 6.35l1.42-1.42"/></svg>',
        "moon": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 15.5A8.5 8.5 0 0 1 8.5 4 7 7 0 1 0 20 15.5Z"/></svg>',
        "github": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.9 1.53 2.35 1.09 2.92.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.64 0 0 .84-.27 2.75 1.02A9.55 9.55 0 0 1 12 6.8c.85 0 1.7.11 2.5.34 1.9-1.29 2.74-1.02 2.74-1.02.55 1.37.2 2.39.1 2.64.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg>',
    }

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(description)}">{keywords_meta}
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#858177">
  <meta name="theme-color" content="#161b22" media="(prefers-color-scheme: dark)">
  <title>{html.escape(document_title)}</title>
  <link rel="icon" type="image/svg+xml" href="{root}assets/favicon.svg?v={asset_v}">
  <link rel="stylesheet" href="{root}assets/site.css?v={asset_v}">
  <link rel="stylesheet" href="{root}assets/highlight.css?v={asset_v}">
  {HEAD_SCRIPT}
</head>
<body data-root="{root}"{' class="is-home"' if active is None else ''}>
  <a class="skip-link" href="#content">跳到正文</a>
  <header class="topbar">
    <div class="topbar-inner">
      <button class="icon-btn nav-toggle" type="button" aria-label="打开文档导航" aria-controls="sidebar" aria-expanded="false">{icons["menu"]}</button>
      <a class="brand" href="{root}index.html">
        <span class="brand-mark">AC</span>
        <span class="brand-text"><strong>装甲工程师</strong><small>MODDING DOCS</small></span>
      </a>
      <div class="topbar-actions">
        <span class="version-pill">0.81.1</span>
        <button class="search-trigger" type="button" aria-label="搜索文档">
          {icons["search"]}<span class="search-label">搜索文档</span><span class="search-go">搜索</span>
        </button>
        <button class="icon-btn theme-toggle" type="button" aria-label="切换深色/浅色主题">
          <span class="icon-sun">{icons["sun"]}</span><span class="icon-moon">{icons["moon"]}</span>
        </button>
        <a class="icon-btn github-link" href="{REPO_URL}" target="_blank" rel="noopener" aria-label="GitHub 仓库">{icons["github"]}</a>
      </div>
    </div>
  </header>
  <div class="layout">
    <aside class="sidebar" id="sidebar">
      <div class="sidebar-inner">{nav}</div>
      <div class="sidebar-foot"><span>CC BY-SA 4.0</span></div>
    </aside>
    <button class="sidebar-backdrop" type="button" aria-label="关闭文档导航"></button>
    <main class="main" id="content">
      <div class="wiki-page">
        {wiki_tabs}
        {article_html}
        {pager}
        <footer class="footer">
          <span>《装甲工程师》（ArmorCreation）模组开发文档 · 游戏 0.81.1</span>
          <span><a href="{REPO_URL}" target="_blank" rel="noopener">GitHub 仓库</a> · CC BY-SA 4.0</span>
        </footer>
      </div>
    </main>
  </div>
  <div class="search-modal" id="search-modal" hidden role="dialog" aria-modal="true" aria-label="搜索文档">
    <div class="search-panel">
      <div class="search-input-row">
        {icons["search"]}
        <input id="search-input" type="search" placeholder="搜索标题、关键词、章节与正文…" autocomplete="off" spellcheck="false">
        <button class="search-close" type="button" aria-label="关闭搜索">Esc</button>
      </div>
      <div class="search-results" id="search-results">
        <p class="search-hint">输入关键词、脚本名或章节标题搜索全部文档。</p>
      </div>
    </div>
  </div>
  <script src="{root}assets/site.js?v={asset_v}" defer></script>
</body>
</html>
"""


def strip_html(fragment: str) -> str:
    text = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def last_updated(rel_path: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", rel_path],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    value = result.stdout.strip()
    return value if result.returncode == 0 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) else None


def write_agent_exports(markdown_pages: list[tuple[str, dict, str]]) -> None:
    base = SITE_URL.rstrip("/")
    summary = [
        f"# {SITE_TITLE}",
        "",
        f"> 面向《装甲工程师》（ArmorCreation，简称 AC）模组作者与 AI Agent 的中文文档，对应游戏 0.81.1。",
        "",
        f"- 站点：{base}/",
        f"- 全量正文：{base}/llms-full.txt",
        f"- 搜索索引：{base}/search-index.json",
        f"- 文档仓库：{REPO_URL}",
        f"- Agent 维护说明：{REPO_URL}/blob/main/AGENTS.md",
        "",
        "## 文档",
        "",
    ]
    current_group = None
    for name, meta, _text in markdown_pages:
        if meta["group"] != current_group:
            current_group = meta["group"]
            summary.extend(["", f"### {current_group}", ""])
        summary.append(f"- [{meta['title']}]({base}/docs/{name}.html): {meta['desc']}")
    summary.extend(
        [
            "",
            "## 机器可读文件",
            "",
            f"- [llms.txt]({base}/llms.txt): 本摘要入口",
            f"- [llms-full.txt]({base}/llms-full.txt): 全部文档 Markdown 原文",
            f"- [search-index.json]({base}/search-index.json): 按页搜索索引",
            "",
        ]
    )
    write_text(OUT / "llms.txt", "\n".join(summary))

    full = [
        f"# {SITE_TITLE}（完整正文）",
        "",
        "> 面向《装甲工程师》（ArmorCreation，简称 AC）模组作者与 AI Agent 的中文文档，对应游戏 0.81.1。",
        f"> 在线站点：{base}/　搜索索引：{base}/search-index.json",
        "",
        "本文件由 `Tools/BuildSite.py` 自动生成，按导航顺序包含全部文档的 Markdown 原文。",
        "",
    ]
    for name, meta, text in markdown_pages:
        full.extend(
            [
                "---",
                "",
                f"<!-- docs/{name}.md | {meta['group']} | {meta['title']} -->",
                "",
                text.strip(),
                "",
            ]
        )
    write_text(OUT / "llms-full.txt", "\n".join(full))


def toc_headings(tokens: list[dict]) -> list[str]:
    result: list[str] = []
    for token in tokens:
        if token.get("level") in (2, 3):
            result.append(token.get("name", ""))
        result.extend(toc_headings(token.get("children", [])))
    return [name for name in result if name]


def build() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    search_index = []
    markdown_pages = []

    for name in PAGES:
        meta = PAGE_META[name]
        source = ROOT / "docs" / f"{name}.md"
        if not source.exists():
            raise FileNotFoundError(source)
        out_rel = f"docs/{name}.html"
        markdown_text = read_text(source)
        markdown_pages.append((name, meta, markdown_text))
        body, md = convert_markdown(markdown_text, f"docs/{name}.md", out_rel)
        toc = toc_html(md.toc_tokens)
        idx = PAGES.index(name)
        if name in SCRIPT_PAGE_NAMES:
            prev_item = None
            next_item = None
        else:
            prev_item = (PAGES[idx - 1], PAGE_META[PAGES[idx - 1]]["title"]) if idx > 0 else None
            next_item = (PAGES[idx + 1], PAGE_META[PAGES[idx + 1]]["title"]) if idx + 1 < len(PAGES) else None
        page = shell(
            title=meta["title"],
            description=meta["desc"],
            body=body,
            out_rel=out_rel,
            active=name,
            toc=toc,
            page_title=meta["title"],
            page_group=meta["group"],
            prev_next=(prev_item, next_item),
            updated=None if name in SCRIPT_PAGE_NAMES else last_updated(f"docs/{name}.md"),
        )
        write_text(OUT / out_rel, page)
        plain = strip_html(body)
        search_index.append(
            {
                "title": meta["title"],
                "group": meta["group"],
                "url": out_rel,
                "text": plain,
                "keywords": PAGE_KEYWORDS.get(name, []),
                "headings": toc_headings(md.toc_tokens),
            }
        )

    readme = read_text(ROOT / "README.md")
    rest = readme.split("## 示例包", 1)[1]
    rest_md = "## 示例包" + rest
    rest_html, _ = convert_markdown(rest_md, "README.md", "index.html")

    def count_pages(nodes: list[dict]) -> int:
        return sum(1 if node["kind"] == "page" else count_pages(node["children"]) for node in nodes)

    def index_nodes_html(nodes: list[dict]) -> str:
        items: list[str] = []
        for node in nodes:
            if node["kind"] == "page":
                items.append(
                    f'<li><a href="docs/{node["name"]}.html">'
                    f'<span>{html.escape(node["title"])}</span>'
                    f'<small>{html.escape(node["desc"])}</small></a></li>'
                )
            else:
                items.append(
                    f'<li class="index-branch"><div class="index-branch-title">{html.escape(node["title"])}</div>'
                    f'<ul class="index-sublist">{index_nodes_html(node["children"])}</ul></li>'
                )
        return "".join(items)

    group_sections = []
    for index, (group, nodes) in enumerate(NAV_GROUPS):
        size = count_pages(nodes)
        if group == "机制" and SCRIPT_ENTRIES:
            size += len(SCRIPT_ENTRIES)
        section = (
            f'<section class="index-group" id="group-{index}">'
            f'<h3><span>{html.escape(group)}</span><small>{size} 篇</small></h3>'
            f'<ul class="index-root">{index_nodes_html(nodes)}</ul></section>'
        )
        group_sections.append((size, section))
    total_pages = sum(size for size, _ in group_sections)
    split_at = 0
    running = 0
    best_diff = total_pages + 1
    for split in range(len(group_sections) + 1):
        diff = abs(total_pages - 2 * running)
        if diff < best_diff:
            best_diff = diff
            split_at = split
        if split < len(group_sections):
            running += group_sections[split][0]
    index_columns = [
        [section for _, section in group_sections[:split_at]],
        [section for _, section in group_sections[split_at:]],
    ]

    columns_html = "".join(
        f'<div class="index-column">{"".join(column)}</div>' for column in index_columns
    )

    home_body = f"""
<div class="wiki-main-grid">
  <section class="wiki-welcome">
    <div class="wiki-welcome-head"><span>ARMORCREATION</span><span>MODDING DOCS</span></div>
    <h1>装甲工程师模组开发文档</h1>
    <p class="wiki-lead">面向《装甲工程师》（ArmorCreation，简称 AC）模组作者的中文文档，对应游戏 <code>0.81.1</code>。覆盖 API 1 数据包、API 2 与 Lua、资源、地图、打包发布和调试。</p>
    <div class="wiki-actions">
      <a class="btn primary" href="docs/GettingStarted.html">快速开始</a>
      <a class="btn" href="docs/Walkthrough.html">完整实战</a>
      <a class="btn" href="docs/Directory.html">文档目录</a>
      <a class="btn" href="docs/AgentSupport.html">AI Agent 界面</a>
      <a class="btn" href="docs/Mechanics.html">机制界面</a>
      <a class="btn" href="docs/ReferenceFields.html">字段速查</a>
      <a class="btn" href="docs/Api2.html">API 2 与 Lua</a>
    </div>
  </section>
  <aside class="wiki-infobox" aria-label="文档概览">
    <div class="wiki-infobox-title">文档概览</div>
    <table class="wiki-infobox-table">
      <tbody>
        <tr><th>游戏版本</th><td><code>0.81.1</code></td></tr>
        <tr><th>接口</th><td>API 1 · API 2 / Lua</td></tr>
        <tr><th>文档</th><td>{BASE_PAGE_COUNT} 篇专题 · {len(SCRIPT_ENTRIES)} 条脚本</td></tr>
        <tr><th>脚本条目</th><td>{len(SCRIPT_ENTRIES)} 个独立页面，按系统拆解</td></tr>
        <tr><th>示例包</th><td>2 套</td></tr>
        <tr><th>许可</th><td>CC BY-SA 4.0</td></tr>
      </tbody>
    </table>
  </aside>
</div>
<section class="home-index" id="docs-index">
  <div class="section-title"><h2>文档索引</h2><span>{BASE_PAGE_COUNT} 篇专题 · {len(SCRIPT_ENTRIES)} 条脚本条目 · {len(NAV_GROUPS)} 个分组</span></div>
  <div class="index-grid">{columns_html}</div>
</section>
<div class="home-content prose">{rest_html}</div>
"""
    home = shell(
        title=SITE_TITLE,
        description=SITE_DESC,
        body=home_body,
        out_rel="index.html",
        active=None,
        keywords=["装甲工程师", "ArmorCreation", "模组开发", "API 1", "API 2", "Lua", "ModKit", "拆包", "调试"],
    )
    # Home body has its own H1; avoid duplicate page <title> only.
    write_text(OUT / "index.html", home)

    # Assets
    assets_src = ROOT / "Tools" / "SiteAssets"
    shutil.copytree(assets_src, OUT / "assets")
    highlight_css = HtmlFormatter(style="friendly").get_style_defs(".highlight")
    write_text(OUT / "assets" / "highlight.css", highlight_css + "\n")

    for extra in EXTRA_FILES:
        shutil.copy2(ROOT / extra, OUT / extra)

    write_text(OUT / "search-index.json", json.dumps(search_index, ensure_ascii=False, separators=(",", ":")))
    write_agent_exports(markdown_pages)
    write_text(OUT / ".nojekyll", "")
    print(f"Built {len(PAGES) + 1} pages into {OUT}")


if __name__ == "__main__":
    build()
