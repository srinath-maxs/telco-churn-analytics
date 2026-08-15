# Telco Customer Churn — End-to-End Analytics & ML

Predicting and reducing customer churn for a telecom provider: an end-to-end
project taking raw customer data through a warehouse, a modeled data layer, a
predictive model, and a data-backed retention strategy.

**The business question:** *Who is about to leave, why, and what should we do about it?*

## Stack
- **Python / pandas** — cleaning & exploratory analysis
- **DuckDB** — local SQL warehouse
- **dbt** — data modeling (raw → staging → feature mart)
- **scikit-learn / XGBoost** — churn prediction
- **SHAP** — model interpretation
- **Power BI / Tableau** — dashboard
- **Git / GitHub** — version control & documentation

## Dataset
IBM Telco Customer Churn — 7,043 customers, one row each, with demographics,
subscribed services, contract/billing info, and a `Churn` target (26.5% churn
rate). See [`docs/data_dictionary.md`](docs/data_dictionary.md).

## Project structure
```
telco-churn-analytics/
├── data/
│   ├── raw/            # original CSV — immutable, never edited by hand
│   └── telco.duckdb    # the warehouse (generated; gitignored)
├── scripts/
│   └── load_to_duckdb.py   # Phase 1: land raw CSV into the warehouse
├── notebooks/          # Phase 2 EDA, Phase 4 modeling
├── dbt_telco/          # Phase 3: dbt models (added later)
├── artifacts/          # Phase 4–5: saved models, SHAP outputs
├── dashboards/         # Phase 7: Power BI / Tableau files
├── docs/
│   └── data_dictionary.md
├── requirements.txt
└── README.md
```

## Setup
```bash
# 1. (recommended) create a virtual environment
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2. install dependencies
pip install -r requirements.txt

# 3. build the warehouse from the raw CSV
python scripts/load_to_duckdb.py
```
This creates `data/telco.duckdb` with a `raw.telco_churn` table and prints a
validation summary (row count, churn split, blank-TotalCharges count).

## Roadmap
- [x] **Phase 1** — Setup, warehouse & data foundation
- [ ] **Phase 2** — Cleaning & exploratory analysis
- [ ] **Phase 3** — Analytics engineering (dbt feature table)
- [ ] **Phase 4** — Predictive modeling
- [ ] **Phase 5** — Model interpretation & business insight
- [ ] **Phase 6** — Strategic retention recommendation
- [ ] **Phase 7** — Dashboard & packaging
