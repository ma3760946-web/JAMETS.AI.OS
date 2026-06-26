from core.candle import Candle

class Market:

    def __init__(self):

        self.price = 3368.00

    def next_candle(self):

        candle = Candle(self.price)

        for i in range(10):
            candle.update()

        data = candle.finish()

        self.price = data["close"]

        return data
