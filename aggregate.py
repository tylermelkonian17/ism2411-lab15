# Reflection:

# 1: All four charts are easy to understand and provide clear visual representations of the data. The bar charts for revenue by region and product category allow for quick comparisons, while the line chart for monthly revenue trend effectively shows changes over time. The histogram for order size distribution provides insight into the frequency of different order sizes.
# 2: The highest-revenue month is December, which is likely due to holiday shopping and increased consumer spending during that time of year.
# 3: The mean order size is higher than the median order size, indicating that there are some large orders that are skewing the average upward. This suggests that while most orders are relatively small, there are a few high-value orders that significantly impact the overall revenue.

# Exercise 1: 

import pandas as pd
import matplotlib.pyplot as plt
import os
import seaborn as sns

# ==================================================
# Q1: REVENUE BY REGION
# Business Question: Which region generates the most
# total revenue for the business?
# ==================================================
# Load data
df = pd.read_csv("clean_sales.csv")

# Calculate revenue by region
revenue_by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Create bar chart
plt.figure(figsize=(10, 6))
plt.bar(
    revenue_by_region["region"],
    revenue_by_region["revenue"],
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Exercise 2:
# ==================================================
# Q2: MONTHLY REVENUE TREND
# Business Question: How does total revenue change
# from month to month?
# ==================================================
# Convert order_date to datetime
df['order_date'] = pd.to_datetime(df['order_date'])

# Extract month
df['month'] = df['order_date'].dt.month

# Group revenue by month
monthly_revenue = (
    df.groupby('month')['revenue']
    .sum()
    .reset_index()
)

# Create line chart
plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue['month'],
    monthly_revenue['revenue'],
    marker='o',
    color='green',
    linewidth=2
)

plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue ($)')
plt.xticks(range(1, 13))
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()

# Save chart
os.makedirs('charts', exist_ok=True)
plt.savefig('charts/q2_monthly_trend.png', dpi=150)
plt.close()

# Exercise 3:
# ==================================================
# Q3: ORDER SIZE DISTRIBUTION
# Business Question: What is the distribution of
# individual order sizes?
# ==================================================
# Calculate median and mean order size
median_order = df['revenue'].median()
mean_order = df['revenue'].mean()

print("Q3: Order Size Distribution")
print("Median order size:", round(median_order, 2))
print("Mean order size:", round(mean_order, 2))

# Create histogram
plt.figure(figsize=(10, 6))

plt.hist(
    df['revenue'],
    bins=20,
    color='steelblue',
    edgecolor='black'
)

plt.title('Order Size Distribution')
plt.xlabel('Revenue ($)')
plt.ylabel('Frequency')

plt.tight_layout()

# Save chart
os.makedirs('charts', exist_ok=True)
plt.savefig('charts/q3_order_distribution.png', dpi=150)
plt.close()

# Exercise 4:
# ==================================================
# Q4: REVENUE BY PRODUCT CATEGORY
# Business Question: Which product categories
# generate the most revenue?
# ==================================================
# Business question: Which product categories generate the most revenue?
# A bar chart is appropriate because it makes comparing revenue across
# multiple product categories easy.

category_revenue = (
    df.groupby('product_category')['revenue']
      .sum()
      .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
plt.bar(
    category_revenue.index,
    category_revenue.values,
    color='steelblue',
    edgecolor='black'
)

plt.title('Total Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

os.makedirs('charts', exist_ok=True)
plt.savefig('charts/q4_custom.png', dpi=150)
plt.close()

print("Q4: Revenue by Product Category")
print(category_revenue.round(2))

# Exercise 5:

plt.figure(figsize=(10, 6))

sns.barplot(
    data=revenue_by_region,
    x='region',
    y='revenue',
    hue='region',
    palette='viridis',
    legend=False
)

plt.title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

os.makedirs('charts', exist_ok=True)
plt.savefig('charts/q1_revenue_by_region.png', dpi=150)
plt.close()

# Difference observed: Seaborn provides an attractive color palette
# and cleaner styling with less manual formatting than Matplotlib.

# Exercise 6:

region_summary = (
    df.groupby('region')
      .agg(
          total_revenue=('revenue', 'sum'),
          order_count=('revenue', 'count')
      )
      .reset_index()
)

# Calculate average order value for each region
region_summary['average_order_value'] = (
    region_summary['total_revenue'] / region_summary['order_count']
)

print("\nQ6: Revenue and Order Count by Region")
print(region_summary.round(2).to_string(index=False))

# The region with the most orders has the highest order_count.
# The region with the highest average order value has the highest
# average_order_value.
