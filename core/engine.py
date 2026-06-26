"""
===========================================
JAMETS.AI.OS
Module : Engine
Version : 0.1 Alpha
===========================================
"""

import time

from core.market import Market
from core.dashboard import Dashboard
from core.history import History
from strategy.trend import Trend


class Engine:

    def __init__(self):

        self.running = False

        self.market = Market()

        self.dashboard = Dashboard()

        self.history = History()

        self.trend = Trend()

        self.tick = 0

    def boot(self):

        print()

        print("Loading Engine...")

        time.sleep(0.5)

        print("Loading Market...")

        time.sleep(0.5)

        print("Loading Dashboard...")

        time.sleep(0.5)

        print("Loading Strategy...")

        time.sleep(0.5)

        print()

        print("SYSTEM READY")

        time.sleep(1)

    def update_market(self):

        candle = self.market.next_candle()

        self.history.add(candle)

        return candle

    def update_strategy(self):

        closes = self.history.closes()

        result = self.trend.analyze(closes)

        return result

    def render(self, candle, trend):

        self.dashboard.show(candle, trend)

    def loop(self):

        while self.running:

            candle = self.update_market()

            trend = self.update_strategy()

            self.render(candle, trend)

            self.tick += 1

            time.sleep(1)

    def start(self):

        self.boot()

        self.running = True

        self.loop()

    def stop(self):

        self.running = False
