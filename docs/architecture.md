# System Architecture (v257)

Layered paper-only information system:
1. Data ingestion with anomaly pre-filter, multi-source validation, CVD, and Order Flow Imbalance (OFI) tracking.
2. Multi-agent analysis on fully redacted snapshots (AI harness isolation).
3. Asset-class specific multi-factor strategies with regime-adaptive weighted confluence (incl. RSI divergence, volume profile, SMI, TSI, CVD, Stochastic K/D, and OFI proxies).
4. Deterministic RiskGate (non-bypassable, with Stochastic, OFI, and CVD checks).
5. Simulated execution.
6. Immutable HMAC-chained audit log with version metadata and correlation IDs.

Builds on patterns from zeekiankok92 and prior v2xx series.
