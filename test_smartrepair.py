"""SmartRepair 单元测试。

注意：当前只覆盖了基础档位的正常报价。hard_spot 加价、超大凹痕（oversize）、
以及非法输入（diameter <= 0）这几条分支还没有测试覆盖 ——
留作第一个 PR 来补全（见 README 的「待补测试」一节）。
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


if __name__ == "__main__":
    unittest.main()
