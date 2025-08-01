import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folder for plots
output_dir = "dashboard_plots"
os.makedirs(output_dir, exist_ok=True)

# Setup
sns.set(style="whitegrid")
np.random.seed(42)

# Dummy data generation
dates = pd.date_range(start="2024-01-01", periods=180, freq='D')
categories = ['Puzzles', 'Plush Toys', 'Educational Toys', 'Action Figures', 'Outdoor Toys']
regions = ['Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Multan']
genders = ['Male', 'Female']
age_groups = ['18-25', '26-35', '36-45', '46+']
campaigns = ['Winter Sale', 'New Year Blast', 'Eid Offer', 'Back to School']

sales_df = pd.DataFrame({
    'Date': np.random.choice(dates, 500),
    'Product': np.random.choice(categories, 500),
    'Units Sold': np.random.randint(1, 10, 500),
    'Price': np.random.randint(500, 3000, 500),
    'Region': np.random.choice(regions, 500),
    'Gender': np.random.choice(genders, 500),
    'Age Group': np.random.choice(age_groups, 500),
    'Campaign': np.random.choice(campaigns, 500),
    'Feedback Score': np.random.randint(1, 6, 500)
})
sales_df['Revenue'] = sales_df['Units Sold'] * sales_df['Price']

# Save plot function
def save_fig(fig, name):
    fig_path = os.path.join(output_dir, name)
    fig.savefig(fig_path)
    plt.close(fig)

# === 1. Sales Overview ===
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Sales Overview", fontsize=16)

monthly_sales = sales_df.groupby(sales_df['Date'].dt.to_period("M")).Revenue.sum()
monthly_sales.plot(ax=axes[0, 0], kind='line', marker='o', title='Monthly Revenue')

cat_sales = sales_df.groupby('Product').Revenue.sum()
cat_sales.plot(ax=axes[0, 1], kind='pie', autopct='%1.1f%%', title='Sales by Product Category')

top_products = cat_sales.sort_values(ascending=False).head(5)
top_products.plot(ax=axes[1, 0], kind='barh', title='Top 5 Product Categories')

daily_sales = sales_df.groupby('Date').Revenue.sum()
daily_sales.plot(ax=axes[1, 1], kind='line', color='orange', title='Daily Sales Trend')

plt.tight_layout(rect=[0, 0, 1, 0.96])
save_fig(fig, "1_sales_overview.png")

# === 2. Customer Insights ===
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Customer Insights", fontsize=16)

sales_df['Gender'].value_counts().plot(ax=axes[0, 0], kind='pie', autopct='%1.1f%%', title='Gender Distribution')

sales_df['Age Group'].value_counts().sort_index().plot(ax=axes[0, 1], kind='bar', title='Age Group Distribution')

region_sales = sales_df.groupby('Region').Revenue.sum()
region_sales.plot(ax=axes[1, 0], kind='bar', title='Region-wise Sales')

sns.boxplot(x='Feedback Score', data=sales_df, ax=axes[1, 1])
axes[1, 1].set_title('Customer Feedback Score')

plt.tight_layout(rect=[0, 0, 1, 0.96])
save_fig(fig, "2_customer_insights.png")

# === 3. Marketing Performance ===
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Marketing Performance", fontsize=16)

campaign_rev = sales_df.groupby('Campaign').Revenue.sum()
campaign_rev.plot(ax=axes[0, 0], kind='bar', title='Revenue by Campaign')

# Simulate campaign costs
campaign_cost = {'Winter Sale': 100000, 'New Year Blast': 80000, 'Eid Offer': 90000, 'Back to School': 60000}
roas_df = pd.DataFrame({
    'Campaign': list(campaign_cost.keys()),
    'Revenue': [campaign_rev[c] for c in campaign_cost],
    'Cost': [campaign_cost[c] for c in campaign_cost]
})
roas_df['ROAS'] = roas_df['Revenue'] / roas_df['Cost']
sns.barplot(data=roas_df, x='Campaign', y='ROAS', ax=axes[0, 1])
axes[0, 1].set_title('Return on Ad Spend (ROAS)')

# Simulate traffic sources
sources = ['Social Media', 'Search Engine', 'Email', 'Direct']
source_counts = [120, 150, 90, 140]
pd.Series(source_counts, index=sources).plot(ax=axes[1, 0], kind='pie', autopct='%1.1f%%', title='Traffic Sources')

# Funnel
funnel = pd.Series([5000, 2000, 800], index=['Website Visits', 'Add to Cart', 'Purchases'])
funnel.plot(ax=axes[1, 1], kind='bar', color='green', title='Conversion Funnel')

plt.tight_layout(rect=[0, 0, 1, 0.96])
save_fig(fig, "3_marketing_performance.png")

# === 4. Inventory & Fulfillment ===
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Inventory & Fulfillment", fontsize=16)

stock_df = sales_df.groupby('Product').agg({'Units Sold': 'sum'}).rename(columns={'Units Sold': 'Stock'})
stock_df.plot(ax=axes[0, 0], kind='bar', legend=False, title='Stock by Product Category')

stock_df['Stock Level'] = np.random.randint(0, 20, len(stock_df))
out_of_stock = stock_df[stock_df['Stock Level'] < 5]
out_of_stock['Stock Level'].plot(kind='bar', ax=axes[0, 1], title='Out-of-Stock Items', color='red')

# Fulfillment time simulation
fulfillment_time = np.random.normal(loc=2, scale=0.5, size=500)
sns.histplot(fulfillment_time, bins=20, kde=True, ax=axes[1, 0])
axes[1, 0].set_title('Order Fulfillment Time (Days)')

# Inventory turnover
inventory_turnover = stock_df['Stock'] / np.random.randint(5, 20, len(stock_df))
inventory_turnover.plot(kind='bar', ax=axes[1, 1], title='Inventory Turnover Rate')

plt.tight_layout(rect=[0, 0, 1, 0.96])
save_fig(fig, "4_inventory_fulfillment.png")

print(f"✅ All dashboard images saved in: {output_dir}")
