# 原版 core id 速查

`core:` 前缀表示游戏原版条目。新增条目不能占用 `core:` 命名空间；要改原版条目，使用 `patch` 或 `replace`。

本页按 `0.81.0` 的原版目录列出常用 id、中文名称与可用范围；完整 id 列表也可在游戏 **MOD 管理器 → 开发者** 面板查看。

## 引用形式

| 场景 | 写法 | 示例 |
| --- | --- | --- |
| `base` 字段 | 必须带 `core:` | `"base": "core:rolled"` |
| 复合装甲层材料 | 必须带 `core:` 或写完整模组材料 id | `"material": "core:ceramic"`、`"material": "other.armor:steel_panel"` |
| 补丁/替换/删除原版 | 必须带 `core:` | `"id": "core:rolled"` |
| 导弹与发射架 `allow`/`deny` | 原版 id 可带 `core:` 或无前缀 | `"allow": ["L03"]`、`"deny": ["core:M07"]` |
| `interface` 匹配 | 任意相同的接口字符串，不是 id | `"interface": "rail_v1"` |
| 模组条目 | `<包id>:<条目名>` | `"id": "other.armor:steel_panel"` |

无前缀原版 id 只适用于导弹与发射架的 `allow`/`deny` 匹配；`base`、条目操作 id 和 `composite.layers[].material` 都必须写 `core:` 前缀。

## 护甲 armor

| id | 原版名称 | 常用含义 |
| --- | --- | --- |
| `core:rolled` | 轧制钢 | 均质轧制装甲钢（RHA），默认回退基准 |
| `core:hard` | 高硬度钢 | 高硬度装甲钢（HHA） |
| `core:cast` | 铸造钢 | 铸钢 |
| `core:ceramic` | 陶瓷材料 | 防弹陶瓷 |
| `core:fiber` | 纤维复合材料 | 纤维复合层 |
| `core:aluminum` | 铝合金 | 轻合金 |
| `core:elastic` | 弹性材料 | 弹性/橡胶类材料 |
| `core:air` | 空气间隔 | 间隙层 |

原版护甲既是可直接使用的材料，也是 `armor.base` 的模板。修改 `core:rolled` 等原版条目会影响所有以它为 `base` 的派生材料。

## 机枪 machine_gun

| id | 原版名称 |
| --- | --- |
| `core:mg_0` | MG42（7.92 mm） |
| `core:mg_1` | MG34（7.92 mm） |
| `core:mg_2` | M2 勃朗宁（12.7 mm，重机枪） |
| `core:mg_3` | PKM（7.62 mm） |
| `core:mg_4` | Besa（7.92 mm） |
| `core:mg_5` | NSV（12.7 mm，重机枪） |
| `core:mg_6` | 89 式（12.7 mm，重机枪） |

省略 `machine_gun.base` 时回退 `mg_0`。

## 发动机 engine

| id | 原版名称 |
| --- | --- |
| `core:v_gas` | 传统 V 型汽油 |
| `core:v_diesel` | 传统 V 型柴油 |
| `core:radial_gas` | 星型汽油 |
| `core:inline_gas` | 直列汽油 |
| `core:inline_diesel` | 直列柴油 |
| `core:turbine_compact` | 紧凑型燃气轮机 |
| `core:turbine_heavy` | 大型燃气轮机 |

省略 `engine.base` 时回退 `v_gas`。

## 悬挂 suspension

| id | 原版名称 | 适配 |
| --- | --- | --- |
| `core:S01` | 板簧悬挂 | 履带，起始可用 |
| `core:S02` | 克里斯蒂悬挂 | 履带 |
| `core:S03` | 垂直涡卷弹簧悬挂（VVSS） | 履带 |
| `core:S04` | 水平涡卷弹簧悬挂（HVSS） | 履带 |
| `core:S05` | 霍斯特曼悬挂 | 履带 |
| `core:S06` | 通用扭杆悬挂 | 履带，默认回退 |
| `core:S07` | 改进型扭杆悬挂 | 履带 |
| `core:S08` | 独立螺旋弹簧悬挂 | 履带 |
| `core:S09` | 液气悬挂 | 履带 |
| `core:S10` | 可调式液气悬挂 | 履带 |
| `core:W01` | 钢板弹簧悬挂 | 轮式，起始可用 |
| `core:W02` | 螺旋弹簧独立悬挂 | 轮式 |
| `core:W03` | 双横臂独立悬挂 | 轮式，默认回退 |
| `core:W04` | 液气独立悬挂 | 轮式 |

