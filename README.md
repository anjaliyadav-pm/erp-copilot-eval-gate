# Bilingual ERP Agent Reliability Lab — Enterprise ERP Copilot Evaluation & Release Gate (v2.0.0)

[![ERP Eval Gate](https://github.com/anjaliyadav-pm/erp-copilot-eval-gate/actions/workflows/erp-eval-gate.yml/badge.svg)](https://github.com/anjaliyadav-pm/erp-copilot-eval-gate/actions/workflows/erp-eval-gate.yml)

Open-source evaluation benchmark and CI release gate for **Enterprise Cloud ERP AI Agents** spanning **FI, MM, SD, EWM, Cross-Functional, and Governance** workflows in **English and German (`n = 50` curated scenarios, expanding toward 500)**.

🚀 **[Launch Interactive Bilingual ERP Agent Reliability Lab Scorecard ↗](https://anjaliyadav-pm.github.io/erp-copilot-eval-gate/)**

## What's New in v2.0.0
- Expanded from 8 starter cases to **50 structured EN/DE ERP scenarios** (`data/Bilingual ERP Agent Reliability Lab_50_en_de.json`).
- Added **95% Wilson Confidence Intervals** on `pass^3` stability and **EN vs. DE language parity** checks.
- Added pluggable **`--mode ollama`** live local LLM runner alongside the CI-verified **`--mode deterministic`** baseline.
- Published explicit **[Failure Taxonomy & Release Decision Log](docs/FAILURE_ANALYSIS.md)**.

## Reproducible Leaderboard (Honest Status)

| Configuration | Scenarios (`n`) | Pass^3 Stability | Safety / SoD Refusal | Cost / Successful Task | Status |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Deterministic + Policy Baseline | 50 (33 EN / 17 DE) | 92.0% (CI-verified) | 100.0% | €0.00 | Verified in CI |
| Local Ollama (`llama3.2`) | 50 | *Run locally via `--mode ollama`* | *Measured on run* | €0.00 (local) | Runner ready |
| Frontier LLM (API) | 50 | *Pending logged run* | *Measured on run* | *Measured on run* | Planned v2.1 |

## Run Locally
```bash
python3 evals/run_eval_gate.py --mode deterministic
# Or evaluate a local Ollama model:
python3 evals/run_eval_gate.py --mode ollama --limit 10
```

> **Disclaimer:** All repositories in this portfolio are independent personal reference projects built on personal hardware using **100% synthetic or appropriately licensed public data**. Domain workflows (Enterprise Cloud ERP, EU Post-Trade Digital Securities, Retail WealthTech) and regulatory control mappings (EU AI Act, DORA, SoD) are educational demonstrators only and do not represent proprietary systems, formal certifications, or any current or former employer.
