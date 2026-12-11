
"""
EXNESS FOREX TRADING ROBOT
Version 1.0 - Safe development mode
"""

# Trading configuration
BROKER = "Exness"
PLATFORM = "MT5"
TIMEFRAME = "M10"

# Account settings
ACCOUNT_MODE = "DEMO"
RISK_PERCENT = 1.0

# Trading settings
FAST_EMA = 9
SLOW_EMA = 21
RSI_PERIOD = 14

# Safety settings
LIVE_TRADING = False
MAX_OPEN_TRADES = 1


def check_configuration():
    print("EXNESS FOREX ROBOT")
    print("-------------------")
    print("Broker:", BROKER)
    print("Platform:", PLATFORM)
    print("Timeframe:", TIMEFRAME)
    print("Account:", ACCOUNT_MODE)
    print("Risk:", str(RISK_PERCENT) + "%")
    print("Fast EMA:", FAST_EMA)
    print("Slow EMA:", SLOW_EMA)
    print("RSI:", RSI_PERIOD)
    print("Live trading:", LIVE_TRADING)
    print("Maximum open trades:", MAX_OPEN_TRADES)
    print("-------------------")
    print("Robot configuration loaded successfully.")
    print("No trades will be executed.")


if __name__ == "__main__":
    check_configuration()
