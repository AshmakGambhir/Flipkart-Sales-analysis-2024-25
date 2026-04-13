import pandas as pd
import numpy as np
 
# ── Load ──────────────────────────────────────────────
df = pd.read_csv('../data/flipkart_sales.csv')

# ── Fix dates ─────────────────────────────────────────
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month']      = df['Order Date'].dt.month
df['Month Name'] = df['Order Date'].dt.strftime('%b')
df['Quarter']    = df['Order Date'].dt.quarter
df['Year']       = df['Order Date'].dt.year

# ── Derived columns ───────────────────────────────────
df['Avg Price Per Unit'] = (df['Total Sales (INR)'] / df['Quantity Sold']).round(2)
df['Rating Band'] = pd.cut(
    df['Customer Rating'],
    bins=[0, 2, 3, 4, 5],
    labels=['Poor (1-2)', 'Average (2-3)', 'Good (3-4)', 'Excellent (4-5)']
)

# ── Sanity checks ─────────────────────────────────────
print("Shape:", df.shape)
print("\nDate range:", df['Order Date'].min(), "→", df['Order Date'].max())
print("\nCategories:", df['Category'].unique())
print("\nPayment Methods:", df['Payment Method'].unique())
print("\nRating Bands:\n", df['Rating Band'].value_counts())

# ── Save cleaned file ─────────────────────────────────
df.to_csv('../data/flipkart_clean.csv', index=False)
print("\n✅ Cleaned file saved to data/flipkart_clean.csv")