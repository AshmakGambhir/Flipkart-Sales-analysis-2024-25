import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

os.makedirs('outputs', exist_ok=True)
sns.set_theme(style='whitegrid', palette='muted')

df = pd.read_csv('../data/flipkart_clean.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])

# ════════════════════════════════════════════════════
# CHART 1 — Sales by Category (Bar)
# ════════════════════════════════════════════════════
cat_sales = df.groupby('Category')['Total Sales (INR)'].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 5))
cat_sales.plot(kind='bar', ax=ax, color='steelblue', edgecolor='white')
ax.set_title('Total Sales by Category', fontsize=14, fontweight='bold')
ax.set_xlabel('Category')
ax.set_ylabel('Total Sales (INR)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('outputs/01_sales_by_category.png', dpi=150)
plt.close()
print("✅ Chart 1 saved")

# ════════════════════════════════════════════════════
# CHART 2 — Monthly Sales Trend (Line)
# ════════════════════════════════════════════════════
monthly = df.groupby(['Year', 'Month'])['Total Sales (INR)'].sum().reset_index()
monthly['Period'] = pd.to_datetime(monthly[['Year', 'Month']].assign(day=1))
monthly = monthly.sort_values('Period')

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(monthly['Period'], monthly['Total Sales (INR)'], marker='o', color='steelblue', linewidth=2)
ax.fill_between(monthly['Period'], monthly['Total Sales (INR)'], alpha=0.1, color='steelblue')
ax.set_title('Monthly Sales Trend', fontsize=14, fontweight='bold')
ax.set_ylabel('Total Sales (INR)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('outputs/02_monthly_trend.png', dpi=150)
plt.close()
print("✅ Chart 2 saved")

# ════════════════════════════════════════════════════
# CHART 3 — Payment Method Split (Pie)
# ════════════════════════════════════════════════════
pay = df['Payment Method'].value_counts()

fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(pay, labels=pay.index, autopct='%1.1f%%', startangle=140,
       colors=sns.color_palette('muted', len(pay)))
ax.set_title('Payment Method Distribution', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/03_payment_methods.png', dpi=150)
plt.close()
print("✅ Chart 3 saved")

# ════════════════════════════════════════════════════
# CHART 4 — Avg Rating by Category (Horizontal Bar)
# ════════════════════════════════════════════════════
avg_rating = df.groupby('Category')['Customer Rating'].mean().sort_values()

fig, ax = plt.subplots(figsize=(9, 5))
avg_rating.plot(kind='barh', ax=ax, color='coral', edgecolor='white')
ax.set_title('Average Customer Rating by Category', fontsize=14, fontweight='bold')
ax.set_xlabel('Avg Rating')
ax.axvline(df['Customer Rating'].mean(), color='navy', linestyle='--', label='Overall Avg')
ax.legend()
plt.tight_layout()
plt.savefig('outputs/04_rating_by_category.png', dpi=150)
plt.close()
print("✅ Chart 4 saved")

# ════════════════════════════════════════════════════
# CHART 5 — Price vs Rating Scatter
# ════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(9, 5))
for cat in df['Category'].unique():
    subset = df[df['Category'] == cat]
    ax.scatter(subset['Price (INR)'], subset['Customer Rating'],
               label=cat, alpha=0.6, s=40)
ax.set_title('Price vs Customer Rating by Category', fontsize=14, fontweight='bold')
ax.set_xlabel('Price (INR)')
ax.set_ylabel('Customer Rating')
ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)
plt.tight_layout()
plt.savefig('outputs/05_price_vs_rating.png', dpi=150)
plt.close()
print("✅ Chart 5 saved")

# ════════════════════════════════════════════════════
# SUMMARY TABLE — printed to console
# ════════════════════════════════════════════════════
print("\n" + "="*55)
print("BUSINESS SUMMARY")
print("="*55)
summary = df.groupby('Category').agg(
    Total_Sales    = ('Total Sales (INR)', 'sum'),
    Avg_Price      = ('Price (INR)', 'mean'),
    Avg_Qty        = ('Quantity Sold', 'mean'),
    Avg_Rating     = ('Customer Rating', 'mean'),
    Num_Orders     = ('Order ID', 'count')
).round(2).sort_values('Total_Sales', ascending=False)

print(summary.to_string())
summary.to_csv('outputs/category_summary.csv')
print("\n✅ Summary saved to outputs/category_summary.csv")