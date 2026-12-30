"""Alts momentum strategy (v257)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        rel = market_snapshot.get("relative_strength_btc", 1.0)
        vol_ratio = market_snapshot.get("volume_ratio", 1.0)
        cmf = market_snapshot.get("cmf", 0)
        smi = market_snapshot.get("smi", 0)
        tsi = market_snapshot.get("tsi", 0)
        cvd = market_snapshot.get("cvd", 1.0)
        ofi = market_snapshot.get("ofi", 0.0)
        liquidity = market_snapshot.get("liquidity_usd", 0)
        action = "buy" if (rel > 1.05 and vol_ratio > 1.2 and cmf > 0.05 and smi > 10
                           and tsi > 8 and cvd > 1.05 and ofi > 0.04 and liquidity > 500_000) else "hold"
        return {
            "action": action,
            "confidence": 0.55 if action == "buy" else 0.0,
            "size_hint": 0.012,
            "rationale": "Relative strength + volume + CMF + SMI/TSI + CVD + OFI + liquidity filter.",
            "metadata": {"version": "v257", "ofi": ofi},
        }
