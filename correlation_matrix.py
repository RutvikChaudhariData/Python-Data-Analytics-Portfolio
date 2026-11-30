import pandas as pd

data = {
    'Ad_Spend': [100, 200, 300, 400, 500, 600],
    'Website_Visits': [1200, 2300, 3100, 4200, 5100, 6300],
    'Support_Tickets': [15, 14, 16, 13, 15, 14],
    'Revenue': [1100, 2150, 3050, 4100, 5050, 6200]
}
df = pd.DataFrame(data)

corr_matrix = df.corr()

rev_drivers = corr_matrix['Revenue'].sort_values(ascending=False)

print("Full Correlation Matrix:")
print(corr_matrix.round(3))
print("\nRanked Revenue Drivers:")
print(rev_drivers.round(3))