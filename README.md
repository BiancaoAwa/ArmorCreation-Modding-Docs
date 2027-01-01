# 装甲工程师（ArmorCreation）模组开发文档

《装甲工程师》（ArmorCreation，简称 AC）模组作者文档，对应游戏 `0.80.0`。

在线文档：<https://biancaoawa.github.io/ArmorCreation-Modding-Docs/>

文档站采用维基百科 Vector 风格与响应式布局，主题色为 `#858177`；正文中的字段、示例与排错口径对应游戏 `0.80.0`。

覆盖 API 1 数据包、API 2 与 Lua、资源、地图、打包发布和调试；字段与校验以当前游戏版本为准。

文档不绑定任何特定模组：示例统一使用 `example.*`、`other.*` 等通用占位包 id，`awa.armor` 只作为真实第三方模组的示例出现。目录组织、版本管理、发布与检查步骤均为作者流程建议，游戏实际校验规则以各规范页为准。

## 文档导航

| 文档 | 内容 |
| --- | --- |
| [快速开始](docs/GettingStarted.md) | API 1 / API 2 区别、安装目录、从零做最小护甲模组、加载顺序 |
| [完整实战](docs/Walkthrough.md) | 从零做一个带配置项的装甲包：材料、复合层、附加板、文档、升级 |
| [mod.json 清单](docs/Manifest.md) | 必填/可选字段、版本规则、依赖、加载顺序、配置项、API 2 权限 |
| [内容条目](docs/Content.md) | `content/` 与 `patches/`、`add/patch/replace/remove`、命名空间、模板与校验 |
| [护甲、复合装甲与附加板](docs/ArmorCompositePlate.md) | `armor`、`composite`、`plate` 字段、数值口径、示例与选型 |
| [常见做法](docs/Recipes.md) | 新增材料、引用外部材料、超 150 mm 复合结构、附加板、跨模组补丁、官方模板、可调配置与参数 |
| [条目类型与字段速查](docs/ReferenceFields.md) | 全部 `type` 的字段类型、通用规则、关键校验、地图规则与错误定位 |
| [原版 core id 速查](docs/CoreIds.md) | 护甲、机枪、发动机、悬挂、导弹、APS 等常用原版 id |
| [API 2 与 Lua](docs/Api2.md) | 能力声明、条目契约、内置组件、Lua 运行时、设备开发流程与脚本模板 |
| [API 2 实战配方](docs/Api2Recipes.md) | 独立导弹与发射架、旋转测距仪、事件广播三套完整示例 |
| [地图与布局](docs/MapAuthoring.md) | `map` 条目、完整布局 JSON、资源要求、坐标规则、本地自检与排错 |
| [视觉、音频与本地内容](docs/VisualsAudioLocale.md) | `theme`、`audio`、`music`、`voice`、`crew_look`、`livery` 与 LOCAL 配置 |
| [加载、安装与生命周期](docs/LoadOrderAndLifecycle.md) | 启动加载、安装升级、事务恢复、组合、存档保护与联机切换 |
| [打包与发布](docs/ToolsAndRelease.md) | ModKit、`.aemod`、`.aemodpack`、版本规则、发布流程建议与自检建议 |
| [调试与常见错误](docs/Debugging.md) | 诊断入口、`profiles.json`、报错对照、文件限制、按症状排查 |
| [兼容性与版本边界](docs/Compatibility.md) | `0.80.0` 支持范围、联机矩阵、存档依赖、旧版本适配 |
| [常见问题](docs/Faq.md) | 加载失败、复合装甲厚度、覆盖原版、配置项、脚本与联机等 |
| [术语表](docs/Glossary.md) | AC、API、条目、继承、LOCAL、capability、ctx、RHA/HHA 等术语 |

## 示例包

`examples/ExampleArmorPack/` 是一个可直接校验的 API 1 示例：

```text
examples\ExampleArmorPack\
└─ mod\
   ├─ mod.json
   └─ content\
      ├─ Armor.json       # 新增护甲材料
      ├─ Composites.json  # 三层复合装甲
      └─ Plates.json      # 30 mm 附加板
```

`examples/ExampleConfigArmorPack/` 对应[完整实战](docs/Walkthrough.md)，额外演示 `settings` 配置项与 170 mm 复合装甲：

```text
python modkit.py check examples\ExampleArmorPack\mod
python modkit.py check examples\ExampleConfigArmorPack\mod
```

## 快速规则

- 第三方模组 `id` 采用 `作者.包名`，例如 `example.pack` 或 `other.armor`；安装目录名必须与 `id` 相同。
- 数据包声明 `"api_version": 1, "schema_version": 1`；需要脚本或 API 2 条目时两者都填 `2`。
- 新增条目只能使用本包的命名空间：`example.pack:条目名`。
- 跨包修改或引用只允许 `core:`、自己或 `dependencies` 中声明的包；`optional_dependencies` 不算修改授权。
- `game_version` 只写下界，例如 `>=0.71.0`，不写上界。
- 复合装甲 `composite` 无模组总厚上限；附加板 `plate` 单板厚度上限 `150 mm`。
- 改包、换包或切换启用组合后，必须完全退出并重启游戏。

## 相关仓库

- 模组发布与下载：[BiancaoAwa/ArmorCreation-Mods](https://github.com/BiancaoAwa/ArmorCreation-Mods)
- 作者：[Biancao Awa](https://afdian.com/a/bc_awa)

## 许可

文档内容采用 [CC BY-SA 4.0](LICENSE)。
