"""DeFi narrative + technical strategy (v257)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        tvl = market_snapshot.get("tvl_change", 0)
        cmf = market_snapshot.get("cmf", 0)
        smi = market_snapshot.get("smi", 0)
        tsi = market_snapshot.get("tsi", 0)
        ofi = market_snapshot.get("ofi", 0.0)
        action = "buy" if tvl > 0.02 and cmf > 0 and smi > 0 and tsi > 0 and ofi > 0.02 else "hold"
        return {
            "action": action,
            "confidence": 0.51 if action == "buy" else 0.0,
            "size_hint": 0.008,  # smaller due to smart-contract risk
            "rationale": "TVL growth + CMF + SMI/TSI + OFI confirmation (smaller size).",
            "metadata": {"version": "v257"},
        }
