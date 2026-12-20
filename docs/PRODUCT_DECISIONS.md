# Product Decisions & Trade-Offs
| Decision | Alternatives Considered | Rationale & Evidence Required |
| :--- | :--- | :--- |
| Bilingual EN/DE Scenarios | English-only vs. EN+DE | DACH enterprise ERP adoption fails if German prompts degrade tool/policy accuracy |
| Pass^3 vs. Pass@1 | Single-run vs. 3-trial consistency | Enterprise finance ops require repeatable outputs; report 95% Wilson CIs |
| Rules Baseline Included | LLM-only vs. Deterministic baseline | Proves where rules beat LLMs on cost and zero-hallucination reliability |
