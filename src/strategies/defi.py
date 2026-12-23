"""DeFi strategy: liquidity/volume confluence with momentum and risk flags (v224)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import volume_price_confluence, regime, rsi_proxy
from typing import Dict, Any

class DeFiStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)
        mcap = data.get("market_cap", 0)
        reg = regime(change)
        conf_score = volume_price_confluence(change, volume, mcap)
        rsi = rsi_proxy(change)

        if change > 6.0 and conf_score > 0.1 and reg != "high_volatility":
            action = "LONG_BIAS"
            conf = 0.68
            reason = f"Positive liquidity/volume confluence supporting upside in {reg} regime"
        elif change < -6.0 and conf_score < -0.05:
            action = "SHORT_BIAS"
            conf = 0.65
            reason = f"Negative momentum with volume confirmation — elevated protocol risk flag"
        else:
            action = "NEUTRAL"
            conf = 0.53
            reason = f"DeFi monitoring: moderate activity in {reg} regime (RSI proxy {rsi:.0f})"
        return {"action": action, "confidence": conf, "reason": reason}
