import unittest

from risk_calculator import build_plan


class TradePlanTests(unittest.TestCase):
    def test_position_size_limits_loss_to_risk_amount(self):
        plan = build_plan(10_000, 1, 1.1000, 1.0950, 1.1100)
        self.assertAlmostEqual(plan.risk_amount, 100)
        self.assertAlmostEqual(plan.position_size, 20_000)
        self.assertAlmostEqual(plan.reward_risk_ratio, 2.0)

    def test_short_trade_uses_absolute_distance(self):
        plan = build_plan(5_000, 2, 100, 105)
        self.assertAlmostEqual(plan.position_size, 20)

    def test_invalid_risk_is_rejected(self):
        with self.assertRaises(ValueError):
            build_plan(10_000, 0, 100, 95)


if __name__ == "__main__":
    unittest.main()
