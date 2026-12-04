
import streamlit as st

# Dashboard title
st.title("Simple Sales Dashboard")

# Description
st.write("Monthly Sales Overview")

# Month selection
months = ["January", "February", "March", "April"]

selected_month = st.selectbox(
    "Select Month",
    months
)

# Monthly sales dictionary
sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000
}

# Get selected month's sales
selected_sales = sales[selected_month]

# Display selected month's sales
st.metric("Monthly Sales", selected_sales)

# Display bar chart
st.subheader("Monthly Sales Chart")

st.bar_chart(list(sales.values()))
