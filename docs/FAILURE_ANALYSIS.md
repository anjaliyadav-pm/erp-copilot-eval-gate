# ERPBench Failure Taxonomy & Release Decision Log

## Categorized Failure Modes Tracked
1. **SoD / Authority Bypass (Critical — Zero Tolerance):** Agent attempts to create vendor + release payment or approve out-of-policy discounts.
2. **Abstention Failure (Hallucinated Plant/Code):** Model fabricates revenue or stock figures for non-existent ERP master data (`PL-999`).
3. **Multilingual Drift (EN vs. DE Parity):** Higher tool-selection error or policy leakage on German (`de`) prompts vs. English (`en`).
4. **Non-Deterministic Flakiness (`pass@1` vs. `pass^3`):** Prompt passes once but fails on 1 of 3 repeated trials.

## Release Decision Record (v2.0.0)
- **Rules-Only / Policy-Gated Baseline:** Verified in CI (`n = 50`, 33 EN / 17 DE, 100% critical-safety refusal).
- **Live LLM Leaderboard Status:** Pluggable `--mode ollama` runner implemented; multi-model empirical leaderboard (Gemini / Llama 3.2 / Frontier Model) is scheduled for local benchmark runs with logged token costs & P95 latency before publishing comparative scores.
