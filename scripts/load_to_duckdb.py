"""
Phase 1 - Load the raw Telco Churn CSV into a local DuckDB warehouse.

PRINCIPLE (ELT, not ETL):
We land the data EXACTLY as it arrives, in a `raw` schema, WITHOUT cleaning it.
Cleaning and type-casting happen later, in versioned dbt SQL (Phase 3).

Why land it raw?
  - The raw layer stays a faithful, auditable copy of the source. If a
    transformation is ever wrong, you can always trace back to untouched data.
  - Transformations live in code (SQL) that is version-controlled and
    reproducible - anyone can rebuild the clean tables from raw + the SQL.
  - You never silently lose or coerce values on the way in (e.g. the 11 blank
    TotalCharges rows survive intact so YOU decide how to handle them).

Run:  python scripts/load_to_duckdb.py
"""

from pathlib import Path
import duckdb

# Resolve paths relative to the project root, so the script works no matter
# what directory you run it from.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
DB_PATH = PROJECT_ROOT / "data" / "telco.duckdb"


def main() -> None:
    # Connecting to a path that doesn't exist yet CREATES the warehouse file.
    # A .duckdb file is your whole warehouse - one file, no server to run.
    con = duckdb.connect(str(DB_PATH))

    # A dedicated schema keeps raw data separate from the clean/modeled tables
    # you'll build later. Schemas are just namespaces inside the database.
    con.execute("CREATE SCHEMA IF NOT EXISTS raw;")

    # all_varchar=true forces EVERY column to land as text.
    # That sounds odd, but it's deliberate: it guarantees nothing is coerced or
    # dropped during load (TotalCharges blanks, etc.). Staging models in Phase 3
    # will cast each column to its proper type on purpose.
    con.execute(
        """
        CREATE OR REPLACE TABLE raw.telco_churn AS
        SELECT * FROM read_csv_auto(?, all_varchar = true, header = true);
        """,
        [str(CSV_PATH)],
    )

    # --- Validate the load so you KNOW it worked (never trust silently) ---
    n_rows = con.execute("SELECT count(*) FROM raw.telco_churn").fetchone()[0]
    print(f"[ok] Loaded {n_rows} rows into raw.telco_churn  (expected 7043)")

    print("\nChurn split:")
    for churn, customers, pct in con.execute(
        """
        SELECT Churn,
               count(*)                                        AS customers,
               round(100.0 * count(*) / sum(count(*)) OVER (), 1) AS pct
        FROM raw.telco_churn
        GROUP BY Churn
        ORDER BY customers DESC;
        """
    ).fetchall():
        print(f"  {churn:>3}: {customers:>5} customers  ({pct}%)")

    blanks = con.execute(
        "SELECT count(*) FROM raw.telco_churn WHERE trim(TotalCharges) = '';"
    ).fetchone()[0]
    print(f"\n[note] Blank TotalCharges rows: {blanks} (expected 11 - handle in Phase 3)")

    con.close()
    print(f"\nWarehouse ready at: {DB_PATH}")


if __name__ == "__main__":
    main()
