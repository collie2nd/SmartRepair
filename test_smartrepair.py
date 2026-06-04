"""SmartRepair 单元测试。

覆盖：基础档位、档位边界、hard_spot 加价、超大凹痕（oversize），
以及非法输入（diameter <= 0）应抛 ValueError。
"""
import unittest

from smartrepair import quote_dent


class TestQuoteDent(unittest.TestCase):
    def test_small_dent(self):
        self.assertEqual(quote_dent(8), 80)

    def test_medium_dent(self):
        self.assertEqual(quote_dent(25), 150)

    def test_large_dent(self):
        self.assertEqual(quote_dent(45), 280)

    def test_tier_boundary(self):
        # 正好等于档位上限时，应落在该档
        self.assertEqual(quote_dent(10), 80)
        self.assertEqual(quote_dent(30), 150)
        self.assertEqual(quote_dent(50), 280)

    def test_hard_spot_surcharge(self):
        # 难修部位在基础价上加价 30%（四舍五入）
        self.assertEqual(quote_dent(25, hard_spot=True), 195)  # round(150 * 1.3)
        self.assertEqual(quote_dent(8, hard_spot=True), 104)   # round(80 * 1.3)

    def test_oversize_dent(self):
        # 超过最大档位（50mm）走统一价 450
        self.assertEqual(quote_dent(51), 450)
        self.assertEqual(quote_dent(100), 450)

    def test_invalid_diameter_raises(self):
        # 直径必须为正数，否则抛 ValueError
        with self.assertRaises(ValueError):
            quote_dent(0)
        with self.assertRaises(ValueError):
            quote_dent(-5)


if __name__ == "__main__":
    unittest.main()
