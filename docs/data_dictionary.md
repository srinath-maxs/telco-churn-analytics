# Data Dictionary — Telco Customer Churn

**Source:** IBM sample dataset (`WA_Fn-UseC_-Telco-Customer-Churn.csv`), via Kaggle.
**Grain:** One row per customer. **Rows:** 7,043. **Columns:** 21.
**Target variable:** `Churn`.

Each row is a single telecom customer at a snapshot in time, describing who they
are, which services they subscribe to, their contract and billing, and whether
they churned.

---

## Identifier

| Column | Type | Description | Notes |
|---|---|---|---|
| `customerID` | string | Unique customer identifier | Unique across all 7,043 rows. Not a feature — drop before modeling. |

## Demographics

| Column | Type | Values | Description |
|---|---|---|---|
| `gender` | string | `Male`, `Female` | Customer's gender. |
| `SeniorCitizen` | int | `0`, `1` | Whether the customer is a senior citizen. ⚠️ Encoded `0/1` while every other yes/no field uses `"Yes"/"No"` — standardize for consistency. |
| `Partner` | string | `Yes`, `No` | Whether the customer has a partner. |
| `Dependents` | string | `Yes`, `No` | Whether the customer has dependents. |

## Account & Tenure

| Column | Type | Values | Description |
|---|---|---|---|
| `tenure` | int | 0–72 | Number of months the customer has stayed with the company. `0` = brand-new customer (drives the blank `TotalCharges`, see below). |
| `Contract` | string | `Month-to-month`, `One year`, `Two year` | The customer's contract term. Strong churn signal — month-to-month churns far more. |
| `PaperlessBilling` | string | `Yes`, `No` | Whether the customer uses paperless billing. |
| `PaymentMethod` | string | `Electronic check`, `Mailed check`, `Bank transfer (automatic)`, `Credit card (automatic)` | How the customer pays. |

## Services

| Column | Type | Values | Description |
|---|---|---|---|
| `PhoneService` | string | `Yes`, `No` | Whether the customer has phone service. |
| `MultipleLines` | string | `Yes`, `No`, `No phone service` | Whether the customer has multiple lines. Third value applies when `PhoneService = No`. |
| `InternetService` | string | `DSL`, `Fiber optic`, `No` | Customer's internet service type. `No` = no internet at all. |
| `OnlineSecurity` | string | `Yes`, `No`, `No internet service` | Online security add-on. |
| `OnlineBackup` | string | `Yes`, `No`, `No internet service` | Online backup add-on. |
| `DeviceProtection` | string | `Yes`, `No`, `No internet service` | Device protection add-on. |
| `TechSupport` | string | `Yes`, `No`, `No internet service` | Tech support add-on. Notable churn signal. |
| `StreamingTV` | string | `Yes`, `No`, `No internet service` | Streaming TV add-on. |
| `StreamingMovies` | string | `Yes`, `No`, `No internet service` | Streaming movies add-on. |

> **The `"No internet service"` / `"No phone service"` quirk:** these seven columns
> carry a third category for customers who lack the underlying base service. It is
> *not* missing data — it's structurally meaningful. In Phase 3 you'll decide
> whether to collapse it to `"No"` (simpler) or keep it (retains the "has no
> internet" signal, which correlates with churn).

## Charges

| Column | Type | Description | Notes |
|---|---|---|---|
| `MonthlyCharges` | float | The amount charged to the customer monthly. | Clean numeric. |
| `TotalCharges` | string ⚠️ | The total amount charged over the customer's lifetime. | **Stored as text, not numeric.** 11 rows are blank (`" "`), all with `tenure = 0` (never billed a full cycle). Must be cast to numeric and the blanks handled deliberately in Phase 3 (e.g. set to `0`, or to `MonthlyCharges`, or drop — a documented decision). |

## Target

| Column | Type | Values | Description |
|---|---|---|---|
| `Churn` | string | `Yes`, `No` | **Target.** Whether the customer left within the last month. Class balance: 26.5% `Yes` / 73.5% `No` — mildly imbalanced, so evaluate models on precision/recall/ROC-AUC, not accuracy. |

---

## Known data-quality issues (carry into Phase 2/3)
1. **`TotalCharges` is text with 11 blanks** (all `tenure = 0`). Cast + handle explicitly.
2. **`SeniorCitizen` uses `0/1`** while other binaries use `Yes/No`. Standardize.
3. **Seven service columns have a `"No … service"` third value.** Decide collapse vs. keep.
4. **`customerID` is an identifier, not a feature.** Exclude from the model.
