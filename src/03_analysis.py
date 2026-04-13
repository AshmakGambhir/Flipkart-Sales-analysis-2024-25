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
# ANALYSIS 1 — Revenue vs Satisfaction Matrix
# (The "Strategic Quadrant" — consulting favourite)
# ════════════════════════════════════════════════════
cat_summary = df.groupby('Category').agg(
    Total_Sales=('Total Sales (INR)', 'sum'),
    Avg_Rating=('Customer Rating', 'mean')
).reset_index()

avg_sales  = cat_summary['Total_Sales'].mean()
avg_rating = cat_summary['Avg_Rating'].mean()

fig, ax = plt.subplots(figsize=(10, 7))
colors = ['steelblue', 'coral', 'green', 'purple', 'orange']

for i, row in cat_summary.iterrows():
    ax.scatter(row['Avg_Rating'], row['Total_Sales'], s=300,
               color=colors[i], zorder=5)
    ax.annotate(row['Category'],
                xy=(row['Avg_Rating'], row['Total_Sales']),
                xytext=(8, 4), textcoords='offset points', fontsize=11)

# Quadrant lines
ax.axvline(avg_rating, color='grey', linestyle='--', linewidth=1)
ax.axhline(avg_sales, color='grey', linestyle='--', linewidth=1)

# Quadrant labels
ax.text(avg_rating + 0.01, avg_sales * 1.02, '⭐ STAR\n(Protect & Grow)',
        color='green', fontsize=9)
ax.text(avg_rating - 0.065, avg_sales * 1.02, '⚠️ HIGH RISK\n(Revenue at Risk)',
        color='red', fontsize=9)
ax.text(avg_rating + 0.01, avg_sales * 0.96, '💎 HIDDEN GEM\n(Invest & Scale)',
        color='steelblue', fontsize=9)
ax.text(avg_rating - 0.065, avg_sales * 0.96, '❌ DIVEST\n(Rethink Strategy)',
        color='grey', fontsize=9)

ax.set_title('Revenue vs Customer Satisfaction Matrix\n(Strategic Quadrant Analysis)',
             fontsize=13, fontweight='bold')
ax.set_xlabel('Avg Customer Rating', fontsize=11)
ax.set_ylabel('Total Sales (INR)', fontsize=11)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))

plt.tight_layout()
plt.savefig('outputs/06_strategic_quadrant.png', dpi=150)
plt.close()
print("✅ Chart 6 — Strategic Quadrant saved")

# ════════════════════════════════════════════════════
# ANALYSIS 2 — Payment Method by Category (Stacked %)
# ════════════════════════════════════════════════════
pay_cat = df.groupby(['Category', 'Payment Method']).size().unstack(fill_value=0)
pay_cat_pct = pay_cat.div(pay_cat.sum(axis=1), axis=0) * 100

pay_cat_pct.plot(kind='bar', stacked=True, figsize=(11, 6),
                 colormap='Set2', edgecolor='white')
plt.title('Payment Method Mix by Category (%)', fontsize=13, fontweight='bold')
plt.ylabel('Share of Orders (%)')
plt.xlabel('Category')
plt.xticks(rotation=25, ha='right')
plt.legend(title='Payment Method', bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.savefig('outputs/07_payment_by_category.png', dpi=150)
plt.close()
print("✅ Chart 7 — Payment Mix saved")

# ════════════════════════════════════════════════════
# ANALYSIS 3 — Quarterly Sales Trend by Category
# ════════════════════════════════════════════════════
df['YearQuarter'] = df['Year'].astype(str) + '-Q' + df['Quarter'].astype(str)
quarterly = df.groupby(['YearQuarter', 'Category'])['Total Sales (INR)'].sum().unstack(fill_value=0)
quarterly = quarterly.sort_index()

fig, ax = plt.subplots(figsize=(12, 6))
for col in quarterly.columns:
    ax.plot(quarterly.index, quarterly[col], marker='o', label=col, linewidth=2)

ax.set_title('Quarterly Sales Trend by Category', fontsize=13, fontweight='bold')
ax.set_ylabel('Total Sales (INR)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
ax.legend(bbox_to_anchor=(1.05, 1))
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('outputs/08_quarterly_trend.png', dpi=150)
plt.close()
print("✅ Chart 8 — Quarterly Trend saved")

# ════════════════════════════════════════════════════
# ANALYSIS 4 — High Value vs Low Value Orders
# (Price Segmentation)
# ════════════════════════════════════════════════════
df['Price Segment'] = pd.qcut(df['Price (INR)'],
                               q=3,
                               labels=['Budget', 'Mid-Range', 'Premium'])

seg = df.groupby(['Category', 'Price Segment']).agg(
    Orders=('Order ID', 'count'),
    Avg_Rating=('Customer Rating', 'mean'),
    Total_Sales=('Total Sales (INR)', 'sum')
).reset_index()

fig, ax = plt.subplots(figsize=(11, 6))
width = 0.25
segments = ['Budget', 'Mid-Range', 'Premium']
categories = seg['Category'].unique()
x = range(len(categories))
colors_seg = ['#4CAF50', '#2196F3', '#FF5722']

for i, seg_label in enumerate(segments):
    subset = seg[seg['Price Segment'] == seg_label]
    subset = subset.set_index('Category').reindex(categories)
    ax.bar([xi + i * width for xi in x],
           subset['Total_Sales'].fillna(0),
           width=width, label=seg_label,
           color=colors_seg[i], edgecolor='white')

ax.set_title('Sales by Price Segment per Category', fontsize=13, fontweight='bold')
ax.set_ylabel('Total Sales (INR)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
ax.set_xticks([xi + width for xi in x])
ax.set_xticklabels(categories, rotation=20)
ax.legend(title='Price Segment')
plt.tight_layout()
plt.savefig('outputs/09_price_segmentation.png', dpi=150)
plt.close()
print("✅ Chart 9 — Price Segmentation saved")

# ════════════════════════════════════════════════════
# ANALYSIS 5 — Electronics Deep Dive
# (Highest revenue, lowest rating — the key problem)
# ════════════════════════════════════════════════════
elec = df[df['Category'] == 'Electronics'].copy()

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Rating distribution
axes[0].hist(elec['Customer Rating'], bins=10, color='coral',
             edgecolor='white', rwidth=0.85)
axes[0].set_title('Electronics — Rating Distribution', fontweight='bold')
axes[0].set_xlabel('Customer Rating')
axes[0].set_ylabel('Number of Orders')

# Monthly sales trend for electronics
elec['Month-Year'] = elec['Order Date'].dt.to_period('M').astype(str)
elec_monthly = elec.groupby('Month-Year')['Total Sales (INR)'].sum().sort_index()
axes[1].plot(elec_monthly.index, elec_monthly.values,
             marker='o', color='steelblue', linewidth=2)
axes[1].set_title('Electronics — Monthly Revenue Trend', fontweight='bold')
axes[1].set_ylabel('Sales (INR)')
axes[1].yaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: f'₹{x/1e5:.0f}L'))
axes[1].tick_params(axis='x', rotation=45)

plt.suptitle('Electronics Deep Dive (Highest Revenue, Lowest Satisfaction)',
             fontsize=13, fontweight='bold', y=1.01)
plt.tight_layout()
plt.savefig('outputs/10_electronics_deepdive.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 10 — Electronics Deep Dive saved")

print("\n✅ All analysis complete! Check your outputs/ folder.")