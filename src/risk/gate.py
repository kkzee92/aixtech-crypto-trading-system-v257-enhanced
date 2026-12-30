"""Deterministic risk gate with enhanced checks (v257)."""

from typing import Any, Dict, Tuple, List


class RiskGate:
    """Hard-coded risk rules. All signals must pass before any paper execution."""

    def __init__(self, max_heat: float = 0.10, anomaly_threshold: float = 0.22):
        self.max_heat = max_heat
        self.anomaly_threshold = anomaly_threshold

    def evaluate(
        self,
        signal: Dict[str, Any],
        portfolio_state: Dict[str, Any],
        market_context: Dict[str, Any],
    ) -> Tuple[bool, List[str]]:
        reasons: List[str] = []

        if signal.get("action") == "hold":
            return True, []

        # Anomaly veto
        if market_context.get("anomaly_score", 0) > self.anomaly_threshold:
            reasons.append("anomaly_score_exceeded")

        # Heat check
        current_heat = portfolio_state.get("current_heat", 0)
        size_hint = signal.get("size_hint", 0)
        if current_heat + size_hint > self.max_heat:
            reasons.append("position_heat_exceeded")

        # Trend strength filters (ADX, Stochastic, OFI, CVD, etc.)
        adx = market_context.get("adx", 0)
        if adx < 20 and signal.get("action") == "buy":
            reasons.append("weak_adx_for_entry")

        stoch_k = market_context.get("stoch_k", 50)
        if stoch_k > 85 and signal.get("action") == "buy":
            reasons.append("overbought_stochastic")

        ofi = market_context.get("ofi", 0.0)
        if ofi < -0.05 and signal.get("action") == "buy":
            reasons.append("negative_order_flow_imbalance")

        cvd = market_context.get("cvd", 1.0)
        if cvd < 0.95 and signal.get("action") == "buy":
            reasons.append("weak_cvd_buying_pressure")

        cci = market_context.get("cci", 0)
        if abs(cci) > 200:
            reasons.append("extreme_cci")

        williams = market_context.get("williams_r", -50)
        if williams > -20 and signal.get("action") == "buy":
            reasons.append("overbought_williams_r")

        mfi = market_context.get("mfi", 50)
        if mfi > 80 and signal.get("action") == "buy":
            reasons.append("overbought_mfi")

        cmf = market_context.get("cmf", 0)
        if cmf < -0.05 and signal.get("action") == "buy":
            reasons.append("negative_cmf")

        aroon = market_context.get("aroon_osc", 0)
        if aroon < 0 and signal.get("action") == "buy":
            reasons.append("weak_aroon_oscillator")

        rsi_div = market_context.get("rsi_divergence", 0)
        if rsi_div < -0.15 and signal.get("action") == "buy":
            reasons.append("bearish_rsi_divergence")

        smi = market_context.get("smi", 0)
        if smi < -30 and signal.get("action") == "buy":
            reasons.append("negative_smi_momentum")

        tsi = market_context.get("tsi", 0)
        if tsi < -25 and signal.get("action") == "buy":
            reasons.append("negative_tsi_momentum")

        # Liquidity
        if market_context.get("liquidity_usd", 0) < 100_000:
            reasons.append("insufficient_liquidity")

        approved = len(reasons) == 0
        return approved, reasons
