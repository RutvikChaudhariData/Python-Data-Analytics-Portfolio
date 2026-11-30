import pandas as pd
import numpy as np

data = {
    'Customer_ID': [101, 102, 103, 104, 105, 106],
    'Recency_Days': [5, 45, 12, 90, 3, 60],
    'Frequency': [15, 3, 10, 1, 20, 2],
    'Monetary': [3200, 450, 1800, 120, 4500, 300]
}
df = pd.DataFrame(data)

df['M_Score'] = pd.cut(df['Monetary'], bins=[0, 500, 2000, 10000], labels=[1, 2, 3]).astype(int)

df['Segment'] = np.where((df['Recency_Days'] <= 15) & (df['M_Score'] >= 2), 'VIP', 'At-Risk')

summary = df.groupby('Segment').agg(Customers=('Customer_ID', 'count'), Total_Spend=('Monetary', 'sum'))

print(df)
print("\nSegment Summary:")
print(summary)