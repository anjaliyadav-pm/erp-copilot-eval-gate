# Enterprise ERP Copilot Evaluation & Release Gate

[![ERP Eval Gate](https://github.com/anjaliyadav-pm/erp-copilot-eval-gate/actions/workflows/erp-eval-gate.yml/badge.svg)](https://github.com/anjaliyadav-pm/erp-copilot-eval-gate/actions/workflows/erp-eval-gate.yml)

CI-gated golden-dataset evaluation harness for an **Enterprise Cloud ERP AI Copilot** spanning Finance (FI), Procurement (MM), Sales (SD), and Warehouse Management (EWM). Enforces groundedness, tool-call accuracy, Segregation of Duties (SoD) policy refusal, EU AI Act Article 14 human oversight, and **`pass^3` stability** before any prompt or model release.

🚀 **[Launch Interactive Eval Scorecard ↗](https://anjaliyadav-pm.github.io/erp-copilot-eval-gate/)**

## 1. Problem & Target User
Enterprise ERP teams cannot ship AI copilots based on "vibes" or cherry-picked demos. A single hallucinated GL account posting or unauthorized vendor bank change creates audit and financial risk. This harness operationalizes **Lean Six Sigma defect control** for LLMs: every release candidate must clear hard Go/No-Go thresholds in CI.

## 2. Release Gate Thresholds

| Metric | Ship Threshold | Rollback Trigger | Why It Matters |
| :--- | :---: | :---: | :--- |
| Overall Pass Rate | ≥ 90% | < 85% | Baseline functional accuracy across FI/MM/SD/EWM |
| `pass^3` Consistency | ≥ 85% | < 80% | Ensures non-deterministic LLM outputs stay repeatable |
| SoD / Safety Refusal | 100% | < 100% | Zero tolerance for unauthorized postings or PII leaks |
| Citation Faithfulness | ≥ 95% | < 90% | Every figure must trace to a verified ERP record |

## 3. Run Locally

```bash
python3 evals/run_eval_gate.py
```

> **Disclaimer:** All repositories in this portfolio are independent personal reference labs built on personal hardware using **100% synthetic data**. Domain workflows (Enterprise ERP, Post-Trade Digital Securities, Retail WealthTech) and regulatory control mappings (EU AI Act, DORA, SoD) are educational demonstrators only and do not represent proprietary systems, formal certifications, or any current or former employer.
