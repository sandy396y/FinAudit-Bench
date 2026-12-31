# FinAudit-Bench v1.0: Deterministic Multi-Document Financial Due Diligence Benchmark
**FinAudit-Bench** is a reproducible evaluation suite measuring frontier LLM accuracy on cross-document financial auditing tasks. Models must reconcile conflicting primary financial summaries against raw ledgers, footnotes, side letters, and corporate registries under deterministic JSON schema verification.
![Benchmark Results](benchmark_chart.png)
## 1. Benchmark Architecture
- **15 Multi-Document Audit Tasks** spanning 5 core due diligence failure modes:
  1. `ARR_Inflation` (Non-recurring setup fees, multi-year TCV double-counting, non-renewing pilots)
  2. `Debt_Covenants` (Net Leverage Ratio triggers, Change-of-Control penalties, DSCR reserves)
  3. `Vendor_Anomalies` (Split PO threshold evasion, duplicate billing, shared-bank-account shell vendors)
  4. `Related_Party` (Undisclosed executive-owned vendors, above-market leases, forgiven executive loans)
  5. `Revenue_Cutoff` (FOB Destination premature recognition, side-letter return rights, ratable deferral errors)
- **Deterministic Verifier (`verifier.py`):** Evaluates exact integer accuracy (`num_ok`) and exact entity-ID attribution (`ids_ok`) independently of prose style.
## 2. Empirical Results
| Model | Overall Pass Rate | Numeric Accuracy (`num_ok`) | Entity Attribution (`ids_ok`) |
| :--- | :---: | :---: | :---: |
| `openai/gpt-oss-120b` | **93.3%** (14/15) | **100.0%** (15/15) | **93.3%** (14/15) |
| `openai/gpt-oss-20b` | **86.7%** (13/15) | **93.3%** (14/15) | **93.3%** (14/15) |
### Key Failure Mode Finding
While `openai/gpt-oss-120b` achieved **100% arithmetic precision**, it failed on **`VEND-03`** (cross-referencing two distinct vendor IDs sharing a bank account suffix). Smaller models (`20b`) additionally failed on **`ARR-02`** (separating multi-year contract TCV from annualized recurring revenue). This demonstrates that **relational entity resolution across noisy ledgers**—rather than pure calculation—remains a primary bottleneck for automated diligence agents.
## 3. Repository Structure
- `dataset.json`: 15 multi-document audit scenarios and ground-truth labels.
- `verifier.py`: Deterministic evaluation harness checking numeric and entity-set parity.
- `results.json`: Raw model predictions and per-task grading logs.
- `benchmark_chart.png`: Category-level pass rate comparison.
