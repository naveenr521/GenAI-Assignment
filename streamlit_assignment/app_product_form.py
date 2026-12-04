
import streamlit as st

# Application title
st.title("Product Form")

# Sidebar heading
st.sidebar.header("Add New Product")

# Product name input
product_name = st.sidebar.text_input("Product Name")

# Category selection
category = st.sidebar.selectbox(
    "Select Category",
    ["Electronics", "Clothing", "Accessories", "Furniture", "Books"]
)

# Price input
price = st.sidebar.number_input(
    "Enter Price",
    min_value=0.0,
    value=1000.0
)

# Add Product button
if st.sidebar.button("Add Product"):

    if product_name.strip() != "":

        st.success("Product added successfully!")

        st.subheader("Product Details")

        st.write("Product Name:", product_name)
        st.write("Category:", category)
        st.write("Price: ₹", price)

    else:
        st.error("Please enter the product name.")
