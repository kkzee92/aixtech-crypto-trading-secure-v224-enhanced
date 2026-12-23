"""Altcoin strategy: mean-reversion with volatility regime filters and confluence (v224)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import regime, rsi_proxy
from typing import Dict, Any

class AltStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        reg = regime(change)
        rsi = rsi_proxy(change)

        if abs(change) > 8.0 and reg == "high_volatility":
            # Mean-reversion bias in extreme moves
            if change > 8.0 and rsi > 70:
                action = "SHORT_BIAS"
                conf = 0.64
                reason = f"Extreme upside in high-vol regime — mean-reversion candidate (RSI proxy {rsi:.0f})"
            elif change < -8.0 and rsi < 30:
                action = "LONG_BIAS"
                conf = 0.66
                reason = f"Extreme downside in high-vol regime — potential mean-reversion (RSI proxy {rsi:.0f})"
            else:
                action = "NEUTRAL"
                conf = 0.50
                reason = f"High volatility observed; awaiting clearer mean-reversion setup"
        elif change > 5.0:
            action = "LONG_BIAS"
            conf = 0.58
            reason = "Positive momentum in altcoin with moderate regime"
        elif change < -5.0:
            action = "SHORT_BIAS"
            conf = 0.55
            reason = "Negative momentum in altcoin"
        else:
            action = "NEUTRAL"
            conf = 0.50
            reason = f"Neutral / ranging in {reg} regime for altcoin"
        return {"action": action, "confidence": conf, "reason": reason}
