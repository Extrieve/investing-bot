
from dataclasses import dataclass

@dataclass
class RiskCaps:
    max_gross: float = 1.0
    per_trade_risk: float = 0.0075
    max_pos_weight: float = 0.15
