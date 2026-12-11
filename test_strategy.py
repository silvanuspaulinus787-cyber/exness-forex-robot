
import unittest

from strategy import (
    calculate_ema,
    calculate_rsi,
    generate_signal
)


class TestTradingStrategy(unittest.TestCase):

    def test_ema_calculation(self):
        prices = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        result = calculate_ema(prices, 3)
        self.assertAlmostEqual(result, 8)

    def test_rsi_calculation(self):
        prices = list(range(1, 17))
        result = calculate_rsi(prices)
        self.assertEqual(result, 100)

    def test_flat_market_rsi(self):
        prices = [5] * 15
        result = calculate_rsi(prices)
        self.assertEqual(result, 50)

    def test_insufficient_data(self):
        prices = [1, 2, 3]
        self.assertEqual(generate_signal(prices), "WAIT")

    def test_signal_is_valid(self):
        prices = list(range(1, 31))
        result = generate_signal(prices)
        self.assertIn(result, ["BUY", "SELL", "WAIT"])


if __name__ == "__main__":
    unittest.main()
