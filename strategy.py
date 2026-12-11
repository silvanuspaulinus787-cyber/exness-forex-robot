
"""
EXNESS FOREX ROBOT
Trend and signal detection
"""

FAST_EMA = 9
SLOW_EMA = 21
RSI_PERIOD = 14


def calculate_ema(prices, period):
    if len(prices) < period:
        return None

    ema = sum(prices[:period]) / period
    multiplier = 2 / (period + 1)

    for price in prices[period:]:
        ema = (price - ema) * multiplier + ema

    return ema


def calculate_rsi(prices, period=14):
    if len(prices) < period + 1:
        return None

    changes = [
        prices[i] - prices[i - 1]
        for i in range(len(prices) - period, len(prices))
    ]

    gains = [x for x in changes if x > 0]
    losses = [-x for x in changes if x < 0]

    average_gain = sum(gains) / period
    average_loss = sum(losses) / period

    if average_loss == 0:
        return 100 if average_gain > 0 else 50

    rs = average_gain / average_loss
    return 100 - (100 / (1 + rs))


def generate_signal(closing_prices):

    fast = calculate_ema(closing_prices, FAST_EMA)
    slow = calculate_ema(closing_prices, SLOW_EMA)
    rsi = calculate_rsi(closing_prices, RSI_PERIOD)

    if fast is None or slow is None or rsi is None:
        return "WAIT"

    if fast > slow and 50 < rsi < 70:
        return "BUY"

    if fast < slow and 30 < rsi < 50:
        return "SELL"

    return "WAIT"


if __name__ == "__main__":
    print("Strategy engine ready.")
    print("No trades will be executed.")
