"""
===========================================
JAMETS.AI.OS
Module : Dashboard
Version : 0.1 Stable
Author : Aal + OpenAI
===========================================
"""

import os
from rich.console import Console
from rich.table import Table

from config import APP_NAME
from config import VERSION
from config import PAIR
from config import TIMEFRAME

console = Console()


class Dashboard:

    def __init__(self):
        pass

    def clear(self):
        os.system("clear")

    def show(self, candle, trend, signal):

        self.clear()

        table = Table(
            title=f"{APP_NAME} | {VERSION}"
        )

        table.add_column("ITEM", style="cyan", width=18)
        table.add_column("VALUE", style="green")

        table.add_row("PAIR", PAIR)
        table.add_row("TIMEFRAME", TIMEFRAME)

        table.add_row("", "")

        table.add_row("OPEN", str(candle["open"]))
        table.add_row("HIGH", str(candle["high"]))
        table.add_row("LOW", str(candle["low"]))
        table.add_row("CLOSE", str(candle["close"]))

        table.add_row("", "")

        table.add_row("EMA20
