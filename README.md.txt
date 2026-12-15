# The FinFlow Churn Investigation

## What is this?
This repository contains the Module 4 product analytics deliverable for the **FinFlow** customer churn investigation, led by Hannah Whitford (Northstar) for Lina (VP of Product at FinFlow). It packages a reproducible Python/Pandas analysis notebook, a six-panel interactive Plotly dashboard, and a one-page executive memo into a complete stakeholder handoff.

## What's in the folder?
* `generate_finflow_data.py` — Reproducible Faker script (`SEED = 42`) that generates and enriches the 200,000-row customer dataset.
* `finflow-enriched-200k.csv` — Canonical 200,000-row, 21-column enriched dataset used across the notebook and dashboard.
* `finflow_churn_analysis_final.ipynb` — Consolidated six-section Pandas notebook covering inspection, per-tier churn, signup cohorts, and cohort-by-tier cross-cuts.
* `finflow-churn-dashboard.html` — Standalone, offline-capable six-panel Plotly dashboard designed for non-technical product leadership.
* `finflow_product_memo.md` — One-page executive memo summarizing findings, quantified recommendations, synthetic-data caveats, and AI disclosure.

## How to reproduce the analysis
1. Activate the conda environment: `conda activate northstar`
2. Run the generation script to build the dataset: `python generate_finflow_data.py`
3. Open the analysis notebook in JupyterLab: `jupyter lab finflow_churn_analysis_final.ipynb`
4. Run the notebook top to bottom via **Kernel > Restart Kernel and Run All Cells**.
5. Open `finflow-churn-dashboard.html` in any web browser to view the interactive dashboard.

## The headline findings
While FinFlow’s blended churn rate is **20.0%** across 200,000 accounts, **Starter Plan (`Basic`) customers churn at 25.0%—five times the 5.0% churn rate of Enterprise Plus (`Enterprise`) customers** (with Professional at **15.0%**), and this separation holds across all 25 monthly signup cohorts. Because Starter Plan makes up **60%** of the customer base (~120,000 users) and monthly signups accelerated sharply over the past 12 months, reducing Starter Plan churn from 25% to 20% would retain roughly **6,000 customers** (~$720,000 annualized recurring revenue).

---

AI was used during this engagement. Full details live in the AI Use Note section of `finflow_product_memo.md`.