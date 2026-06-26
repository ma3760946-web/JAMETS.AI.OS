import random

class Candle:

    def __init__(self, open_price):

        self.open = open_price
        self.high = open_price
        self.low = open_price
        self.close = open_price

    def update(self):

        move = random.uniform(-0.8,0.8)

        self.close += move

        if self.close > self.high:
            self.high = self.close

        if self.close < self.low:
            self.low = self.close

    def finish(self):

        return {

            "open":round(self.open,2),
            "high":round(self.high,2),
            "low":round(self.low,2),
            "close":round(self.close,2)

        }
