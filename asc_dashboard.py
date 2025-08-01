import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# === Page Config ===
st.set_page_config(page_title="ASC Toys BI Dashboard", layout="wide")

# === Color Palettes ===
COLOR_DISCRETE = px.colors.qualitative.Pastel
COLOR_SEQUENTIAL = px.colors.sequential.Plasma_r
COLOR_DIVERGING = px.colors.diverging.Tealrose

# === Main Streamlit App ===
st.title("🧸 ASC Toys Advanced BI Dashboard")

# --- File Upload & Data Loading ---
uploaded_files = st.file_uploader("📂 Upload One or More Sales Files (CSV/Excel)", type=['csv', 'xlsx'],
                                  accept_multiple_files=True)

if not uploaded_files:
    st.warning("⚠️ Please upload a file to begin analysis.")
    st.stop()

try:
    combined_df = pd.concat(
        [pd.read_csv(file) if file.name.endswith('.csv') else pd.read_excel(file) for file in uploaded_files],
        ignore_index=True
    )
    required_columns = {'Date', 'Product', 'Units Sold', 'Price', 'Region', 'Gender', 'Age Group', 'Campaign',
                        'Feedback Score'}
    if not required_columns.issubset(combined_df.columns):
        st.error(f"❌ File is missing required columns. Must contain: {required_columns}")
        st.stop()

    combined_df['Date'] = pd.to_datetime(combined_df['Date'], errors='coerce')
    combined_df.dropna(subset=['Date'], inplace=True)
    combined_df['Revenue'] = combined_df['Units Sold'] * combined_df['Price']
    combined_df['Day of Week'] = combined_df['Date'].dt.day_name()

    products = combined_df['Product'].unique()
    stock_data = {p: {'stock_on_hand': np.random.randint(50, 300), 'restock_threshold': np.random.randint(25, 50)} for p
                  in products}
    combined_df['Stock on Hand'] = combined_df['Product'].map(lambda p: stock_data[p]['stock_on_hand'])
    combined_df['Restock Threshold'] = combined_df['Product'].map(lambda p: stock_data[p]['restock_threshold'])
    combined_df['Days to Fulfill'] = np.random.randint(1, 5, size=len(combined_df))

except Exception as e:
    st.error(f"❌ Error processing file: {e}")
    st.stop()

st.success(f"✅ Successfully loaded and processed {len(combined_df):,} rows from {len(uploaded_files)} file(s).")

st.sidebar.title("🧭 Dashboard Sections")
show_sales = st.sidebar.checkbox("📈 Sales Overview", value=True)
show_customer = st.sidebar.checkbox("🧑‍🤝‍🧑 Customer Insights", value=True)
show_inventory = st.sidebar.checkbox("📦 Inventory Management", value=True)
show_marketing = st.sidebar.checkbox("📣 Marketing Performance", value=True)

kpis = {
    'total_revenue': combined_df['Revenue'].sum(),
    'total_units': combined_df['Units Sold'].sum(),
    'avg_feedback': combined_df['Feedback Score'].mean(),
    'unique_customers': combined_df[['Region', 'Gender', 'Age Group']].drop_duplicates().shape[0]
}
st.subheader("📊 High-Level KPIs")
c1, c2, c3, c4 = st.columns(4)
c1.metric("💰 Total Revenue", f"${kpis['total_revenue']:,.0f}")
c2.metric("📦 Total Units Sold", f"{kpis['total_units']:,}")
c3.metric("⭐ Avg. Feedback", f"{kpis['avg_feedback']:.2f}")
c4.metric("👥 Customer Segments", f"{kpis['unique_customers']:,}")


