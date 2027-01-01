# ExampleConfigArmorPack

与[完整实战](../../docs/walkthrough.md)对应的 API 1 示例包：

- `mod.json`：声明 `durability_mul` 配置项（number，0.5~2.0，默认 1.0）
- `content/armor.json`：两种护甲材料，其中双相钢的 `durability` 读取 `durability_mul`
- `content/composites.json`：170 mm 多层复合装甲
- `content/plates.json`：25 mm 附加板

校验：

```text
python modkit.py check examples\ExampleConfigArmorPack\mod
```

安装后在 MOD 管理器启用并重启；配置项位于 `official.config_ui` 提供的配置界面。
