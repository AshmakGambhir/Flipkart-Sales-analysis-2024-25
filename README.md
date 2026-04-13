# 📦 Flipkart Sales Analytics Project

An end-to-end data analytics project simulating a consulting-style business
analysis of Flipkart's sales data across categories, pricing, and customer satisfaction.

---

## 🎯 Business Objective
Identify revenue opportunities and risk areas across product categories to support
data-driven decisions in pricing, marketing, and customer experience strategy.

---

## 🔍 Key Findings
- **Electronics** generates the highest revenue (₹17.3M) but has the lowest
  customer satisfaction (2.99) — a major churn risk
- **Home & Kitchen** is an underleveraged category with the highest satisfaction
  (3.14) but lowest sales — a hidden growth opportunity
- **Beauty** shows a double red flag: lowest rating (2.87) and weak sales
- No category exceeds a 3.14 avg rating, indicating a platform-wide
  quality/expectation gap

---

## 🛠️ Tools Used
| Tool | Purpose |
|---|---|
| Python (pandas, seaborn, matplotlib) | Data cleaning, EDA, analysis |
| Power BI | Interactive executive dashboard |
| VS Code | Development environment |

---

## 📁 Project Structure
flipkart-analytics/
│
├── data/
│   ├── flipkart.csv              # Raw dataset
│   └── flipkart_clean.csv        # Cleaned dataset
│
├── src/
│   ├── 01_cleaning.py            # Data cleaning & feature engineering
│   ├── 02_eda.py                 # Exploratory data analysis
│   └── 03_analysis.py            # Business analysis & strategic charts
│
├── outputs/
│   └── (10 charts + summary CSV)
│
└── README.md

---

## 📊 Dashboard Preview
[Add your Power BI screenshot here]

---

## 💡 Strategic Recommendations
1. **Electronics** — Audit low-rated SKUs, introduce quality thresholds before listing
2. **Home & Kitchen** — Increase ad spend, high satisfaction = easy upsell opportunity
3. **Beauty** — Seller quality audit + customer review incentive program
4. **Platform-wide** — Improve delivery SLAs and product expectation-setting

---

## 📌 Dataset
Flipkart Sales Data — sourced from Kaggle (1,000 orders, 9 variables, 2024–2025)