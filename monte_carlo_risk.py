import numpy as np

np.random.seed(42)
trials = 10000

units = np.random.normal(loc=500, scale=50, size=trials)

prices = np.random.uniform(low=18, high=22, size=trials)

revenue = units * prices

mean_rev, p05, p95 = np.mean(revenue), np.percentile(revenue, 5), np.percentile(revenue, 95)

print(f"Expected Revenue: ${mean_rev:,.2f}")
print(f"5th Percentile (Downside Risk): ${p05:,.2f}")
print(f"95th Percentile (Upside): ${p95:,.2f}")