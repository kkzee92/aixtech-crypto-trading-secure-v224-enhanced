"""ETH strategy: momentum + relative strength approximation with RSI and regime filters (v224)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import regime, rsi_proxy, momentum_strength
from typing import Dict, Any

class ETHStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        reg = regime(change)
        rsi = rsi_proxy(change)
        mom = momentum_strength(change)

        # Relative strength proxy: magnitude and direction vs typical major moves
        if change > 3.0 and rsi < 70 and reg != "high_volatility":
            action = "LONG_BIAS"
            conf = 0.62 + mom * 0.12
            reason = f"Positive momentum with relative strength indication (regime {reg}, RSI proxy {rsi:.0f})"
        elif change < -3.5 and rsi > 30:
            action = "SHORT_BIAS"
            conf = 0.60 + mom * 0.10
            reason = f"Underperforming / negative relative strength in {reg} regime"
        else:
            action = "NEUTRAL"
            conf = 0.52
            reason = f"ETH relative strength monitoring - neutral in {reg} regime"
        return {"action": action, "confidence": conf, "reason": reason}
