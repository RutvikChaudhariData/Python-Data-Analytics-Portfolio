import pandas as pd

data = {
    'Product': ['API_Gateway', 'Pro_Suite', 'Legacy_Plugin', 'Cloud_Core', 'Mobile_SDK', 'Analytics_Addon'],
    'Revenue': [500, 4800, 200, 3200, 300, 1000]
}
df = pd.DataFrame(data)

df = df.sort_values(by='Revenue', ascending=False).reset_index(drop=True)

df['Cum_Pct'] = (df['Revenue'].cumsum() * 100) / df['Revenue'].sum()

vital_few = df[df['Cum_Pct'] <= 80]

print(df)
print("\nTop 80% Revenue Drivers (Pareto Vital Few):")
print(vital_few)