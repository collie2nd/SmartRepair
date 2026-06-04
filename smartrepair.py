"""SmartRepair — PDR（无痕凹陷修复）单点报价工具。

提供一个纯函数 quote_dent()，根据凹痕直径和是否位于难修部位估算修复报价。
无第三方依赖，标准库即可运行。
"""

# (直径上限 mm, 该档报价 元)，按从小到大排列
SIZE_TIERS = (
    (10, 80),
    (30, 150),
    (50, 280),
)
# 超过最大档位的大凹痕统一价
OVERSIZE_PRICE = 450
# 棱线 / 车门边缘等难修部位的加价系数
HARD_SPOT_SURCHARGE = 1.3


def quote_dent(diameter_mm, hard_spot=False):
    """估算单个凹痕的修复报价（单位：元）。

    参数
    ----
    diameter_mm : int | float
        凹痕直径，毫米，必须为正数。
    hard_spot : bool
        是否位于棱线、车门边缘等难修部位。

    返回
    ----
    int
        估算报价（元）。

    异常
    ----
    ValueError
        当 diameter_mm 不是正数时。
    """
    if diameter_mm <= 0:
        raise ValueError("凹痕直径必须为正数，收到: %r" % (diameter_mm,))

    price = OVERSIZE_PRICE
    for max_d, tier_price in SIZE_TIERS:
        if diameter_mm <= max_d:
            price = tier_price
            break

    if hard_spot:
        price = round(price * HARD_SPOT_SURCHARGE)

    return price


if __name__ == "__main__":
    # 简单演示
    print("10mm 普通凹痕:", quote_dent(10), "元")
    print("25mm 难修部位:", quote_dent(25, hard_spot=True), "元")
    print("60mm 大凹痕:", quote_dent(60), "元")
