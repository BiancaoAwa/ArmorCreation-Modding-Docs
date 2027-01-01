# 地图与布局

地图用 `map` 条目声明，核心是 `map.layout` 指向的布局 JSON，以及四张必需资源：`heightfield`、`surface_mask`、`minimap`、`preview`。`model` 可选，用于生成 `props`。

## map 条目

```json
{
  "type": "map",
  "id": "biancao.example:test_field",
  "op": "add",
  "data": {
    "name": "示例战术地图",
    "layout": "Maps/TestFieldLayout.json",
    "heightfield": "Maps/TestFieldHeight.png",
    "surface_mask": "Maps/TestFieldSurface.png",
    "minimap": "Maps/TestFieldMinimap.png",
    "preview": "Maps/TestFieldPreview.png",
    "model": "Models/Prop.glb"
  }
}
```

| 字段 | 必需 | 说明 |
| --- | --- | --- |
| `name` | 是 | 地图显示名 |
| `layout` | 是 | 布局 JSON 路径，必须 `.json` |
| `heightfield` | 是 | 高度图；红色通道 × `relief_m` 得到地形高度 |
| `surface_mask` | 是 | 地表/地形贴图 |
| `minimap` | 是 | 小地图图片 |
| `preview` | 是 | 预览图片 |
| `model` | 否 | `props` 的实例模型；写了就必须是包内真实存在的 `glb/gltf` |

所有资源都必须是包内相对路径，图片扩展名为 `png/jpg/webp`，并通过安全路径检查。示例里的文件名是占位，实际文件必须存在。

## layout JSON 最小骨架

先用最小合法布局跑通加载，再增加路网、建筑与地形。下面是一张 200 m 测试图：

```json
{
  "size_m": 200,
  "relief_m": 0,
  "nodes": [[-80, 0], [80, 0]],
  "roads": [[0, 1, 8]],
  "spawns": [[-90, 0], [90, 0]],
  "objective": [0, 0, 30],
  "buildings": [[0, 40, 10, 4, 10]],
  "props": [[-40, -40]]
}
```

- `size_m = 200` 时坐标范围是 `[-100, 100]`；`nodes`、`spawns`、`buildings`、`props` 的 `x/z` 都必须落在该范围内。
- `nodes` 下标从 `0` 开始；`roads` 中的 `a`、`b` 是下标而不是坐标。
- `spawns` 恰好 2 个且不能重合；`objective` 只有 3 个数字，不做地图坐标范围校验。
- 不配置 `map.model` 时，`props` 不会生成实例；示例仍保留 `props` 字段以展示 `[x,z]` 坐标格式。

## layout JSON 完整示例

`Maps/TestFieldLayout.json`：

```json
{
  "size_m": 1000,
  "relief_m": 25,
  "nodes": [
    [-400, -300], [0, -300], [400, -300],
    [-400, 0],    [0, 0],    [400, 0],
    [-400, 300],  [0, 300],  [400, 300]
  ],
  "roads": [
    [0, 1, 12], [1, 2, 12],
    [3, 4, 12], [4, 5, 12],
    [6, 7, 12], [7, 8, 12],
    [0, 3, 10], [3, 6, 10],
    [1, 4, 10], [4, 7, 10],
    [2, 5, 10], [5, 8, 10]
  ],
  "spawns": [[-420, 0], [420, 0]],
  "objective": [0, 0, 80],
  "buildings": [
    [-100, -150, 20, 8, 30],
    [100, 150, 25, 6, 20]
  ],
  "props": [
    [-250, -250],
    [250, 250]
  ]
}
```

## 布局字段规则

| 字段 | 规则 |
| --- | --- |
| `size_m` | 地图边长，`50~4096` m |
| `relief_m` | 高差，有限数，默认 `0` |
| `nodes` | 路网节点 `[[x,z], ...]`，2~4096 个；`x`、`z` 的绝对值 ≤ `size_m/2` |
| `roads` | `[[a,b,width], ...]`，≤8192 条；`a`、`b` 是 `nodes` 下标整数且不相等；`width >0` |
| `spawns` | 恰好 2 个 `[x,z]`，都在地图内且两点不重合 |
| `objective` | 恰好 3 个数字 `[x,z,radius]`，`radius >0`；不做地图坐标范围校验 |
| `buildings` | `[[x,z,w,h,d], ...]`，≤512 个；坐标在地图内；`w`、`h`、`d` 均为正 |
| `props` | `[[x,z], ...]`，≤512 个；坐标在地图内；需同时配置 `map.model` 才会生成 |

- 地图坐标范围是 `[-size_m/2, size_m/2]`；`roads` 与 `objective` 不参与该坐标范围校验。
- `roads` 连接 `nodes` 形成路网；`width` 是该边宽度。
- `buildings` 每个元素包含 5 个数：`x, z, w, h, d`，不要把 5 个数漏写成 4 个。
- `props` 每个元素是 `[x,z]` 两个数；没有 `map.model` 时不会生成实例。
- 地图注册进游戏地图列表，并出现在地图选择界面。

