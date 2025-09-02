import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import streamlit as st

data = {
    'OrderId': range(1,21),
    'Customer': ['Client ' + str(i) for i in range(1, 21)],
    'Product': np.random.choice(['Product A', 'Product B', 'Product C'], 20),
    'Segment': np.random.choice(['Retail', 'Corporate', 'Home Office'], 20),
    'Country': np.random.choice(['Argentina', 'Chile', 'Brasil'], 20),
    'Date': pd.date_range(start='2025-01-01', periods=20, freq='D'),
    'Sales': np.random.randint(100, 1000, 20),
    'Cost': np.random.randint(50, 800, 20)
}

df = pd.DataFrame(data)
df['Profit'] = df['Sales'] - df['Cost']


# ---------- SHOW THE DATASET ---------- #

# print(df.head())
# print(df.describe())

# ---------- Title ---------- #

st.title("Sales Dashboard")

# ---------- CALCULATE THE KPIs & CHARTS ---------- #

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_sales_per_customer = df.groupby('Customer')['Sales'].mean().mean()

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Average Sales", f"${avg_sales_per_customer:,.0f}")


# --- Top Products --- #
st.subheader("Top Sales Products")
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
st.bar_chart(top_products)

# --- Margin Per Product --- #
st.subheader("Average Margin per Product")
margin_per_product = df.groupby('Product')['Profit'].mean()
st.bar_chart(margin_per_product)

# --- Sales by Country --- #
st.subheader("Sales by Country")
sales_by_country = df.groupby('Country')['Sales'].sum()
st.bar_chart(top_products)

# --- Sales Over Time --- #
st.subheader("Sales Over Time")
sales_over_time = df.groupby('Date')['Sales'].sum()
st.bar_chart(sales_over_time)

# ---------- SHOW THE KPIs ---------- #

# print(f"Total Sales: {total_sales}")
# print(f"Total Profit: {total_profit}")
# print(f"\nAverage Sales per Customer:\n {avg_sales_per_customer}")
# print(f"\nTop Products:\n {top_products}")
# print(f"\nAverage Margin per Product:\n {margin_per_product}")

# - Top Products - #
# top_products.plot(kind='bar', title='Top Products')
# plt.ylabel('Sales')
# plt.show()

# - Average Margin per Product - #
# margin_per_product.plot(kind='bar', title='Average Margin per Product', color='orange')
# plt.ylabel('Margin')
# plt.show()