if show_sales:
    st.markdown("---");
    st.header("📈 Sales Overview")
    c1, c2 = st.columns(2)
    with c1:
        monthly_sales = combined_df.set_index('Date').resample('ME').agg(
            {'Revenue': 'sum', 'Units Sold': 'sum'}).reset_index()
        monthly_sales['DateStr'] = monthly_sales['Date'].dt.strftime('%Y-%m')
        fig_monthly_revenue = px.line(monthly_sales, x='DateStr', y='Revenue', title='Monthly Revenue',
                                             markers=True, color_discrete_sequence=[COLOR_DISCRETE[0]])
        st.plotly_chart(fig_monthly_revenue, use_container_width=True)
        top5_rev = combined_df.groupby('Product')['Revenue'].sum().nlargest(5).reset_index()
        fig_top_products_revenue = px.bar(top5_rev, y='Product', x='Revenue', title='Top 5 Products by Revenue',
                                                 orientation='h',
                                                 color_discrete_sequence=[COLOR_DISCRETE[1]]).update_layout(
            yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig_top_products_revenue, use_container_width=True)
    with c2:
        fig_monthly_units = px.line(monthly_sales, x='DateStr', y='Units Sold', title='Monthly Units Sold',
                                           markers=True, color_discrete_sequence=[COLOR_DISCRETE[2]])
        st.plotly_chart(fig_monthly_units, use_container_width=True)
        top5_units = combined_df.groupby('Product')['Units Sold'].sum().nlargest(5).reset_index()
        fig_top_products_units = px.bar(top5_units, y='Product', x='Units Sold',
                                               title='Top 5 Products by Units Sold', orientation='h',
                                               color_discrete_sequence=[COLOR_DISCRETE[3]]).update_layout(
            yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig_top_products_units, use_container_width=True)
    dow_revenue = combined_df.groupby('Day of Week')['Revenue'].sum().reindex(
        ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']).reset_index()
    fig_sales_day_of_week = px.bar(dow_revenue, x='Day of Week', y='Revenue', title='Revenue by Day of the Week',
                                          color_discrete_sequence=COLOR_DISCRETE)
    st.plotly_chart(fig_sales_day_of_week, use_container_width=True)

if show_customer:
    st.markdown("---");
    st.header("🧑‍🤝‍🧑 Customer Insights")
    c1, c2 = st.columns(2)
    with c1:
        region_sales = combined_df.groupby('Region')['Revenue'].sum().nlargest(10).reset_index()
        fig_regional_revenue = px.bar(region_sales, x='Revenue', y='Region', orientation='h',
                                             title='Top 10 Regions by Revenue',
                                             color_discrete_sequence=[COLOR_DIVERGING[0]]).update_layout(
            yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig_regional_revenue, use_container_width=True)
        fig_gender_distribution = px.pie(combined_df, names='Gender', values='Revenue',
                                                title='Revenue Contribution by Gender',
                                                color_discrete_sequence=COLOR_DISCRETE)
        st.plotly_chart(fig_gender_distribution, use_container_width=True)
    with c2:
        age_group_df = combined_df.groupby('Age Group')['Revenue'].sum().reset_index()
        fig_age_demographics = px.bar(age_group_df, x='Age Group', y='Revenue',
                                             title='Revenue by Age Demographics',
                                             color_discrete_sequence=[COLOR_DIVERGING[1]])
        st.plotly_chart(fig_age_demographics, use_container_width=True)
        fig_feedback_by_product = px.box(combined_df, x='Product', y='Feedback Score',
                                                title='Feedback Score Distribution by Product', color='Product',
                                                color_discrete_sequence=COLOR_DISCRETE)
        st.plotly_chart(fig_feedback_by_product, use_container_width=True)
    city_state_map = {'New York': 'NY', 'Los Angeles': 'CA', 'Chicago': 'IL', 'Houston': 'TX', 'Phoenix': 'AZ',
                      'Philadelphia': 'PA', 'San Antonio': 'TX', 'San Diego': 'CA', 'Dallas': 'TX', 'San Jose': 'CA',
                      'Austin': 'TX', 'Miami': 'FL'}
    combined_df['State'] = combined_df['Region'].map(city_state_map)
    state_revenue = combined_df.groupby('State')['Revenue'].sum().reset_index()
    if not state_revenue.empty:
        fig_choropleth_map = go.Figure(
            data=go.Choropleth(locations=state_revenue['State'], z=state_revenue['Revenue'], locationmode='USA-states',
                               colorscale='Viridis', colorbar_title="Revenue ($)"))
        fig_choropleth_map.update_layout(title_text='Geographical Revenue Distribution (USA)', geo_scope='usa')
        st.plotly_chart(fig_choropleth_map, use_container_width=True)

if show_inventory:
    st.markdown("---");
    st.header("📦 Inventory Management")
    inv_df = (
        combined_df.groupby('Product').agg(
        {'Units Sold': 'sum', 'Stock on Hand': 'first', 'Restock Threshold': 'first'}).reset_index())
    c1, c2 = st.columns(2)
    with c1:
        fig_stock_vs_sold = px.bar(inv_df, x='Product', y=['Units Sold', 'Stock on Hand'], barmode='group',
                                          title='Stock on Hand vs. Units Sold', color_discrete_sequence=COLOR_DISCRETE)
        st.plotly_chart(fig_stock_vs_sold, use_container_width=True)
        inv_df['Sell-Through Rate'] = (
                    inv_df['Units Sold'] / (inv_df['Units Sold'] + inv_df['Stock on Hand']) * 100).round(2)
        fig_sell_through_rate = px.bar(inv_df.sort_values('Sell-Through Rate', ascending=False), x='Product',
                                              y='Sell-Through Rate', title='Product Sell-Through Rate (%)',
                                              color='Sell-Through Rate', color_continuous_scale=COLOR_SEQUENTIAL)
        st.plotly_chart(fig_sell_through_rate, use_container_width=True)
    with c2:
        low_stock_df = inv_df[inv_df['Stock on Hand'] < inv_df['Restock Threshold']]
        fig_low_stock_alert = px.bar(low_stock_df, x='Product', y='Stock on Hand',
                                            title='🚨 Low Stock Items (Below Threshold)', color='Product',
                                            color_discrete_sequence=px.colors.qualitative.Set1)
        st.plotly_chart(fig_low_stock_alert, use_container_width=True)
        inv_df['Turnover'] = (inv_df['Units Sold'] / inv_df['Stock on Hand']).round(2)
        fig_inventory_turnover = px.bar(inv_df.sort_values('Turnover', ascending=False), x='Product',
                                               y='Turnover', title='Inventory Turnover Rate', color='Turnover',
                                               color_continuous_scale=COLOR_SEQUENTIAL)
        st.plotly_chart(fig_inventory_turnover, use_container_width=True)
    fulfillment_df = combined_df.groupby('Product')['Days to Fulfill'].mean().reset_index()
    fig_fulfillment_time = px.bar(fulfillment_df.sort_values('Days to Fulfill'), x='Product',
                                         y='Days to Fulfill', title='Average Fulfillment Time (Days)',
                                         color_discrete_sequence=[COLOR_DISCRETE[6]])
    st.plotly_chart(fig_fulfillment_time, use_container_width=True)

if show_marketing:
    st.markdown("---");
    st.header("📣 Marketing Performance")
    campaign_df = combined_df[combined_df['Campaign'] != 'No Campaign']
    if not campaign_df.empty:
        c1, c2 = st.columns(2)
        with c1:
            campaign_rev = campaign_df.groupby('Campaign')['Revenue'].sum().reset_index()
            fig_campaign_revenue = px.bar(campaign_rev, x='Revenue', y='Campaign', orientation='h',
                                                 title='Revenue by Campaign',
                                                 color_discrete_sequence=[COLOR_DISCRETE[7]]).update_layout(
                yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig_campaign_revenue, use_container_width=True)
            campaign_gender = campaign_df.groupby(['Campaign', 'Gender'])['Revenue'].sum().reset_index()
            fig_campaign_by_gender = px.bar(campaign_gender, x='Campaign', y='Revenue', color='Gender',
                                                   barmode='group', title='Campaign Performance by Gender',
                                                   color_discrete_sequence=COLOR_DISCRETE)
            st.plotly_chart(fig_campaign_by_gender, use_container_width=True)
        with c2:
            campaign_cost = {c: np.random.randint(50000, 150000) for c in campaign_df['Campaign'].unique()}
            campaign_rev['Cost'] = campaign_rev['Campaign'].map(campaign_cost)
            campaign_rev['ROAS'] = (campaign_rev['Revenue'] / campaign_rev['Cost']).round(2)
            fig_campaign_roas = px.bar(campaign_rev, x='ROAS', y='Campaign', orientation='h',
                                              title='Return on Ad Spend (ROAS)',
                                              color_discrete_sequence=[COLOR_DIVERGING[3]]).update_layout(
                yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig_campaign_roas, use_container_width=True)
            campaign_age = campaign_df.groupby(['Campaign', 'Age Group'])['Revenue'].sum().reset_index()
            fig_campaign_by_age = px.bar(campaign_age, x='Campaign', y='Revenue', color='Age Group',
                                                title='Campaign Performance by Age Group',
                                                color_discrete_sequence=px.colors.qualitative.Vivid)
            st.plotly_chart(fig_campaign_by_age, use_container_width=True)

        total_sales_value = combined_df['Revenue'].sum()
        campaign_sales_value = campaign_df['Revenue'].sum()
        most_effective_campaign = campaign_rev.loc[campaign_rev['Revenue'].idxmax()]
        fig_sales_funnel = go.Figure(go.Funnel(
            y=["Total Sales", "All Campaign Sales", f"Top Campaign: {most_effective_campaign['Campaign']}"],
            x=[total_sales_value, campaign_sales_value, most_effective_campaign['Revenue']],
            textposition="inside", textinfo="value+percent initial",
            marker={"color": [COLOR_DISCRETE[0], COLOR_DISCRETE[1], COLOR_DISCRETE[2]]}
        ))
        fig_sales_funnel.update_layout(title="Example Sales Conversion Funnel")
        st.plotly_chart(fig_sales_funnel, use_container_width=True)
    else:
        st.warning("No campaign data found to generate marketing dashboard.")