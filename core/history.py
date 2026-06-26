from collections import deque

class History:

    def __init__(self, max_size=500):
        self.candles = deque(maxlen=max_size)

    def add(self, candle):
        self.candles.append(candle)

    def all(self):
        return list(self.candles)

    def closes(self):
        return [c["close"] for c in self.candles]

    def last(self):
        if len(self.candles) == 0:
            return None
        return self.candles[-1]