## 资源准备

- `heightfield`：允许 `png/jpg/webp`；红色通道乘以 `relief_m` 作为地形高度。`relief_m` 为 0 时地形高度不变化。
- `surface_mask`：作为地形贴图使用，建议与布局尺寸一致。
- `minimap`、`preview`：用于界面展示的图片。
- `model`：`props` 的实例模型；须为包内真实存在的 `glb/gltf`，并按模型资源规则通过校验。
- 资源字段都是包内相对路径；不要写绝对路径、`..` 或包外路径。

## 常见错误

| 错误 | 原因 | 修正 |
| --- | --- | --- |
| `地图缺少 layout` | `map.layout` 未写或为空 | 补 `layout` 字段 |
| `地图布局应为 JSON` | `layout` 扩展名不是 `.json` | 改成 `.json` 路径 |
| `地图资源超出预算 xxx` | 资源超过大小限制 | 压缩图片/模型或简化地图 |
| `坐标不在地图内 xxx` | `nodes`、`spawns`、`buildings`、`props` 超出 `size_m/2` | 按范围重新计算坐标 |
| `地图边长范围 50–4096 m` | `size_m` 越界 | 调整到 50~4096 m |
| `资源缺失` | 高度图/贴图/预览图/模型文件不存在 | 补齐文件并检查相对路径 |

## 本地布局自检

打包前可以用下面脚本先检查 `layout` 的字段、数量和坐标范围；它不检查资源文件是否存在，资源仍需靠 `modkit.py check` 与实装加载验证。

```python
import json
import sys


def check(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    errors = []
    size = data.get("size_m")
    if not isinstance(size, (int, float)) or isinstance(size, bool) or not (50 <= size <= 4096):
        raise SystemExit("size_m 必须是 50~4096 的有限数")

    half = size / 2

    def inside(point):
        return (
            isinstance(point, list)
            and len(point) == 2
            and all(
                isinstance(v, (int, float)) and not isinstance(v, bool) and abs(v) <= half
                for v in point
            )
        )

    nodes = data.get("nodes", [])
    if not (2 <= len(nodes) <= 4096):
        errors.append("nodes 数量必须在 2~4096")
    for i, node in enumerate(nodes):
        if not inside(node):
            errors.append(f"nodes[{i}] 超出地图范围")

    for i, road in enumerate(data.get("roads", [])):
        if not (isinstance(road, list) and len(road) == 3):
            errors.append(f"roads[{i}] 必须是 [a, b, width]")
            continue
        a, b, width = road
        if not (
            isinstance(a, int)
            and isinstance(b, int)
            and 0 <= a < len(nodes)
            and 0 <= b < len(nodes)
            and a != b
            and width > 0
        ):
            errors.append(f"roads[{i}] 下标或宽度无效")

    spawns = data.get("spawns", [])
    if (
        len(spawns) != 2
        or not all(inside(p) for p in spawns)
        or spawns[0] == spawns[1]
    ):
        errors.append("spawns 必须是两个地图内且不重合的 [x, z]")

    objective = data.get("objective", [])
    if len(objective) != 3 or objective[2] <= 0:
        errors.append("objective 必须是 [x, z, radius] 且 radius > 0")

    for i, building in enumerate(data.get("buildings", [])):
        if (
            not isinstance(building, list)
            or len(building) != 5
            or not inside(building[:2])
            or any(v <= 0 for v in building[2:])
        ):
            errors.append(f"buildings[{i}] 无效")

    for i, prop in enumerate(data.get("props", [])):
        if not inside(prop):
            errors.append(f"props[{i}] 超出地图范围")

    if errors:
        raise SystemExit("\n".join(errors))
    print("layout OK:", path)


if __name__ == "__main__":
    check(sys.argv[1])
```

用法：`python CheckLayout.py Maps/TestFieldLayout.json`。

## 设计检查清单

- [ ] `size_m` 在 50~4096 m
- [ ] `nodes` 至少 2 个，坐标绝对值 ≤ `size_m/2`
- [ ] 每条 `roads` 的 `a`/`b` 都是有效 `nodes` 下标且不相等，`width >0`
- [ ] `spawns` 恰好 2 个、都在地图内、不重合
- [ ] `objective` 恰好 3 个数，`radius >0`
- [ ] `buildings` 坐标在地图内、尺寸均为正
- [ ] `props` 有对应 `map.model`，且模型文件存在
- [ ] 五个必需资源文件都存在、路径安全
- [ ] 地图 ID 属于本包命名空间

## 测试

1. 把地图包安装并启用，重启游戏。
2. 在 **MOD 管理器 → 开发者** 确认 `errors` 无地图相关报错。
3. 进入地图选择列表，确认地图名称与预览出现。
4. 加载地图，检查出生点、目标点、道路连接、建筑与 `props` 位置。
5. 若地形高度异常，检查 `heightfield` 红色通道与 `relief_m`；若 `props` 不出现，检查 `map.model` 是否存在。
