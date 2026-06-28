"""
JAMETS.AI.OS Configuration
"""

APP_NAME = "JAMETS.AI.OS"
VERSION = "1.0.0"

DEBUG = True

LOG_LEVEL = "INFO"

DATABASE = {
    "TYPE": "sqlite",
    "NAME": "jamets.db"
}

TRADING = {
    "MODE": "DEMO",
    "SYMBOL": "EURUSD",
    "TIMEFRAME": "M15",
    "RISK": 1.0
}
