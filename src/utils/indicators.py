"""Proxy indicator utilities for multi-factor strategies (v224)."""

from typing import Dict, Any

def momentum_strength(change_24h: float) -> float:
    """Normalized momentum strength proxy [0, 1]."""
    return min(abs(change_24h) / 15.0, 1.0)

def regime(change_24h: float) -> str:
    """Simple regime classification based on 24h move."""
    abs_c = abs(change_24h)
    if abs_c > 12.0:
        return "high_volatility"
    elif abs_c > 3.5:
        return "trending"
    else:
        return "ranging"

def volume_price_confluence(change_24h: float, volume_24h: float, market_cap: float) -> float:
    """Rough confluence score: positive when volume supports price direction."""
    if market_cap <= 0 or volume_24h <= 0:
        return 0.0
    vol_ratio = volume_24h / market_cap
    direction = 1 if change_24h > 0 else -1
    # Higher volume relative to mcap boosts conviction in the direction
    return direction * min(vol_ratio * 5.0, 0.4)

def rsi_proxy(change_24h: float) -> float:
    """Crude RSI-like proxy from single-period change (0-100 scale)."""
    # Map change roughly: large positive -> overbought, large negative -> oversold
    normalized = max(min(change_24h / 20.0, 1.0), -1.0)
    return 50 + normalized * 40
