import duckdb

con = duckdb.connect("data/telco.duckdb")

con.sql("""
    SELECT Contract,
           count(*) AS customers,
           round(100.0 * avg(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END), 1) AS churn_pct
    FROM raw.telco_churn
    GROUP BY Contract
    ORDER BY churn_pct DESC
""").show()
