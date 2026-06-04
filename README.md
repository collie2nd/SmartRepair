# SmartRepair

PDR（无痕凹陷修复）单点报价小工具。一个零依赖的纯 Python 函数，根据凹痕直径和是否位于难修部位估算修复报价。

## 用法

```python
from smartrepair import quote_dent

quote_dent(10)                 # 80   —— 10mm 普通凹痕
quote_dent(25, hard_spot=True) # 195  —— 25mm 难修部位，+30%
quote_dent(60)                 # 450  —— 超大凹痕统一价
```

直接运行查看演示：

```bash
python3 smartrepair.py
```

## 测试

```bash
python3 -m unittest -v
```

## 报价档位

| 凹痕直径 | 报价 |
| --- | --- |
| ≤ 10mm | 80 元 |
| ≤ 30mm | 150 元 |
| ≤ 50mm | 280 元 |
| > 50mm | 450 元 |

难修部位（棱线、车门边缘等）在上述基础上加价 30%。

## 待补测试（适合作为第一个 PR）

当前测试只覆盖了基础档位，以下分支还没有测试覆盖：

- `hard_spot=True` 的加价路径
- 超大凹痕（直径 > 50mm）走统一价
- 非法输入（直径 ≤ 0）应抛出 `ValueError`
