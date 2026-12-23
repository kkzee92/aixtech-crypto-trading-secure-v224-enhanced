"""BTC strategy: multi-factor adaptive trend following with volume confirmation, regime, and confluence (v224)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import momentum_strength, regime, volume_price_confluence, rsi_proxy
from typing import Dict, Any

class BTCStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)
        mcap = data.get("market_cap", 0)
        price = data.get("price", 0)

        reg = regime(change)
        mom = momentum_strength(change)
        conf_score = volume_price_confluence(change, volume, mcap)
        rsi = rsi_proxy(change)

        base_conf = 0.50 + mom * 0.25 + abs(conf_score) * 0.15

        if change > 4.0 and conf_score > 0 and reg in ("trending", "high_volatility") and rsi < 75:
            action = "LONG_BIAS"
            conf = min(base_conf + 0.18, 0.88)
            reason = f"Strong positive momentum ({change:.1f}%) with volume confluence in {reg} regime (RSI proxy {rsi:.0f})"
        elif change > 2.0 and conf_score >= 0:
            action = "LONG_BIAS"
            conf = min(base_conf + 0.08, 0.72)
            reason = f"Positive 24h momentum with supporting factors (regime: {reg})"
        elif change < -4.0 and conf_score < 0 and rsi > 25:
            action = "SHORT_BIAS"
            conf = min(base_conf + 0.15, 0.80)
            reason = f"Strong negative momentum with volume confirmation in {reg} regime"
        elif change < -2.0:
            action = "SHORT_BIAS"
            conf = min(base_conf + 0.05, 0.65)
            reason = f"Negative momentum (regime: {reg})"
        else:
            action = "NEUTRAL"
            conf = 0.48 + mom * 0.05
            reason = f"Range-bound / low conviction in {reg} regime (RSI proxy {rsi:.0f})"

        return {"action": action, "confidence": conf, "reason": reason}
