"""
===========================================
JAMETS.AI.OS
Module : Risk Manager
Version : 0.1 Alpha
===========================================
"""


class RiskManager:

    def __init__(self, risk_percent=1.0):
        self.risk_percent = risk_percent

    def calculate(self, balance):

        risk_money = balance * (self.risk_percent / 100)

        return {
            "balance": round(balance, 2),
            "risk_money": round(risk_money, 2),
            "lot": 0.01
        }
