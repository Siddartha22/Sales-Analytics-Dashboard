import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/superstore.csv", encoding="latin1")

st.title("Sales Analytics Dashboard")

st.header("Business KPIs")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

st.metric("Total Sales", f"${total_sales:,.2f}")
st.metric("Total Profit", f"${total_profit:,.2f}")

category_sales = df.groupby("Category")["Sales"].sum()

fig, ax = plt.subplots()

category_sales.plot(kind="bar", ax=ax)

st.pyplot(fig)

region_profit = df.groupby(
    "Region"
)["Profit"].sum()

fig2, ax2 = plt.subplots()

region_profit.plot(
    kind="bar",
    ax=ax2
)

st.pyplot(fig2)

df["Order Date"] = pd.to_datetime(
    df["Order Date"]
)

monthly_sales = df.groupby(
    df["Order Date"].dt.month
)["Sales"].sum()

fig3, ax3 = plt.subplots()

monthly_sales.plot(
    ax=ax3
)

st.pyplot(fig3)

selected_region = st.selectbox(
    "Select Region",
    df["Region"].unique()
)

filtered_df = df[
    df["Region"] == selected_region
]

st.write(filtered_df.head())

st.subheader("Key Insights")

st.write(
    "Technology category contributes highest sales."
)

st.write(
    "West region generates maximum profit."
)