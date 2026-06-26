"""
===========================================
JAMETS.AI.OS
Module : Sniper Strategy
Version : 0.1 Alpha
===========================================
"""


class Sniper:

    def signal(self, trend):

        direction = trend["trend"]

        if direction == "BULLISH":
            return {
                "signal": "BUY",
                "score": 80
            }

        if direction == "BEARISH":
            return {
                "signal": "SELL",
                "score": 80
            }

        return {
            "signal": "WAIT",
            "score": 0
        }
