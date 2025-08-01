import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

# Create output directory
output_dir = "interactive_dashboard_html"
os.makedirs(output_dir, exist_ok=True)

# Dummy Data
np.random.seed(42)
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

# === Sales Overview ===
monthly = sales_df.groupby(sales_df['Date'].dt.to_period("M")).Revenue.sum().reset_index()
monthly['Date'] = monthly['Date'].astype(str)
px.line(monthly, x='Date', y='Revenue', title='📈 Monthly Revenue').write_html(f"{output_dir}/1_monthly_revenue.html")

px.pie(sales_df, names='Product', values='Revenue', title='🧸 Sales by Product Category').write_html(f"{output_dir}/2_category_sales.html")

top5 = sales_df.groupby('Product').Revenue.sum().nlargest(5).reset_index()
px.bar(top5, x='Revenue', y='Product', orientation='h', title='🏆 Top 5 Product Categories').write_html(f"{output_dir}/3_top_products.html")

daily = sales_df.groupby('Date').Revenue.sum().reset_index()
px.line(daily, x='Date', y='Revenue', title='📅 Daily Sales Trend').write_html(f"{output_dir}/4_daily_sales.html")

# === Customer Insights ===
px.pie(sales_df, names='Gender', title='👫 Gender Distribution').write_html(f"{output_dir}/5_gender_dist.html")

px.bar(sales_df['Age Group'].value_counts().reset_index(),
       x='index', y='Age Group', title='📊 Age Group Distribution',
       labels={'index': 'Age Group', 'Age Group': 'Count'}).write_html(f"{output_dir}/6_age_group_dist.html")

region_sales = sales_df.groupby('Region').Revenue.sum().reset_index()
px.bar(region_sales, x='Region', y='Revenue', title='🌍 Region-wise Sales').write_html(f"{output_dir}/7_region_sales.html")

px.box(sales_df, x='Feedback Score', title='⭐ Customer Feedback Score').write_html(f"{output_dir}/8_feedback_box.html")

# === Marketing Performance ===
campaign_rev = sales_df.groupby('Campaign').Revenue.sum().reset_index()
px.bar(campaign_rev, x='Campaign', y='Revenue', title='📢 Revenue by Campaign').write_html(f"{output_dir}/9_campaign_revenue.html")

campaign_cost = {'Winter Sale': 100000, 'New Year Blast': 80000, 'Eid Offer': 90000, 'Back to School': 60000}
roas_df = pd.DataFrame({
    'Campaign': list(campaign_cost.keys()),
    'Revenue': [campaign_rev.set_index('Campaign').loc[c, 'Revenue'] for c in campaign_cost],
    'Cost': [campaign_cost[c] for c in campaign_cost]
})
roas_df['ROAS'] = roas_df['Revenue'] / roas_df['Cost']
px.bar(roas_df, x='Campaign', y='ROAS', title='📈 Return on Ad Spend (ROAS)').write_html(f"{output_dir}/10_roas.html")

traffic_df = pd.DataFrame({
    'Source': ['Social Media', 'Search Engine', 'Email', 'Direct'],
    'Visitors': [120, 150, 90, 140]
})
px.pie(traffic_df, names='Source', values='Visitors', title='🌐 Traffic Sources').write_html(f"{output_dir}/11_traffic_sources.html")

funnel = go.Figure(go.Funnel(
    y=["Website Visits", "Add to Cart", "Purchases"],
    x=[5000, 2000, 800]
))
funnel.update_layout(title='🔄 Conversion Funnel')
funnel.write_html(f"{output_dir}/12_funnel.html")

# === Inventory & Fulfillment ===
stock_df = sales_df.groupby('Product').agg({'Units Sold': 'sum'}).reset_index()
px.bar(stock_df, x='Product', y='Units Sold', title='🏷️ Stock by Product Category').write_html(f"{output_dir}/13_stock_by_product.html")

stock_df['Stock Level'] = np.random.randint(0, 20, len(stock_df))
low_stock = stock_df[stock_df['Stock Level'] < 5]
px.bar(low_stock, x='Product', y='Stock Level', title='❗ Out-of-Stock Items', color='Stock Level').write_html(f"{output_dir}/14_out_of_stock.html")

fulfillment_time = np.random.normal(loc=2, scale=0.5, size=500)
px.histogram(fulfillment_time, nbins=20, title='⏱️ Fulfillment Time (Days)').write_html(f"{output_dir}/15_fulfillment_time.html")

turnover = stock_df['Units Sold'] / np.random.randint(5, 20, len(stock_df))
px.bar(x=stock_df['Product'], y=turnover, title='📦 Inventory Turnover Rate',
       labels={'x': 'Product', 'y': 'Turnover'}).write_html(f"{output_dir}/16_turnover_rate.html")

print(f"✅ All interactive HTML dashboards saved in: {output_dir}")
