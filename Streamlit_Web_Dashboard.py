import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# === Page Config ===
st.set_page_config(page_title="ASC Kids Toys Dashboard", layout="wide")

# === Dummy Data Generation ===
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

# === Sidebar Navigation ===
section = st.sidebar.radio("📊 Select Dashboard Section", ["Sales Overview", "Customer Insights", "Marketing", "Inventory"])

# === Sales Overview ===
if section == "Sales Overview":
    st.title("📈 Sales Overview")
    st.caption("Get a bird's-eye view of how ASC Kids Toys are performing over time")

    monthly = sales_df.groupby(sales_df['Date'].dt.to_period("M")).Revenue.sum().reset_index()
    monthly['Date'] = monthly['Date'].astype(str)
    fig = px.line(monthly, x='Date', y='Revenue', title='📊 Revenue Growth Over Months',
                  markers=True, color_discrete_sequence=['royalblue'])
    fig.update_layout(title_font=dict(size=20), xaxis_title="Month", yaxis_title="Total Revenue (PKR)")
    st.plotly_chart(fig, use_container_width=True)

    top5 = sales_df.groupby('Product').Revenue.sum().nlargest(5).reset_index()
    fig = px.bar(top5, x='Revenue', y='Product', orientation='h', title='🏆 Best-Selling Product Categories',
                 color='Revenue', color_continuous_scale='Viridis')
    fig.update_layout(yaxis_title="Product", xaxis_title="Total Revenue (PKR)")
    st.plotly_chart(fig, use_container_width=True)

    daily = sales_df.groupby('Date').Revenue.sum().reset_index()
    fig = px.line(daily, x='Date', y='Revenue', title='📅 Daily Revenue Trends',
                  color_discrete_sequence=['darkorange'])
    st.plotly_chart(fig, use_container_width=True)

    fig = px.pie(sales_df, names='Product', values='Revenue', title='🧩 Contribution by Product Category',
                 color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig, use_container_width=True)

# === Customer Insights ===
elif section == "Customer Insights":
    st.title("🧑‍🤝‍🧑 Customer Insights")
    st.caption("Understand who your customers are and how they interact with your products")

    fig = px.pie(sales_df, names='Gender', title='👥 Customer Gender Split',
                 color_discrete_sequence=['lightblue', 'lightpink'])
    fig.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig, use_container_width=True)

    age_group_df = sales_df['Age Group'].value_counts().reset_index()
    age_group_df.columns = ['Age Group', 'Count']
    fig = px.bar(age_group_df, x='Age Group', y='Count', title='📊 Age Group Demographics',
                 color='Count', color_continuous_scale='Cividis')
    st.plotly_chart(fig, use_container_width=True)

    region_sales = sales_df.groupby('Region').Revenue.sum().reset_index()
    fig = px.bar(region_sales, x='Region', y='Revenue', title='🌍 Sales Distribution by Region',
                 color='Revenue', color_continuous_scale='Blues')
    st.plotly_chart(fig, use_container_width=True)

    fig = px.box(sales_df, x='Feedback Score', title='📬 Customer Feedback Distribution',
                 color_discrete_sequence=['mediumseagreen'])
    fig.update_layout(xaxis_title="Feedback Score (1-5)")
    st.plotly_chart(fig, use_container_width=True)

# === Marketing ===
elif section == "Marketing":
    st.title("📣 Marketing Performance")
    st.caption("Track the success of campaigns and user engagement")

    campaign_rev = sales_df.groupby('Campaign').Revenue.sum().reset_index()
    fig = px.bar(campaign_rev, x='Campaign', y='Revenue', title='📈 Revenue by Campaign Strategy',
                 color='Revenue', color_continuous_scale='YlOrRd')
    st.plotly_chart(fig, use_container_width=True)

    campaign_cost = {'Winter Sale': 100000, 'New Year Blast': 80000, 'Eid Offer': 90000, 'Back to School': 60000}
    roas_df = pd.DataFrame({
        'Campaign': list(campaign_cost.keys()),
        'Revenue': [campaign_rev.set_index('Campaign').loc[c, 'Revenue'] for c in campaign_cost],
        'Cost': [campaign_cost[c] for c in campaign_cost]
    })
    roas_df['ROAS'] = roas_df['Revenue'] / roas_df['Cost']
    fig = px.bar(roas_df, x='Campaign', y='ROAS', title='💰 Return on Ad Spend (ROAS)',
                 color='ROAS', color_continuous_scale='Tealgrn')
    st.plotly_chart(fig, use_container_width=True)

    traffic_df = pd.DataFrame({
        'Source': ['Social Media', 'Search Engine', 'Email', 'Direct'],
        'Visitors': [120, 150, 90, 140]
    })
    fig = px.pie(traffic_df, names='Source', values='Visitors', title='🌐 Where Are Your Visitors Coming From?',
                 color_discrete_sequence=px.colors.sequential.Rainbow)
    st.plotly_chart(fig, use_container_width=True)

    funnel = go.Figure(go.Funnel(
        y=["Website Visits", "Add to Cart", "Purchases"],
        x=[5000, 2000, 800],
        marker={"color": "cornflowerblue"}
    ))
    funnel.update_layout(title='🛒 Customer Journey Conversion Funnel')
    st.plotly_chart(funnel, use_container_width=True)

# === Inventory ===
elif section == "Inventory":
    st.title("📦 Inventory & Fulfillment")
    st.caption("Track inventory health, fulfillment efficiency, and restock signals")

    stock_df = sales_df.groupby('Product').agg({'Units Sold': 'sum'}).reset_index()
    fig = px.bar(stock_df, x='Product', y='Units Sold', title='📦 Products Sold Overview',
                 color='Units Sold', color_continuous_scale='Purples')
    st.plotly_chart(fig, use_container_width=True)

    stock_df['Stock Level'] = np.random.randint(0, 20, len(stock_df))
    low_stock = stock_df[stock_df['Stock Level'] < 5]
    fig = px.bar(low_stock, x='Product', y='Stock Level', title='🚨 Low-Stock Products',
                 color='Stock Level', color_continuous_scale='Reds')
    st.plotly_chart(fig, use_container_width=True)

    fulfillment_time = np.random.normal(loc=2, scale=0.5, size=500)
    fig = px.histogram(fulfillment_time, nbins=20, title='⏱ Fulfillment Time Distribution (Days)',
                       color_discrete_sequence=['cadetblue'])
    st.plotly_chart(fig, use_container_width=True)

    turnover = stock_df['Units Sold'] / np.random.randint(5, 20, len(stock_df))
    fig = px.bar(x=stock_df['Product'], y=turnover, title='🔁 Inventory Turnover Rate',
                 labels={'x': 'Product', 'y': 'Turnover'}, color=turnover, color_continuous_scale='BuGn')
    st.plotly_chart(fig, use_container_width=True)
