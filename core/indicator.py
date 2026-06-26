class Indicator:

    @staticmethod
    def ema(values, period):

        if len(values) < period:
            return None

        k = 2 / (period + 1)

        ema = sum(values[:period]) / period

        for price in values[period:]:
            ema = (price * k) + (ema * (1 - k))

        return round(ema, 2)
