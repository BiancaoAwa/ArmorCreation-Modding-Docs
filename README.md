# 装甲工程师（ArmorCreation）模组开发文档

《装甲工程师》（ArmorCreation，简称 AC）模组作者文档。当前对应游戏版本 `0.80.0`，覆盖 API 1 数据包与 API 2 概览。

接口结论以游戏 `res://mods/*.gd`、`res://mods/fields.json` 为准；本仓库是面向作者的整理版文档。

## 文档导航

| 文档 | 内容 |
| --- | --- |
| [快速开始](docs/getting-started.md) | API 1 / API 2 的区别、安装目录、最小护甲模组 |
| [mod.json 清单](docs/manifest.md) | 必填字段、版本规则、依赖、加载顺序、配置项 |
| [内容条目](docs/content.md) | `content/` 与 `patches/`、`add/patch/replace/remove`、命名空间规则 |
| [护甲、复合装甲与附加板](docs/armor-composite-plate.md) | `armor`、`composite`、`plate` 的字段、基准与示例 |
| [条目类型与字段速查](docs/reference-fields.md) | 全部 `type` 与字段表 |
| [原版 core id 速查](docs/core-ids.md) | 常用 `core:` 条目与查询方式 |
| [API 2 与 Lua](docs/api-2.md) | 能力声明、设备/组件/服务/事件、最小脚本示例 |
| [打包与发布](docs/tools-and-release.md) | ModKit、`.aemod`、`.aemodpack`、发布流程 |
| [调试与常见错误](docs/debugging.md) | 诊断输出、安全启动、报错对照、文件限制 |
| [兼容性与版本边界](docs/compatibility.md) | `0.80.0` 支持范围、联机规则、不能改的内容 |
| [常见问题](docs/faq.md) | 加载失败、复合装甲厚度、覆盖原版条目等 |

## 快速规则

- 第三方模组 `id` 采用 `作者.包名`，例如 `biancao.example`；安装目录名必须与 `id` 相同。
- 数据包声明 `"api_version": 1, "schema_version": 1`；需要脚本或 API 2 条目时两者都填 `2`。
- 新增条目只能使用本包的命名空间：`biancao.example:条目名`。
- 跨包修改只允许 `core:`、自己或 `dependencies` 中声明的包；`optional_dependencies` 不算依赖授权。
- `game_version` 只写下界，例如 `>=0.71.0`，不写上界。
- 改包、换包或切换启用组合后，必须完全退出并重启游戏。

## 相关仓库

- 模组发布与下载：[BiancaoAwa/ArmorCreation-Mods](https://github.com/BiancaoAwa/ArmorCreation-Mods)
- 作者：[Biancao Awa](https://afdian.com/a/bc_awa)

## 许可

文档内容采用 [CC BY-SA 4.0](LICENSE)。
