"""Enhanced multi-factor anomaly detection for data feeds under zero-trust model (v224)."""

from typing import Dict, Any

class AnomalyDetector:
    def __init__(self, extreme_threshold: float = 45.0, volume_anomaly_factor: float = 100.0):
        self.extreme_threshold = extreme_threshold
        self.volume_anomaly_factor = volume_anomaly_factor

    def is_anomalous(self, data: Dict[str, Any]) -> bool:
        if not data or "error" in data:
            return True
        price = data.get("price", 0)
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)
        mcap = data.get("market_cap", 0)

        if price <= 0 or not isinstance(price, (int, float)):
            return True
        if abs(change) > self.extreme_threshold:
            return True
        # Volume zero or extremely low for assets with meaningful market cap
        if volume <= 0 and mcap > 1e6:
            return True
        # Extreme volume relative to rough expectation (basic)
        if volume > 0 and mcap > 0 and (volume / mcap) > self.volume_anomaly_factor:
            return True
        # Negative market cap or price inconsistency
        if mcap < 0:
            return True
        return False
