from core.indicator import Indicator

class Trend:

    def analyze(self, closes):

        ema20 = Indicator.ema(closes, 20)
        ema50 = Indicator.ema(closes, 50)

        if ema20 is None or ema50 is None:
            return {
                "ema20": ema20,
                "ema50": ema50,
                "trend": "WAIT"
            }

        if ema20 > ema50:
            trend = "BULLISH"
        elif ema20 < ema50:
            trend = "BEARISH"
        else:
            trend = "SIDEWAYS"

        return {
            "ema20": ema20,
            "ema50": ema50,
            "trend": trend
        }