省略 `suspension.base` 时回退 `S06`；履带默认 `S06`，轮式默认 `W03`。模组 `suspension` 条目只追加可选的动力/行走基础参数；原版新增的底盘预设作用域与传动网络没有对应模组条目类型。

## 导弹与发射架

导弹都是可用的 `missile.base` 或原版条目操作目标：

| id | 原版名称 | id | 原版名称 |
| --- | --- | --- | --- |
| `core:M01` | MGM-51 Shillelagh | `core:M13` | 9M117 Bastion |
| `core:M02` | 9M112 Kobra | `core:M14` | SS.11（早期型） |
| `core:M03` | 9M119 Refleks | `core:M15` | MILAN |
| `core:M04` | Nord SS.10 | `core:M16` | HOT |
| `core:M05` | 3M6 Shmel | `core:M17` | BGM-71E TOW-2A |
| `core:M06` | 9M14 Malyutka | `core:M18` | C制·红箭-9（HJ-9） |
| `core:M07` | BGM-71 TOW | `core:M19` | Spike-LR II |
| `core:M08` | 9M113 Konkurs | `core:M20` | Akeron MP |
| `core:M09` | 9M133 Kornet | `core:M21` | 毒刺 · Stinger |
| `core:M10` | FGM-148 Javelin | `core:M22` | 9K31 |
| `core:M11` | Spike-LR | `core:M23` | 西北风 · Mistral |
| `core:M12` | C制·红箭-12（HJ-12） |  |  |

原版发射架共 18 个，可作为导弹 `allow`/`deny` 的原版 id：

| id | 原版名称 | id | 原版名称 |
| --- | --- | --- | --- |
| `L01` | 单联开放导轨 | `L10` | 独立遥控导弹武器站 |
| `L02` | 三联开放托架 | `L11` | 低座开放导轨 |
| `L03` | 紧凑单联筒式 | `L12` | 带观瞄罩单联筒架 |
| `L04` | 双联翻折箱式 | `L13` | 阶梯双联筒架 |
| `L05` | 双联并列筒式 | `L14` | 侧挂双联箱式 |
| `L06` | 四联集中式 | `L15` | 红箭-9 风格四联架 |
| `L07` | 四联分体式 | `L16` | 双轨开放式平台 |
| `L08` | 升降双联发射架 | `L17` | 装甲升降双联站 |
| `L09` | 封闭双联装甲箱 | `L18` | 隐藏式折叠遥控站 |

发射架字段表没有 `base`，原版发射架也不能作为 `patch`/`replace` 目标；它们只用于导弹与发射架的 `allow`/`deny` 匹配，写 `L03` 或 `core:L03` 均可。

## 主动防御 aps

共 12 个原版 APS 原型，分属三套系统；`aps.base` 必须取其中之一：

| id | 原版名称 |
| --- | --- |
| `core:APS_D_SENS` | 鸫 · 毫米波探测盒 |
| `core:APS_D_SENS_FLAT` | 鸫 · 贴合平板探测阵 |
| `core:APS_D_LNCH` | 鸫 · 双联拦截弹发射器 |
| `core:APS_D_CTRL` | 鸫 · 模拟火控配电箱 |
| `core:APS_A_SENS` | 竞技场 · 塔顶全向雷达桅杆 |
| `core:APS_A_SENS_FLAT` | 竞技场 · 分布式平板探测阵 |
| `core:APS_A_LNCH` | 竞技场 · 多联拦截弹药盒 |
| `core:APS_A_CTRL` | 竞技场 · 数字拦截控制仪 |
| `core:APS_T_SENS` | 战利品 · 平板相控阵探测板 |
| `core:APS_T_SENS_FLAT` | 战利品 · 嵌入式薄型相控阵板 |
| `core:APS_T_LNCH` | 战利品 · 旋转式双发拦截炮塔 |
| `core:APS_T_CTRL` | 战利品 · 模块化综合火控单元 |

