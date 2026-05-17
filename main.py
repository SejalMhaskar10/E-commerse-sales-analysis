"""
E-commerce Sales Analysis Project
Run this file to see the analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os
import warnings
warnings.filterwarnings('ignore')

print("="*60)
print("E-COMMERCE SALES ANALYSIS SYSTEM")
print("="*60)

# Create folders
os.makedirs('visualizations', exist_ok=True)
os.makedirs('report', exist_ok=True)
print("✓ Folders created")

# Load the data
print("\n📂 Loading data...")
df = pd.read_csv('data/sales_data (1).csv')
print(f"✓ Loaded {len(df)} transactions")

# Clean the data
print("\n🧹 Cleaning data...")
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
df['Day_Name'] = df['Date'].dt.day_name()
print("✓ Data cleaned")

# Calculate metrics
print("\n📊 Calculating metrics...")
total_revenue = df['Total_Sales'].sum()
avg_sale = df['Total_Sales'].mean()
total_transactions = len(df)

print(f"\n💰 TOTAL REVENUE: ${total_revenue:,.2f}")
print(f"💳 AVERAGE SALE: ${avg_sale:,.2f}")
print(f"📦 TOTAL TRANSACTIONS: {total_transactions}")

# Product analysis
print("\n📦 PRODUCT ANALYSIS:")
product_sales = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
for product, sales in product_sales.items():
    print(f"   {product}: ${sales:,.2f}")

# Region analysis
print("\n🌍 REGION ANALYSIS:")
region_sales = df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)
for region, sales in region_sales.items():
    percentage = (sales / total_revenue) * 100
    print(f"   {region}: ${sales:,.2f} ({percentage:.1f}%)")

# CHART 1: Bar Chart - Sales by Product
print("\n📊 Creating Chart 1: Sales by Product...")
fig, ax = plt.subplots(figsize=(10, 6))
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
bars = ax.barh(product_sales.index, product_sales.values, color=colors)
ax.set_xlabel('Total Sales ($)', fontsize=12, fontweight='bold')
ax.set_title('Total Sales by Product Category', fontsize=14, fontweight='bold')
for i, (bar, value) in enumerate(zip(bars, product_sales.values)):
    ax.text(value, bar.get_y() + bar.get_height()/2, f'${value:,.0f}', 
            ha='left', va='center', fontweight='bold', fontsize=10)
plt.tight_layout()
plt.savefig('visualizations/bar_chart.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/bar_chart.png")

# CHART 2: Pie Chart - Sales by Region
print("📊 Creating Chart 2: Sales by Region...")
fig, ax = plt.subplots(figsize=(8, 8))
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
wedges, texts, autotexts = ax.pie(region_sales.values, labels=region_sales.index, 
                                    autopct='%1.1f%%', colors=colors, startangle=90)
ax.set_title('Sales Distribution by Region', fontsize=14, fontweight='bold')
plt.setp(autotexts, size=10, weight="bold")
plt.tight_layout()
plt.savefig('visualizations/pie_chart.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/pie_chart.png")

# CHART 3: Line Chart - Daily Sales Trend
print("📊 Creating Chart 3: Daily Sales Trend...")
daily_sales = df.groupby('Date')['Total_Sales'].sum()
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(daily_sales.index, daily_sales.values, marker='o', linewidth=2, markersize=4, color='#FF6B6B')
ax.set_xlabel('Date', fontsize=12)
ax.set_ylabel('Total Sales ($)', fontsize=12)
ax.set_title('Daily Sales Trend', fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('visualizations/line_chart.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: visualizations/line_chart.png")

# Generate Report
print("\n📝 Generating Report...")
report_content = f"""# E-commerce Sales Analysis Report

## Executive Summary
- **Total Revenue:** ${total_revenue:,.2f}
- **Average Transaction:** ${avg_sale:,.2f}
- **Total Transactions:** {total_transactions}
- **Date Range:** {df['Date'].min().date()} to {df['Date'].max().date()}

## Key Findings

### Top Products
1. **{product_sales.index[0]}** - ${product_sales.iloc[0]:,.2f}
2. **{product_sales.index[1]}** - ${product_sales.iloc[1]:,.2f}
3. **{product_sales.index[2]}** - ${product_sales.iloc[2]:,.2f}

### Regional Performance
1. **{region_sales.index[0]}** - ${region_sales.iloc[0]:,.2f} ({(region_sales.iloc[0]/total_revenue)*100:.1f}%)
2. **{region_sales.index[1]}** - ${region_sales.iloc[1]:,.2f} ({(region_sales.iloc[1]/total_revenue)*100:.1f}%)
3. **{region_sales.index[2]}** - ${region_sales.iloc[2]:,.2f} ({(region_sales.iloc[2]/total_revenue)*100:.1f}%)

## Visualizations Generated
1. Bar Chart - Product Sales Comparison
2. Pie Chart - Regional Distribution
3. Line Chart - Daily Sales Trends

## Business Recommendations
1. Focus marketing on {product_sales.index[0]} in {region_sales.index[0]} region
2. Run promotions for {product_sales.index[-1]} to increase sales
3. Expand successful strategies from {region_sales.index[0]} to other regions

## Technical Details
- Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- Total Records Analyzed: {len(df)}
- Chart Resolution: 300 DPI
- Python Libraries: Pandas, Matplotlib, Seaborn
"""

with open('report/analysis_report.md', 'w') as f:
    f.write(report_content)
print("✓ Saved: report/analysis_report.md")

print("\n" + "="*60)
print("✅ ANALYSIS COMPLETE!")
print("="*60)
print("\n📁 OUTPUTS CREATED:")
print("   📊 visualizations/bar_chart.png")
print("   📊 visualizations/pie_chart.png")
print("   📊 visualizations/line_chart.png")
print("   📄 report/analysis_report.md")
print("\n🎉 Open these files to see your results!")