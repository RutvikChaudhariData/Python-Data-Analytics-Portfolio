import sqlite3
import pandas as pd

data = {
    'Customer_ID': [101, 102, 101, 103, 104, 101, 103, 102],
    'Amount': [600, 200, 850, 700, 1500, 450, 500, 300]
}
df = pd.DataFrame(data)
conn = sqlite3.connect(':memory:')
df.to_sql('orders', conn, index=False)

query = """
WITH customer_totals AS (
    SELECT
        Customer_ID,
        COUNT(*) AS order_count,
        SUM(Amount) AS total_spend
    FROM orders
    GROUP BY Customer_ID
)
SELECT
    Customer_ID,
    order_count,
    total_spend,
    ROUND(total_spend * 1.0 / order_count, 2) AS avg_order_value
FROM customer_totals
WHERE order_count >= 2 AND total_spend > 1000
ORDER BY total_spend DESC
"""

result = pd.read_sql_query(query, conn)

print(result)
conn.close()