`aps.base` 缺省取条目自身去掉 `core:` 后的 id，且必须在原版 APS 原型列表中；写自定义 `aps` 条目时优先显式写 `base`。可覆盖的 `charges`、`cooldown_s`、`range_m`、`half_angle_deg` 只在对应原型支持时允许写。

## 装饰件 part

共 74 个原版 id：

- **经典装饰（12 个）**：`antenna`、`spare`、`log`、`tow_cable`、`canvas`、`pack`、`crate`、`toolbox`、`spare_wheel`、`pioneer`、`drum`、`net`
- **编号装饰（62 个）**：`dec013`～`dec074`（`dec073` 使用加固储物箱数据，`dec074` 使用编织伪装网数据，但各自保留独立 id）

以上 id 作为 `part.base` 时必须写 `core:` 前缀。`dec...` 的完整中文名称与尺寸可在游戏装饰件目录或拆包原版目录中核对；`part.model` 只做格式与资源校验，不替换装饰件外观。

## 涂装 livery

共 72 个原版预设，id 形式为 `CAM_<系列>_<三位编号>`；作为 `base` 或条目操作目标时写 `core:CAM_...`：

| 系列 | 范围 | 数量 | 说明 |
| --- | --- | --- | --- |
| `B` | `CAM_B_001`～`CAM_B_012` | 12 | 英制 |
| `A` | `CAM_A_001`～`CAM_A_012` | 12 | 美制 |
| `S` | `CAM_S_001`～`CAM_S_008` | 8 | 苏制 |
| `R` | `CAM_R_001`～`CAM_R_004` | 4 | 俄制 |
| `D` | `CAM_D_001`～`CAM_D_012` | 12 | 德制 |
| `C` | `CAM_C_001`～`CAM_C_012` | 12 | C 系 |
| `F` | `CAM_F_001`～`CAM_F_012` | 12 | 法制 |

每个预设还带年代、用途、磨损与自定义 finish 参数；旧 `core:` 涂装 id 继续可用，联动涂装只影响引用的预设。

## 科技 research

`0.81.0` 共 76 个原版科技节点，编号连续分配：

| 前缀 | 范围 | 数量 |
| --- | --- | --- |
| `H` | `H01`～`H02` | 2 |
| `P` | `P01`～`P15` | 15 |
| `W` | `W01`～`W16` | 16 |
| `A` | `A01`～`A10` | 10 |
| `D` | `D01`～`D05` | 5 |
| `G` | `G01`～`G15` | 15 |
| `F` | `F01`～`F13` | 13 |

`research.requires` 必须写完整的 `core:<id>`，且目标必须存在于这 76 个节点中；新增 `research` 条目的 id 仍使用本包命名空间，不能写成 `core:`。

## 其他常用

| 类型 | 原版 id 与说明 |
| --- | --- |
| `audio` | 原版 `audio` 条目的音频键名；引擎动态缓存键不是核心 id |
| `voice` | `en`、`ru`、`de`、`ja`、`zh`、`he`、`es`、`fr`；新增语音使用 `包id:键名`，`voice.event` 缺省 `battle_ready` |
| `livery` | 72 个原版预设，见上表；也可在 **MOD 管理器 → 开发者** 面板核对 |
| `template` | 只引用 `official.base_lib` 的官方模板，不使用 `core:` id |

## 常见用法示例

```json
{
  "type": "composite",
  "id": "example.pack:array",
  "op": "add",
  "data": {
    "name": "示例复合层",
    "shell_mm": 0,
    "layers": [
      { "material": "core:hard", "thickness_mm": 30 },
      { "material": "core:ceramic", "thickness_mm": 60 },
      { "material": "core:rolled", "thickness_mm": 40 }
    ]
  }
}
```

```json
{
  "type": "armor",
  "id": "example.pack:new_steel",
  "op": "add",
  "data": {
    "base": "core:rolled",
    "name": "新钢",
    "protection": [1.05, 1.00, 1.02]
  }
}
```
