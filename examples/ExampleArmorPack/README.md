# ExampleArmorPack

最小 API 1 示例包，包含：

- `content/armor.json`：新增一种 `core:rolled` 派生护甲材料
- `content/composites.json`：使用该材料与 `core:hard`、`core:ceramic` 的三层复合装甲
- `content/plates.json`：一块 30 mm 附加板

校验与打包：

```text
python modkit.py check examples\ExampleArmorPack\mod
python modkit.py pack  examples\ExampleArmorPack\mod --out examples\ExampleArmorPack\dist
```

安装后需要启用并重启游戏。完整字段说明见仓库根目录 `README.md`。
